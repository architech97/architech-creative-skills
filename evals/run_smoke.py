#!/usr/bin/env python3
"""Smoke-test representative helper workflows on the bundled examples.

    python3 evals/run_smoke.py            # from the repository root
    python3 evals/run_smoke.py --keep     # keep outputs in evals/out/

Each check runs a command and compares its exit code (and optionally a phrase in
its output). Checks whose tools are missing (python-pptx, Node, Playwright) are
skipped, not failed. Behaviour evals live in evals/evals.json.
"""
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = os.path.join(ROOT, "skills")


def has_module(name):
    return importlib.util.find_spec(name) is not None


def main():
    keep = "--keep" in sys.argv
    out = os.path.join(ROOT, "evals", "out") if keep else tempfile.mkdtemp()
    os.makedirs(out, exist_ok=True)
    py = sys.executable
    g = os.path.join(SK, "architech-graphic-design", "scripts")
    checks = [
        ("bundle check", [py, os.path.join(ROOT, "scripts", "check_bundle.py")], 0, "PASS", None),
        ("creative handoff QA", [py, os.path.join(SK, "architech-creative", "scripts", "check_handoff.py"),
                                os.path.join(SK, "architech-creative", "examples"),
                                os.path.join(SK, "architech-creative", "examples", "handoff.json"), "--qa-gate"], 0, "PASS", None),
        ("contrast pass", [py, os.path.join(g, "palette_check.py"), "--pair", "fg=#2a2420:bg=#f3eee6"], 0, None, None),
        ("contrast fail detected", [py, os.path.join(g, "palette_check.py"), "--pair", "fg=#c9a36a:bg=#f3eee6"], 1, None, None),
        ("layout grid", [py, os.path.join(g, "layout_grid.py"), "story", "--out", os.path.join(out, "grid.svg")], 0, None, None),
        ("design search", [py, os.path.join(g, "design_search.py"), "warm premium architecture", "--kind", "palettes"], 0, "brass", None),
        ("chart", [py, os.path.join(SK, "architech-data-visualisation", "scripts", "svg_chart.py"),
                   os.path.join(SK, "architech-data-visualisation", "examples", "energy.csv"), "--kind", "line",
                   "--title", "Energy use fell by about 39% after the retrofit", "--units", "kWh per month",
                   "--out", os.path.join(out, "chart.svg")], 0, None, None),
        ("deck", [py, os.path.join(SK, "architech-presentations", "scripts", "build_deck.py"),
                  os.path.join(SK, "architech-presentations", "examples", "outline.json"), "--out", os.path.join(out, "deck.pptx")], 0, None, "pptx"),
        ("screen spec", [py, os.path.join(SK, "architech-app-design", "scripts", "screen_spec_check.py"),
                         os.path.join(SK, "architech-app-design", "examples", "screen-spec.json")], 0, "PASS", None),
        ("design md tokens", [py, os.path.join(SK, "architech-ui-ux-design", "scripts", "check_design_md.py"),
                             os.path.join(SK, "architech-ui-ux-design", "examples", "DESIGN.md")], 0, "PASS", None),
        ("design md missing tokens", [py, os.path.join(SK, "architech-ui-ux-design", "scripts", "check_design_md.py"),
                                     os.path.join(SK, "architech-ui-ux-design", "examples", "DESIGN-missing-tokens.md")], 1, None, None),
        ("tokens to css", [py, os.path.join(SK, "architech-frontend-build", "scripts", "tokens_to_css.py"),
                           os.path.join(SK, "architech-frontend-build", "examples", "tokens.json"), "--out", os.path.join(out, "tokens.css")], 0, None, None),
        ("camera path", [py, os.path.join(SK, "architech-3d-animation", "scripts", "camera_path.py"), "orbit", "--target", "0,0,1",
                         "--radius", "12", "--height", "6", "--degrees", "60", "--out", os.path.join(out, "orbit.json"),
                         "--svg", os.path.join(out, "orbit.svg")], 0, "peak rotation", None),
        ("export QA fixtures", [py, os.path.join(ROOT, "evals", "test_export_qa.py")], 0, "OK", None),
        ("map audit", [py, os.path.join(ROOT, "evals", "test_mesh_audit.py"), "MapAuditTest"], 0, None, None),
        ("design QA", ["node", os.path.join(SK, "architech-frontend-build", "scripts", "design_qa.mjs"),
                       os.path.join(SK, "architech-frontend-build", "examples", "qa-sample.html"), "--out", os.path.join(out, "qa")]
                      + (["--chrome", os.environ["CHROME_PATH"]] if os.environ.get("CHROME_PATH") else []), 0, "PASS", "node"),
    ]
    failed = 0
    for name, cmd, want, phrase, needs in checks:
        if needs == "pptx" and not has_module("pptx"):
            print("skip  %s (pip install python-pptx)" % name)
            continue
        if needs == "node" and not shutil.which("node"):
            print("skip  %s (needs Node 18+)" % name)
            continue
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=out)
        text = r.stdout + r.stderr
        if needs == "node" and ("Install playwright" in text or "playwright install" in text):
            print("skip  %s (npm i -D playwright && npx playwright install chromium, or set CHROME_PATH)" % name)
            continue
        ok = r.returncode == want and (phrase is None or phrase in text)
        print("%s  %s" % ("ok  " if ok else "FAIL", name))
        if not ok:
            failed += 1
            print("      exit %s (wanted %s)\n      %s" % (r.returncode, want, text.strip()[-400:].replace("\n", "\n      ")))
    if not keep:
        shutil.rmtree(out, ignore_errors=True)
    print("smoke: %s" % ("PASS" if not failed else "%d failure(s)" % failed))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
