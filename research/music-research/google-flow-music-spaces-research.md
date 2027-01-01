# Google Flow Music Spaces — capabilities and limits

Checked 2026-12-27.

## What Spaces is
- Prompt-built interactive music tools inside Google Flow Music.
- Google says: musical instruments, games, experiences, plugins, and more.
- Spaces can be used in session, shared, published, explored, and remixed by community.
- Creation entry is describing what to build in chat prompt.
- Examples reported: HTML/CSS/JS or React code behind interactive 3D lyric visual spaces.

## Wider Flow Music capabilities around Spaces
- Generate/edit songs: cover, replace, extend.
- Split stems. Reported four synced stems: vocals, drums, bass, other.
- Generate lyrics, images, videos inside workspace.
- Downloads reported MP3/WAV/M4A and stems, including free plan in some sources.
- Lyria model, SynthID watermark on generated tracks.

## Hard limits found
- Plugin export: .fmx loaded through Flow Instrument / Flow Effect as VST3 or AU.
- Plugins currently macOS only.
- Exportable instrument plugins synthetic audio only.
- Sample-based instruments cannot export as plugins yet.
- Generative-AI-audio tools cannot export as plugins yet.
- Plugin filter may not be available for every account yet.
- Feature availability varies by region, tier, platform, model.
- Credits/concurrency limits apply; exact Space-building credit cost not clearly stated in sources checked.
- Mobile app exists, but creation documented stronger on web/PC in secondary sources.

## Claim Jacob pasted: assessment
Claim: 60fps 2D Canvas, Three.js/WebGL shaders, GLSL, feedback buffers, 3D meshes, particles, pixel/UV displacement, Web Audio frequency/waveform/onset detection, live streaming/generated/uploaded/mic/line-in, stem-separated analyzers, object tracker upgrade, each object reacts to isolated stem.

Assessment: plausible as browser code a Space builder can write, because Spaces generate web code. Not found as official Google guarantee in sources checked.

Unverified:
- sustained 60fps on Jacob's Android phone
- live mic/line-in permission inside Space
- long uploaded track handling, including 11:46
- separate stem analyzers routed to separate objects
- video export from visual Space
- persistence/share behavior for uploaded audio
- whether object tracker can bind objects to stems without manual stem files

## Tests that expose ceiling
1. Upload 11:46 track, ask visualizer, check load/play/seek/export.
2. Ask live mic input with permission button and onset detection.
3. Upload four stem files, bind drums/bass/vocals/other to four objects.
4. Ask Three.js shader with feedback buffer, measure fps on phone.
5. Publish/share Space, open signed out/other account, check audio still works.
6. Export video; if no export, screen-record limit.

## Sources
- Google Flow Help, Create & manage spaces: https://support.google.com/flow/answer/17083802
- Google Flow Help, instruments/effects in DAW: https://support.google.com/flow/answer/18631279?hl=en
- Digital Trends Flow Music Spaces update: https://www.digitaltrends.com/cool-tech/google-flow-music-spaces-is-becoming-an-all-in-one-ai-music-studio/
- Veena Spaces summary: https://www.veena.studio/help/what-is-google-flow-music-spaces
- Soundverse comparison checked 2026-12-25: https://www.soundverse.ai/blog/article/soundverse-vs-google-flow-music
