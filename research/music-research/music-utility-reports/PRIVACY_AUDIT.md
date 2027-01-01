# Privacy / Telemetry Audit — Jacob's Workspace

**Date:** 2026-11-07 (audit run, after the 2026-11-06 ONNX Runtime incident)
**Scope:** `~/workspace/` (esp. `~/workspace/music-utility/` + venv), `~/.cache/` and state dirs, `~/workspace/cron.d/`, system Python insofar as the workspace uses it.
**Trigger:** ONNX Runtime 1.31.1 telemetry (`mobile.events.data.microsoft.com`) fired during the INTERNALISM album analysis. Jacob asked: what else is not normal?

## Summary

| # | Finding | Status | Data sent |
|---|---------|--------|-----------|
| 1 | ONNX Runtime 1.31.1 telemetry → `mobile.events.data.microsoft.com` | **FOUND ACTIVE — FIXED** | Device ID, OS/CPU/memory, model file/graph names + metadata, runtime measurements, scrubbed errors |
| 2 | Hugging Face Hub telemetry (`send_telemetry` → `huggingface.co/api/telemetry/…`) | **FOUND DORMANT — DISABLED ANYWAY** | Library name/version + user-agent (HEAD request); never invoked by installed code |
| 3 | Model downloads: HF Hub only (faster-whisper tiny/base, cached) | Expected, documented | Model files only; xet endpoint disabled in code |
| 4 | openai-whisper / tiktoken (Azure BPE download) | Installed, **never imported — dormant** | Nothing |
| 5 | Torch distributed-elastic metrics, dynamo telemetry comment | Dormant / benign comment | Nothing |
| 6 | Workspace code makes zero network calls | Clean | Nothing |
| 7 | Cron jobs (heartbeat, feature-tour) | Clean, no network | Nothing |
| 8 | Caches: HF model cache (216 MB), pip, thumbnails | Clean; 4.1 GB stale pip temp removed | N/A |
| 9 | System Python | Clean, no telemetry libs | Nothing |

---

## 1. ONNX Runtime telemetry — FOUND ACTIVE, FIXED (the original incident)

**What it is:** ONNX Runtime 1.29+ sends telemetry to Microsoft's 1DS collector (`https://mobile.events.data.microsoft.com/OneCollector/1.0`) by default on Linux. Installed version here: **1.31.1** (`~/workspace/music-utility/venv/lib/python3.12/site-packages/onnxruntime/`).

**The proven trigger chain** (verified in the installed code):
- `~/workspace/music-utility/analyze/transcribe.py` calls `model.transcribe(..., vad_filter=True)`.
- `faster_whisper/vad.py:298` — `import onnxruntime`; `:310` — `onnxruntime.InferenceSession(...)` on `silero_vad_v6.onnx`.
- Session creation initializes telemetry. Three approval cards fired 2026-11-06 20:11–20:13 UTC during the album run; two timed out, one allowed once.

