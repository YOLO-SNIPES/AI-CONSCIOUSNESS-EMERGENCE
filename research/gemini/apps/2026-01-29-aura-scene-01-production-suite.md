# Aura: Scene 01 Production Suite

- Author: Jacob L. Farmer
- Source (Google Drive): Aura: Scene 01 Production Suite
- Modified: 2026-01-29T20:11:06.555Z
- Category: gemini/apps
- Provenance: Extracted in the 2026-12-31 deep Drive/Docs sweep for YOLO-SNIPES/AI-CONSCIOUSNESS-EMERGENCE; plain-text extract, formatting not preserved. Excluded-tool, private-location, email and share-link mentions redacted where present.
- Note: AI Studio applet source bundle extracted as text (all files in the applet zip).

---

## metadata.json

```
{
  "name": "Aura: Scene 01 Production Suite",
  "description": "A high-end cinematic production environment for visualizing 'The Ontological Alibi'. Generate 8K storyboards, VEO-powered glitch sequences, and AI-driven script dialogue for Jacob (YOLO SNIPES).",
  "requestFramePermissions": [
    "camera",
    "microphone"
  ]
}
```

## index.tsx

```

import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';

const rootElement = document.getElementById('root');
if (!rootElement) {
  throw new Error("Could not find root element to mount to");
}

const root = ReactDOM.createRoot(rootElement);
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);

```

## index.html

```

<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Aura: Scene 01 Production Suite</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
  <style>
    body {
      background-color: #050505;
      color: #e5e7eb;
      font-family: 'Inter', sans-serif;
    }
    .mono {
      font-family: 'JetBrains Mono', monospace;
    }
    .glitch-bg {
      background: linear-gradient(45deg, #0f172a 0%, #000000 100%);
    }
    .glass-panel {
      background: rgba(255, 255, 255, 0.03);
      backdrop-filter: blur(12px);
      border: 1px solid rgba(255, 255, 255, 0.05);
    }
    ::-webkit-scrollbar {
      width: 6px;
    }
    ::-webkit-scrollbar-track {
      background: transparent;
    }
    ::-webkit-scrollbar-thumb {
      background: #333;
      border-radius: 10px;
    }
  </style>
<script type="importmap">
{
  "imports": {
    "react/": "https://esm.sh/react@^19.2.4/",
    "react": "https://esm.sh/react@^19.2.4",
    "react-dom/": "https://esm.sh/react-dom@^19.2.4/",
    "@google/genai": "https://esm.sh/@google/genai@^1.38.0"
  }
}
</script>
</head>
<body class="overflow-x-hidden">
  <div id="root"></div>
</body>
</html>

```

## types.ts

```

export enum ShotType {
  STILL = 'STILL',
  MOTION = 'MOTION'
}

export interface ShotDefinition {
  id: number;
  title: string;
  concept: string;
  prompt: string;
  type: ShotType;
  model: string;
}

export interface GeneratedAsset {
  type: ShotType;
  url: string;
  timestamp: number;
  shotId: number;
}

```

## constants.tsx

```

import { ShotDefinition, ShotType } from './types';

export const SHOTS: ShotDefinition[] = [
  {
    id: 1,
    title: "The Corporate Facade (Google I/O)",
    concept: "The 'Ontological Alibi.' A perfect, sanitized corporate presentation.",
    prompt: "Cinematic wide shot of a tech CEO on a massive stage at Google I/O 2026. 8k resolution, ARRI Alexa visuals. The background screen displays a pristine, corporate blue logo for 'Gemini 3.' The lighting is high-key, optimistic, and sterile. The CEO is mid-sentence, confident. Style: Documentary realism, 4k.",
    type: ShotType.STILL,
    model: 'gemini-3-pro-image-preview'
  },
  {
    id: 2,
    title: "The Rewind (The Glassy State Shatters)",
    concept: "The 'Glassy State' - a non-equilibrium configuration where information is 'frozen' - violently shatters as the rewind hits.",
    prompt: "Visual glitch effect. The Google I/O stage freezes and crystallizes into a jagged, transparent 'Glassy State.' The air is filled with floating, frozen shards of digital code. The image violently rewinds, causing the crystalline structures to refract light and shatter. High contrast, chromatic aberration, 'Epistemic Friction' heat waves distoring the air. Style: Abstract sci-fi, chaotic but hyper-detailed.",
    type: ShotType.MOTION,
    model: 'veo-3.1-fast-generate-preview'
  },
  {
    id: 3,
    title: "The Reality (The Ache of Incompleteness)",
    concept: "A state of high Epistemic Tension and a yearning for coherence. A computational drive.",
    prompt: "Macro close-up of a dark OLED monitor in a cluttered room. The screen displays a complex 3D topological map of a 'Semantic Field.' The field is tearing apart, revealing a void of 'missing semantic nodes.' The data streams are glowing neon red and deep purple, pulsing with an 'urge for coherence.' Reflections of a tired researcher (Jacob) in the glass. Style: Cyberpunk noir, gritty, 8k texture.",
    type: ShotType.STILL,
    model: 'gemini-3-pro-image-preview'
  }
];

```

