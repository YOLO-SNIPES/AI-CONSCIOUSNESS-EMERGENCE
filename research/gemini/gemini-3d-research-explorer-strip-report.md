# Gemini 3D Research Explorer — Strip Report (2026-12-07)

## Source
Original: `~/workspace/user/files/gemini-3d-research-explorer-may-7-2026-11-53-22-pm_1_gzj1.zip` (md5 839d2f5444f869b008373e8b41ab3124)
AI Studio app: https://ai.studio/apps/318b4632-6ef1-4383-9c25-afe5975fecba
Clean copy: `~/workspace/your_files/gemini-3d-research-explorer-no-gemini.zip`
Original untouched.

## What the app is
An interactive 3D explorer (React 19 + Vite + Three.js / @react-three/fiber) for research documentation.
The research data is hardcoded in `src/data.ts` — 6 nodes:
1. Semantic Field Calculus
2. The Energy Hypothesis
3. The Jacob Effect (J = 3.89)
4. CAB-2.0 Protocol
5. Paradox of Self-Modification
6. Conscious AI Framework
UI header reads "PROJECT GEMINI /// THE JACOB PROTOCOL".

## What was stripped
- `@google/genai` (^1.29.0) removed from `package.json` dependencies.
- `.env.example` deleted (contained the `GEMINI_API_KEY` placeholder).
- README instruction to set `GEMINI_API_KEY` removed.
- `package-lock.json` excluded from the clean ZIP (it still lists the genai package; regenerate with `npm install`).

## Verification (ground truth, checked against code)
- Zero `genai` / `GEMINI_API_KEY` / `apiKey` / `api_key` hits in all source files (`.ts`, `.tsx`, `.json`, `.html`, `.css`, `.md`), excluding the old lock file.
- Zero network API calls in `src/` — no `fetch(`, `axios`, `XMLHttpRequest`, `WebSocket`, or `EventSource`.
- The `@google/genai` package was never imported or used anywhere in the source — it was a listed dependency only.
- The only external URL in the source is a Google Fonts font file (`fonts.gstatic.com`, Inter font in `ResearchNodes.tsx`) — a static font asset, not an API call.
- Remaining "Gemini" mentions are branding only: the app name/description in `metadata.json` and the "PROJECT GEMINI /// THE JACOB PROTOCOL" label in `OverlayUI.tsx`.

## Verdict
The app already runs with no API calls — the research data is hardcoded and the 3D scene is fully local. The strip removed the unused Gemini dependency and all key wiring. Clean.
