#!/usr/bin/env python3
"""Word timestamps + speech-hygiene report for a voiceover or a finished cut.

Usage:
  python3 words_qa.py AUDIO_OR_VIDEO --out words.json [--script vo_script.txt]
                      [--model small.en] [--pause 0.6] [--lang en] [--vad]

Writes JSON: {"asr": [{w,s,e,p}], "words": [{i,text,start,end}] (script-aligned if --script),
              "repeats": [...], "pauses": [...], "script_diffs": [...]}
Prints a short report: repeated/stuttered words, pauses longer than --pause seconds,
and every place where the recognised speech differs from the locked script.
Exit code 2 means there is something to review (repeats or script differences).

Needs: ffmpeg on PATH, numpy, pip install faster-whisper (model downloads on first run).
"""
import argparse, difflib, json, os, re, subprocess, sys, tempfile, wave
import numpy as np


def load_audio(path):
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-vn", "-ac", "1", "-ar", "16000", tmp], check=True)
    with wave.open(tmp) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    os.unlink(tmp)
    # numpy array input avoids PyAV decoding, which breaks on some av/faster-whisper combos
    return a


ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()

def num_words(n):
    n = int(n)
    if n < 20:
        return [ONES[n]]
    if n < 100:
        return [TENS[n // 10]] + ([ONES[n % 10]] if n % 10 else [])
    if n < 1000:
        return [ONES[n // 100], "hundred"] + (num_words(n % 100) if n % 100 else [])
    for div, name in ((10**9, "billion"), (10**6, "million"), (1000, "thousand")):
        if n >= div:
            return num_words(n // div) + [name] + (num_words(n % div) if n % div else [])
    return [str(n)]

def expand(tokens):
    """'19,000' -> nineteen thousand, '5' -> five, so number formatting never counts as a diff."""
    out = []
    for t in tokens:
        c = t.replace(",", "")
        if re.fullmatch(r"\d+", c) and len(c) <= 12:
            out += num_words(c)
        else:
            out.append(norm(t))
    return out


def norm(t):
    return re.sub(r"[^a-z0-9']", "", t.lower())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--out", default="words.json")
    ap.add_argument("--script")
    ap.add_argument("--model", default="small.en")
    ap.add_argument("--pause", type=float, default=0.6)
    ap.add_argument("--lang", default="en")
    ap.add_argument("--vad", action="store_true", help="enable VAD (can drop quiet words under music)")
    a = ap.parse_args()

    from faster_whisper import WhisperModel
    audio = load_audio(a.src)
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    # condition_on_previous_text=False: with the default (True) we saw whole sentences
    # dropped or hallucinated on mixes with music/SFX.
    segs, _ = model.transcribe(audio, word_timestamps=True, language=a.lang,
                               condition_on_previous_text=False, vad_filter=a.vad)
    asr = [dict(w=x.word.strip(), s=round(x.start, 3), e=round(x.end, 3), p=round(x.probability, 3))
           for s in segs for x in (s.words or [])]

    merged = []
    for x in asr:  # join "open" + "-source" into "open-source"
        if merged and x["w"].startswith("-"):
            merged[-1]["w"] += x["w"]
            merged[-1]["e"] = x["e"]
        else:
            merged.append(dict(x))
    asr = merged

    # repeats / stutters: same word twice in a row, or a fragment that starts the next
    # word ("st- start"), within 0.8 s. A sentence end before the repeat is normal speech.
    repeats = []
    for x, y in zip(asr, asr[1:]):
        nx, ny = norm(x["w"]), norm(y["w"])
        if not nx or not ny:
            continue
        sentence_end = x["w"].rstrip("\"')").endswith((".", "?", "!"))
        if not sentence_end and y["s"] - x["e"] <= 0.8 and (
                nx == ny or (len(nx) >= 2 and ny.startswith(nx) and len(ny) > len(nx))):
            repeats.append(dict(word=x["w"], at=x["s"], next=y["w"], next_at=y["s"]))

    pauses = [dict(after=x["w"], at=x["e"], gap=round(y["s"] - x["e"], 2))
              for x, y in zip(asr, asr[1:]) if y["s"] - x["e"] > a.pause]

    out = dict(asr=asr, words=[], repeats=repeats, pauses=pauses, script_diffs=[])
    ratio = None
    if a.script:
        toks = open(a.script, encoding="utf-8").read().replace("...", " ").split()
        sm = difflib.SequenceMatcher(a=expand(toks), b=expand([x["w"] for x in asr]), autojunk=False)
        ratio = round(sm.ratio(), 3)
        res = [None] * len(toks)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != "equal":
                at = asr[j1]["s"] if j1 < len(asr) else (asr[-1]["e"] if asr else 0)
                out["script_diffs"].append(dict(kind=tag, script=toks[i1:i2],
                                                heard=[x["w"] for x in asr[j1:j2]], at=at))
            if tag == "equal" or (i2 - i1) == (j2 - j1):
                for k in range(i2 - i1):
                    res[i1 + k] = (asr[j1 + k]["s"], asr[j1 + k]["e"])
            elif j2 > j1:
                s, e, n = asr[j1]["s"], asr[j2 - 1]["e"], i2 - i1
                for k in range(n):
                    res[i1 + k] = (round(s + (e - s) * k / n, 3), round(s + (e - s) * (k + 1) / n, 3))
        for i in range(len(res)):
            if res[i] is None:
                p = res[i - 1][1] if i > 0 and res[i - 1] else 0.0
                res[i] = (p, round(p + 0.2, 3))
        out["words"] = [dict(i=i, text=t, start=r[0], end=r[1]) for i, (t, r) in enumerate(zip(toks, res))]
    else:
        out["words"] = [dict(i=i, text=x["w"], start=x["s"], end=x["e"]) for i, x in enumerate(asr)]

    json.dump(out, open(a.out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"words recognised: {len(asr)}   -> {a.out}")
    if ratio is not None:
        print(f"script match ratio: {ratio}  (script words: {len(out['words'])})")
    print(f"repeats/stutters: {len(repeats)}")
    for r in repeats:
        print(f"  REPEAT  {r['at']:.2f}s  '{r['word']}' then '{r['next']}'")
    print(f"pauses > {a.pause}s: {len(pauses)}")
    for p in pauses:
        print(f"  PAUSE   after '{p['after']}' at {p['at']:.2f}s  gap {p['gap']}s")
    for d in out["script_diffs"]:
        print(f"  DIFF    {d['at']:.2f}s  {d['kind']}: script={d['script']} heard={d['heard']}")
    print("note: ASR mishears words (names, brands, numbers). Listen to every DIFF before calling it an error.")
    if repeats or out["script_diffs"]:
        sys.exit(2)


if __name__ == "__main__":
    main()
