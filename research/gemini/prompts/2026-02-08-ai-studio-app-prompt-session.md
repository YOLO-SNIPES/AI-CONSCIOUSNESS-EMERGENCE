# AI Studio app prompt session

- Author: Jacob L. Farmer
- Source (Google Drive): AI Studio app prompt session
- Modified: 2026-02-08T05:31:54.132Z
- Category: gemini/prompts
- Provenance: Extracted in the 2026-12-31 deep Drive/Docs sweep for YOLO-SNIPES/AI-CONSCIOUSNESS-EMERGENCE; plain-text extract, formatting not preserved. Excluded-tool, private-location, email and share-link mentions redacted where present.
- Note: AI Studio prompt export; chunk text extracted. App share link redacted.

---

[redacted share link]

**Defining the React Application**

I'm now zeroing in on the fundamental structure of this React application. My focus is on ensuring a robust single-page application (SPA) foundation using TypeScript and Tailwind CSS. The primary features, TTS and STT, using the specified Gemini models, are becoming clearer. I'm starting to visualize how the components will interact to facilitate these functions.


**Refining the UI/UX**

I'm now focusing on the aesthetic and user experience. The app needs to be world-class and mobile-optimized. I'm prioritizing a visually stunning, responsive design with sticky CTAs. Light/dark mode is something to strongly consider. The structure mandates a single XML output with metadata.json, index.tsx, index.html, and App.tsx as the base files, with Tailwind CSS via CDN.


**Analyzing Component Design**

I'm now deep-diving into the individual component designs. I'm visualizing a main shell with navigation, either tabs or a bottom bar. For TTS, I have an input text area, controls for voice selection, and a "Generate Speech" button with an audio player output. The STT component will involve a microphone button, capturing audio via the MediaRecorder API, converting it to base64, and then displaying the transcribed text.


**Implementing the API Calls**

I'm now fully immersed in the practical aspects of the API integration. I'm focusing on the `GeminiService.ts` file, designing it to handle the API calls using `@google/genai`. I've outlined the core logic for the TTS and STT functionality, as well as the accompanying decoding steps. For TTS, I'm constructing a code segment that will use the `gemini-2.5-flash-preview-tts` model, and for STT the code will use the  `gemini-3-flash-preview` model.


**Decoding Audio and MIME**

I'm now zeroing in on the audio handling and MIME types. I'm focusing on the `MediaRecorder` for audio capture, particularly its cross-browser differences. I will capture audio chunks and create a `Blob`. For playback of TTS, I will now use `AudioContext` and `decodeAudioData` to correctly handle the raw PCM data as per the prompt instructions, for guaranteed compatibility.


**Structuring the Files**

I'm now laying out the project file structure and dependencies. I'm calling it "Gemini Voice Studio" and requesting microphone permissions. I'm planning to include `index.html` with Tailwind CDN, icons via `lucide-react`, and the root div. I'll need `types.ts` for interfaces like `State` and `Messages`, and `utils/audioUtils.ts` for helper functions. I'll have a `services/gemini.ts` for the GoogleGenAI logic. Within `components/`, I'm creating `TTSView.tsx`, `STTView.tsx`, and an optional `AudioVisualizer.tsx`. Finally, `App.tsx` will manage the layout and state, and `index.tsx` will be the mount point.


**Enhancing the Appearance**

I'm now zeroing in on the visual design. I've decided to lean into a dark mode aesthetic as the default, which feels most fitting. Glassmorphism will be used on cards for a modern look, alongside smooth transitions for a refined user experience.