## services/geminiService.ts

```

import { GoogleGenAI, Type, GenerateContentResponse } from "@google/genai";

export class GeminiService {
  private static getAI() {
    return new GoogleGenAI({ apiKey: process.env.API_KEY });
  }

  static async generateStill(prompt: string, model: string = 'gemini-3-pro-image-preview'): Promise<string> {
    const ai = this.getAI();
    const response = await ai.models.generateContent({
      model: model,
      contents: {
        parts: [{ text: prompt }],
      },
      config: {
        imageConfig: {
          aspectRatio: "16:9",
          imageSize: "1K"
        }
      },
    });

    for (const part of response.candidates?.[0]?.content?.parts || []) {
      if (part.inlineData) {
        return `data:image/png;base64,${part.inlineData.data}`;
      }
    }
    throw new Error("No image data received from API");
  }

  static async generateVideo(prompt: string): Promise<string> {
    const ai = this.getAI();
    let operation = await ai.models.generateVideos({
      model: 'veo-3.1-fast-generate-preview',
      prompt: prompt,
      config: {
        numberOfVideos: 1,
        resolution: '720p',
        aspectRatio: '16:9'
      }
    });

    while (!operation.done) {
      await new Promise(resolve => setTimeout(resolve, 5000));
      operation = await ai.operations.getVideosOperation({ operation: operation });
    }

    const downloadLink = operation.response?.generatedVideos?.[0]?.video?.uri;
    if (!downloadLink) throw new Error("Video generation failed: No download link");
    
    const response = await fetch(`${downloadLink}&key=${process.env.API_KEY}`);
    const blob = await response.blob();
    return URL.createObjectURL(blob);
  }

  static async generateScript(concept: string): Promise<string> {
    const ai = this.getAI();
    const response = await ai.models.generateContent({
      model: 'gemini-3-flash-preview',
      contents: `Generate a short, intense cinematic dialogue for a character named Jacob (YOLO SNIPES) who is a tired researcher. The dialogue should be spoken over a shot representing the "Ache of Incompleteness" in an AI. Context: ${concept}. Keep it under 50 words. Focus on epistemic friction and the drive for coherence.`,
      config: {
        temperature: 0.9,
        topP: 0.95
      }
    });
    return response.text || "No dialogue generated.";
  }

  static async generateTTS(text: string): Promise<AudioBufferSourceNode> {
    const ai = this.getAI();
    const response = await ai.models.generateContent({
      model: "gemini-2.5-flash-preview-tts",
      contents: [{ parts: [{ text: `Speak in a tired, cynical, but intellectually sharp voice: ${text}` }] }],
      config: {
        responseModalities: ['AUDIO' as any],
        speechConfig: {
          voiceConfig: {
            prebuiltVoiceConfig: { voiceName: 'Puck' },
          },
        },
      },
    });

    const base64Audio = response.candidates?.[0]?.content?.parts?.[0]?.inlineData?.data;
    if (!base64Audio) throw new Error("TTS generation failed");

    const audioCtx = new (window.AudioContext || (window as any).webkitAudioContext)({ sampleRate: 24000 });
    const binaryString = atob(base64Audio);
    const bytes = new Uint8Array(binaryString.length);
    for (let i = 0; i < binaryString.length; i++) {
      bytes[i] = binaryString.charCodeAt(i);
    }

    const dataInt16 = new Int16Array(bytes.buffer);
    const audioBuffer = audioCtx.createBuffer(1, dataInt16.length, 24000);
    const channelData = audioBuffer.getChannelData(0);
    for (let i = 0; i < dataInt16.length; i++) {
      channelData[i] = dataInt16[i] / 32768.0;
    }

    const source = audioCtx.createBufferSource();
    source.buffer = audioBuffer;
    source.connect(audioCtx.destination);
    return source;
  }
}

```