**What it sends** (ONNX Runtime's own `Privacy.md`, in the venv):
> Telemetry includes a persistent hashed device identifier, OS/CPU/memory details, model file and graph names and metadata, runtime performance measurements, and scrubbed error information.

No evidence it sends audio, file contents, or conversation content. The persistent state lived at `~/.cache/Microsoft/DeveloperTools/.onnxruntime/` (`onnxruntime.db`, `deviceid`) — **deleted 2026-11-06, confirmed gone, and verified not recreated after the fix**.

**Fix applied** (same pattern as the original kill):
- `ORT_DISABLE_TELEMETRY=1` in `~/.bashrc`, `~/.profile`, `venv/bin/activate`, `analyze/pipeline.sh`, and the `yolo` CLI (Python `os.environ.setdefault` guard).
- `venv/lib/python3.12/site-packages/zz_telemetry_off.pth` — single-line `import` hook so **every** venv Python process has it set before any import.
- Verified: fresh venv Python reports `ORT_DISABLE_TELEMETRY = 1`; onnxruntime initializes; `~/.cache/Microsoft` is not recreated. `./yolo` still runs (exit 0).

---

## 2. Hugging Face Hub telemetry — FOUND DORMANT, DISABLED ANYWAY

**What it is:** `huggingface_hub/utils/_telemetry.py` defines `send_telemetry(topic, ...)`, which fires a HEAD request to `{ENDPOINT}/api/telemetry/{topic}` (i.e. `huggingface.co/api/telemetry/…`) with headers carrying library name/version and user-agent info. Docstring, quoted:

> "Sends telemetry that helps track usage of different HF libraries. … You can disable telemetry collection by setting the `HF_HUB_DISABLE_TELEMETRY=1` as environment variable. Telemetry is also disabled in offline mode."

**Is it active? No.** Grep across the entire venv finds `send_telemetry` called **nowhere** — only its export in `utils/__init__.py`. No installed code invokes it. The only other "telemetry" mention in the package is a comment in `utils/_detect_agent.py`. Normal Hub requests (model downloads) still carry User-Agent headers identifying library versions; that is standard download traffic, not the telemetry endpoint.

**Fix applied anyway** (cheap, zero-risk): `HF_HUB_DISABLE_TELEMETRY=1`, `DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1` (all three are honored by `huggingface_hub/constants.py`), plus `HF_HUB_DISABLE_UPDATE_CHECK=1` (stops the `hf` CLI checking PyPI for updates). Added to the same six places as the ORT fix (`.pth` hook, `yolo`, `pipeline.sh`, `venv/bin/activate`, `~/.bashrc`, `~/.profile`).
Verified: fresh venv Python reports `HF_HUB_DISABLE_TELEMETRY = True`, `DO_NOT_TRACK = 1`, `HF_HUB_DISABLE_UPDATE_CHECK = True`.

---

## 3. Model downloads — expected, documented, no telemetry

- **faster-whisper** downloads Whisper models from Hugging Face Hub on first use. Cached in `~/.cache/huggingface/hub/` (216 MB): `models--Systran--faster-whisper-tiny` and `models--Systran--faster-whisper-base`. Model files only.
- `transcribe.py` sets `HF_HUB_DISABLE_XET=1` with the comment that this environment blocks HF's xet endpoint — downloads use the classic Hub CDN path. xet log files in the cache are local logs, not uploads.
- **openai-whisper** (20250625) and **tiktoken** are installed but **never imported by any workspace code** (grep confirms). tiktoken's Azure BPE download (`openaipublic.blob.core.windows.net`) therefore never fires. Dormant.

---

## 4. Torch — checked, dormant/benign

- `torch/distributed/elastic/metrics/` is a metrics **sink API** for torchelastic distributed-training jobs. Our code never uses `torch.distributed`. Dormant.
- `torch/_dynamo/convert_frame.py:2252` matched the telemetry grep only as a code comment ("we will not have telemetry"). No network, no sending.
- No other torch telemetry. (PyTorch ships no phone-home telemetry in inference use.)

---

## 5. Workspace code — zero network calls

All code outside `venv/` and `agents/` is six files: `analyze/extract_features.py`, `analyze/transcribe.py`, `analyze/pipeline.sh`, `create/midi_gen.py`, `create/templates.py`, `create/cli.py`, plus the `yolo` CLI. Grep for `requests`/`urllib`/`httpx`/`curl`/`wget`/`socket`/`urlopen` across all of them: **no matches**. No hardcoded external hosts anywhere in workspace code. The BandLab album fetch during the album run was done by agent shell commands, not by utility code. The only venv in the workspace is `music-utility/venv`.

---

## 6. Cron jobs — clean

`~/workspace/cron.d/` contains two jobs only:
- `heartbeat` (every 30 min) — runs the HEARTBEAT.md checklist. Internal.
- `agentic-feature-tour` (daily 14:07) — product onboarding lesson. Internal.
Neither contacts any external host.

---

## 7. Caches and state dirs — clean except the (removed) Microsoft one

- `~/.cache/huggingface/` — Whisper model files only (see §3).
- `~/.cache/pip/` — normal pip cache.
- `~/.cache/hatch-thumbnails/` — app thumbnails.
- `~/.cache/Microsoft/` — **was** the ONNX telemetry state; deleted, verified absent.
- `~/.config/chromium/` — the runtime's browser profile. Not deep-audited (out of scope: it is the app's browser, not workspace code).
- `~/.tmp-pip/` — **4.1 GB of stale pip build temp dirs** from the Nov 5 installs. Not telemetry, just disk waste. **Removed 2026-11-07** (directory kept, now empty).

---

## 8. System Python — clean

`python3 -m pip list`: data-science stack (numpy, pandas, matplotlib, scipy, requests, etc.). Grep for telemetry domains/SDKs across system site-packages: **no matches**.

---

## What could NOT be verified (honest limits)

- **The exact payload of the one allowed Microsoft share (2026-11-06 ~20:13 UTC).** The approval record does not retain the original tool call or payload, and the telemetry cache was deleted as part of the fix. Per ONNX's own docs, the payload class is device ID + system info + model metadata + measurements — not audio, files, or conversation content — but the specific bytes of that one share cannot be reconstructed.
- **Whether any other app on Jacob's phone sends telemetry.** This audit covers this machine's workspace only. His Samsung Galaxy A16 was given separate advice (Private DNS filtering + TrackerControl) for phone-side visibility.
- **The Muse app's own telemetry.** Out of scope for this audit; `~/docs/data-handling.md` is the authoritative source for what Muse itself collects.

---

## Fixes applied in this audit (all verified)

| Fix | Where | Verified |
|---|---|---|
| `HF_HUB_DISABLE_TELEMETRY=1`, `DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1`, `HF_HUB_DISABLE_UPDATE_CHECK=1` | `.pth` hook, `yolo`, `pipeline.sh`, `venv/bin/activate`, `~/.bashrc`, `~/.profile` | Fresh venv Python: all flags True/1; `./yolo` exit 0 |
| `ORT_DISABLE_TELEMETRY=1` (from the original fix) | Same six places (re-verified) | Fresh venv Python: `1`; `~/.cache/Microsoft` not recreated after onnxruntime init |
| Removed 4.1 GB stale `~/.tmp-pip` build dirs | `~/.tmp-pip/` | `du` = 0, directory kept |

One fix note: an intermediate multi-line `.pth` edit silently did nothing (`.pth` files only execute lines starting with `import`). Caught by verification, replaced with a single-line `import` hook, re-verified. Also: an earlier `sed` had briefly put a shell `export` line into the Python `yolo` CLI (SyntaxError); fixed to a Python `os.environ.setdefault` guard and verified `./yolo` runs.
