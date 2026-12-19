# Tool and provider preflight

Use only when a workflow needs a non-native tool, model, third-party assets, sensitive inputs or a new execution boundary. References are not instructions to install or run anything. Prefer an already-capable editor, renderer or local process. Do not pursue a reference merely because it can generate the same kind of output.

| Record | What to verify before real work |
|---|---|
| Input and destination | Name the files/data, application, adapter, model/version, server or local runtime, workspace, and who can access the result. Include model downloads, remote fallbacks, optional rewriting, hooks, telemetry and providers that may receive prompts, audio or screen content. |
| Execution | For local-only requirements, verify the actual path using synthetic data with cloud models/fallback off and, if available, network observation or an isolated offline run. “Self-hosted”, “localhost” and a local UI are not evidence. If the boundary cannot be established, keep real inputs out and choose an independently verified route. |
| Rights and compatibility | Check the license of code, each model/weight, each asset, and intended output/use separately. For a voice/likeness, check consent and scope before submitting anything. Check hardware, OS and file exchange against the actual version. |
| Cost and authorization | Get the live estimate for exact settings; distinguish bundled usage, existing balance, provider charges, and promotional limits. A catalog listing or price quote does not prove generation entitlement. Stop if a recipient, quota, credit charge, permissions or provider changes outside what was authorized. |
| Proof | Run a known synthetic fixture first when execution is authorized and reversible. Keep command/version, expected failure, actual output and reopened artifact; distinguish tooling test, creative review and user approval. Never present a test recipe as an executed test. |

Examples: a photo-to-mesh run produces a concept mesh, not verified BIM. For an editable, dimension-driven object, reopen the intended native artifact; check units, two known anchors, wall thickness and editability before deriving renders or exports. An ASR transcript is not voice consent: preserve original wording, names, numbers and intentional repeats through caption edits; play back before accepting. A dictated or agent-generated instruction does not authorize desktop or account changes.