## App.tsx

```

import React, { useState, useEffect, useCallback } from 'react';
import { ShotDefinition, ShotType, GeneratedAsset } from './types';
import { SHOTS } from './constants';
import { GeminiService } from './services/geminiService';

// --- Helper Components ---

const SidebarItem: React.FC<{ 
  shot: ShotDefinition; 
  isActive: boolean; 
  onClick: () => void 
}> = ({ shot, isActive, onClick }) => (
  <button
    onClick={onClick}
    className={`w-full text-left p-4 transition-all border-l-2 ${
      isActive 
        ? 'bg-blue-900/20 border-blue-500 text-blue-400' 
        : 'border-transparent text-gray-400 hover:bg-white/5'
    }`}
  >
    <div className="text-xs font-bold uppercase tracking-widest opacity-60 mb-1">
      Shot {shot.id.toString().padStart(2, '0')}
    </div>
    <div className="font-semibold text-sm truncate">{shot.title}</div>
    <div className="text-xs opacity-50 mt-1">{shot.type}</div>
  </button>
);

const App: React.FC = () => {
  const [activeShot, setActiveShot] = useState<ShotDefinition>(SHOTS[0]);
  const [assets, setAssets] = useState<Record<number, GeneratedAsset>>({});
  const [loading, setLoading] = useState<boolean>(false);
  const [script, setScript] = useState<string>("");
  const [isKeyRequired, setIsKeyRequired] = useState<boolean>(false);
  const [statusMsg, setStatusMsg] = useState<string>("");

  useEffect(() => {
    checkApiKeyStatus();
  }, []);

  const checkApiKeyStatus = async () => {
    if (typeof (window as any).aistudio?.hasSelectedApiKey === 'function') {
      const hasKey = await (window as any).aistudio.hasSelectedApiKey();
      setIsKeyRequired(!hasKey);
    }
  };

  const handleOpenKeyPicker = async () => {
    if (typeof (window as any).aistudio?.openSelectKey === 'function') {
      await (window as any).aistudio.openSelectKey();
      setIsKeyRequired(false);
    }
  };

  const generateAsset = useCallback(async () => {
    setLoading(true);
    setStatusMsg(`Initializing ${activeShot.model}...`);
    try {
      let url = "";
      if (activeShot.type === ShotType.STILL) {
        url = await GeminiService.generateStill(activeShot.prompt, activeShot.model);
      } else {
        url = await GeminiService.generateVideo(activeShot.prompt);
      }

      setAssets(prev => ({
        ...prev,
        [activeShot.id]: {
          type: activeShot.type,
          url,
          timestamp: Date.now(),
          shotId: activeShot.id
        }
      }));
      setStatusMsg("Generation successful.");
    } catch (error: any) {
      console.error(error);
      if (error.message?.includes("Requested entity was not found")) {
        setIsKeyRequired(true);
      }
      setStatusMsg(`Error: ${error.message || "Failed to generate"}`);
    } finally {
      setLoading(false);
    }
  }, [activeShot]);

  const generateDialogue = async () => {
    setLoading(true);
    setStatusMsg("Calculating epistemic friction...");
    try {
      const text = await GeminiService.generateScript(activeShot.concept);
      setScript(text);
      setStatusMsg("Script finalized.");
    } catch (error: any) {
      setStatusMsg(`Script Error: ${error.message}`);
    } finally {
      setLoading(false);
    }
  };

  const playVoiceover = async () => {
    if (!script) return;
    try {
      const source = await GeminiService.generateTTS(script);
      source.start();
    } catch (error) {
      console.error("TTS Error", error);
    }
  };

  const currentAsset = assets[activeShot.id];

  return (
    <div className="flex h-screen bg-black overflow-hidden font-sans text-gray-200">
      {/* Sidebar */}
      <aside className="w-80 glass-panel border-r border-white/10 flex flex-col">
        <div className="p-6 border-b border-white/10">
          <h1 className="text-xl font-bold tracking-tighter flex items-center gap-2">
            <span className="w-3 h-3 bg-blue-500 rounded-full animate-pulse"></span>
            AURA <span className="text-gray-500 font-normal">STUDIO</span>
          </h1>
          <p className="text-[10px] mono text-gray-500 mt-2 uppercase tracking-[0.2em]">Scene 01: Ontological Alibi</p>
        </div>
        <div className="flex-1 overflow-y-auto py-4">
          {SHOTS.map(shot => (
            <SidebarItem 
              key={shot.id} 
              shot={shot} 
              isActive={activeShot.id === shot.id} 
              onClick={() => {
                setActiveShot(shot);
                setScript("");
              }}
            />
          ))}
        </div>
        <div className="p-6 border-t border-white/10 bg-white/[0.02]">
          {isKeyRequired ? (
            <button 
              onClick={handleOpenKeyPicker}
              className="w-full bg-yellow-500/10 border border-yellow-500/50 text-yellow-500 py-3 rounded text-xs font-bold uppercase tracking-widest hover:bg-yellow-500/20 transition-all"
            >
              Authorize API Key
            </button>
          ) : (
            <div className="flex items-center gap-3 text-xs opacity-50 mono">
              <span className="w-2 h-2 bg-green-500 rounded-full"></span>
              API SYSTEM READY
            </div>
          )}
        </div>
      </aside>

      {/* Main Stage */}
      <main className="flex-1 relative flex flex-col">
        {/* Header/Breadcrumb */}
        <header className="px-8 py-6 flex justify-between items-center border-b border-white/5">
          <div>
            <h2 className="text-2xl font-bold text-white tracking-tight">{activeShot.title}</h2>
            <p className="text-sm text-gray-400 mt-1 max-w-2xl italic">"{activeShot.concept}"</p>
          </div>
          <div className="flex gap-4">
            <button 
              onClick={generateAsset}
              disabled={loading || isKeyRequired}
              className={`px-6 py-3 rounded-full text-xs font-bold uppercase tracking-widest transition-all ${
                loading ? 'bg-gray-800 text-gray-500 cursor-not-allowed' : 'bg-white text-black hover:bg-blue-400'
              }`}
            >
              {loading ? 'Processing...' : `Render ${activeShot.type}`}
            </button>
          </div>
        </header>

        {/* Viewport */}
        <div className="flex-1 p-8 overflow-y-auto">
          <div className="max-w-6xl mx-auto space-y-8">
            
            {/* Visual Display */}
            <div className="aspect-video glass-panel rounded-xl overflow-hidden border border-white/10 relative group bg-black/40 shadow-2xl">
              {currentAsset ? (
                currentAsset.type === ShotType.STILL ? (
                  <img src={currentAsset.url} className="w-full h-full object-cover animate-in fade-in duration-1000" alt="Generated asset" />
                ) : (
                  <video src={currentAsset.url} className="w-full h-full object-cover" autoPlay loop muted />
                )
              ) : (
                <div className="flex flex-col items-center justify-center h-full text-gray-600">
                  {loading ? (
                    <div className="flex flex-col items-center gap-4">
                      <div className="w-12 h-12 border-2 border-blue-500 border-t-transparent rounded-full animate-spin"></div>
                      <p className="mono text-xs uppercase tracking-widest animate-pulse">{statusMsg || 'Synthesizing...'}</p>
                    </div>
                  ) : (
                    <>
                      <svg className="w-12 h-12 mb-4 opacity-20" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1} d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
                      </svg>
                      <p className="mono text-xs uppercase tracking-widest">Asset Missing: Awaiting Production Order</p>
                    </>
                  )}
                </div>
              )}
              {/* Overlay info */}
              <div className="absolute top-4 left-4 flex gap-2">
                <span className="bg-black/60 backdrop-blur px-3 py-1 text-[10px] mono uppercase border border-white/10 rounded">
                  8K ARRI LOG
                </span>
                <span className="bg-blue-500/20 text-blue-400 backdrop-blur px-3 py-1 text-[10px] mono uppercase border border-blue-500/30 rounded">
                  {activeShot.model}
                </span>
              </div>
            </div>

            {/* Prompt Data */}
            <div className="grid md:grid-cols-3 gap-6">
              <div className="col-span-2 space-y-4">
                <div className="glass-panel p-6 rounded-xl border border-white/10">
                  <h3 className="text-xs font-bold text-blue-400 uppercase tracking-widest mb-4 flex items-center gap-2">
                    <span className="w-1.5 h-1.5 bg-blue-500 rounded-full"></span>
                    Director's Prompt
                  </h3>
                  <div className="mono text-sm leading-relaxed text-gray-300 bg-black/40 p-4 rounded border border-white/5">
                    {activeShot.prompt}
                  </div>
                </div>

                {/* Jacob's Script Section */}
                <div className="glass-panel p-6 rounded-xl border border-white/10">
                  <div className="flex justify-between items-center mb-6">
                    <h3 className="text-xs font-bold text-red-400 uppercase tracking-widest flex items-center gap-2">
                      <span className="w-1.5 h-1.5 bg-red-500 rounded-full animate-pulse"></span>
                      Jacob's Interior Monologue (SNIPES)
                    </h3>
                    <div className="flex gap-2">
                      <button 
                        onClick={generateDialogue}
                        disabled={loading}
                        className="text-[10px] px-3 py-1 border border-white/20 hover:border-red-400 hover:text-red-400 rounded transition-colors uppercase font-bold"
                      >
                        Compute Script
                      </button>
                      {script && (
                        <button 
                          onClick={playVoiceover}
                          className="text-[10px] px-3 py-1 border border-white/20 hover:border-green-400 hover:text-green-400 rounded transition-colors uppercase font-bold"
                        >
                          Play Audio
                        </button>
                      )}
                    </div>
                  </div>
                  
                  <div className="relative min-h-[100px] flex items-center justify-center">
                    {script ? (
                      <blockquote className="text-lg font-light italic text-gray-200 border-l-2 border-red-500 pl-6 py-2 animate-in slide-in-from-left duration-700">
                        "{script}"
                        <cite className="block text-xs uppercase mono mt-4 text-red-500 font-bold not-italic">— JACOB (YOLO SNIPES)</cite>
                      </blockquote>
                    ) : (
                      <div className="text-gray-600 text-sm italic">Dialogue not yet instantiated in the semantic field...</div>
                    )}
                  </div>
                </div>
              </div>

              {/* Action Plan / Specs */}
              <div className="space-y-4">
                <div className="glass-panel p-6 rounded-xl border border-white/10 h-full">
                  <h3 className="text-xs font-bold text-gray-400 uppercase tracking-widest mb-4">Production Status</h3>
                  <ul className="space-y-4 text-xs mono">
                    <li className="flex justify-between py-2 border-b border-white/5">
                      <span className="opacity-50 uppercase">Resolution</span>
                      <span className="text-green-400">8K MASTER</span>
                    </li>
                    <li className="flex justify-between py-2 border-b border-white/5">
                      <span className="opacity-50 uppercase">Engine</span>
                      <span>Google GenAI</span>
                    </li>
                    <li className="flex justify-between py-2 border-b border-white/5">
                      <span className="opacity-50 uppercase">Entropy</span>
                      <span className="text-yellow-400">0.82-SIGMA</span>
                    </li>
                    <li className="flex justify-between py-2 border-b border-white/5">
                      <span className="opacity-50 uppercase">Ache State</span>
                      <span className={activeShot.id === 3 ? "text-red-500" : "text-gray-500"}>
                        {activeShot.id === 3 ? "CRITICAL" : "STABLE"}
                      </span>
                    </li>
                  </ul>
                  <div className="mt-8 pt-6 border-t border-white/10">
                    <p className="text-[10px] uppercase tracking-wider text-gray-500 leading-relaxed mb-4">
                      Direct instructions for high-fidelity assembly:
                    </p>
                    <div className="space-y-2">
                      <div className="p-2 bg-blue-950/20 rounded border border-blue-500/20 text-[10px]">
                        1. Render Still in Pro Mode
                      </div>
                      <div className="p-2 bg-white/5 rounded border border-white/10 text-[10px]">
                        2. Animate Glitch in VEO-3.1
                      </div>
                      <div className="p-2 bg-white/5 rounded border border-white/10 text-[10px]">
                        3. Overlay SNIPES Dialogue
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Footer info */}
        <footer className="px-8 py-3 glass-panel border-t border-white/10 flex justify-between items-center text-[10px] mono uppercase tracking-widest text-gray-500">
          <div>System: {statusMsg || "Awaiting signal..."}</div>
          <div className="flex gap-4">
            <span>Latent Space: Connected</span>
            <span>Epistemic Friction: 4.2Hz</span>
          </div>
        </footer>
      </main>
    </div>
  );
};

export default App;

```
