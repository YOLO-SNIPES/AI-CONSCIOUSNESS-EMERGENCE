# Gemini Voice Studio

- Author: Jacob L. Farmer
- Source (Google Drive): Gemini Voice Studio
- Modified: 2026-02-08T05:31:49.704Z
- Category: gemini/apps
- Provenance: Extracted in the 2026-12-31 Drive/Docs sweep for YOLO-SNIPES/AI-CONSCIOUSNESS-EMERGENCE; plain-text extract, formatting not preserved.

---

ZIP CONTENTS:
metadata.json
index.tsx
index.html
App.tsx
types.ts
services/geminiService.ts
utils/audioUtils.ts
components/TTSView.tsx
components/STTView.tsx

--- metadata.json ---
{
  "name": "Gemini Voice Studio",
  "description": "A professional-grade audio suite featuring next-gen Text-to-Speech and Speech-to-Text powered by Gemini 2.5 and 3.0 models.",
  "requestFramePermissions": [
    "microphone"
  ]
}

--- index.tsx ---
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

--- index.html ---
 

 Gemini Voice Studio 

 

--- App.tsx ---
import React, { useState } from 'react';
import { Mic, Volume2, Sparkles, AlertCircle } from 'lucide-react';
import { TTSView } from './components/TTSView';
import { STTView } from './components/STTView';

type ViewMode = 'tts' | 'stt';

export default function App() {
  const [currentView, setCurrentView] = useState<ViewMode>('tts');

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex flex-col font-sans selection:bg-primary-500/30">
      {/* Header */}
      <header className="sticky top-0 z-50 bg-slate-950/80 backdrop-blur-md border-b border-slate-800">
        <div className="max-w-5xl mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-primary-500 to-indigo-600 flex items-center justify-center shadow-lg shadow-primary-500/20">
              <Sparkles className="w-5 h-5 text-white" />
            </div>
            <h1 className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-white to-slate-400">
              Gemini Voice Studio
            </h1>
          </div>
          <div className="hidden sm:flex items-center gap-4 text-xs font-medium text-slate-500">
            <span className="flex items-center gap-1.5 px-2 py-1 rounded-full bg-slate-900 border border-slate-800">
              <span className="w-2 h-2 rounded-full bg-green-500 animate-pulse"></span>
              v2.5 & v3.0 Ready
            </span>
          </div>
        </div>
      </header>

      {/* Navigation */}
      <div className="max-w-5xl mx-auto px-4 sm:px-6 py-6 w-full flex-1 flex flex-col">
        <nav className="flex space-x-2 bg-slate-900/50 p-1.5 rounded-xl border border-slate-800 mb-8 w-fit mx-auto sm:mx-0">
          <button
            onClick={() => setCurrentView('tts')}
            className={`
              flex items-center gap-2 px-4 py-2.5 rounded-lg text-sm font-medium transition-all duration-200
              ${currentView === 'tts' 
                ? 'bg-primary-600 text-white shadow-lg shadow-primary-900/50' 
                : 'text-slate-400 hover:text-white hover:bg-slate-800'}
            `}
          >
            <Volume2 className="w-4 h-4" />
            Text to Speech
          </button>
          <button
            onClick={() => setCurrentView('stt')}
            className={`
              flex items-center gap-2 px-4 py-2.5 rounded-lg text-sm font-medium transition-all duration-200
              ${currentView === 'stt' 
                ? 'bg-indigo-600 text-white shadow-lg shadow-indigo-900/50' 
                : 'text-slate-400 hover:text-white hover:bg-slate-800'}
            `}
          >
            <Mic className="w-4 h-4" />
            Transcribe Audio
          </button>
        </nav>

        {/* Content Area */}
        <main className="flex-1 w-full relative">
          {!process.env.API_KEY ? (
            <div className="absolute inset-0 flex items-center justify-center">
              <div className="bg-red-500/10 border border-red-500/20 rounded-xl p-6 max-w-md text-center">
                <AlertCircle className="w-10 h-10 text-red-500 mx-auto mb-4" />
                <h3 className="text-lg font-semibold text-red-200 mb-2">Missing API Key</h3>
                <p className="text-red-300/70">The API_KEY environment variable is not set. Please configure your environment.</p>
              </div>
            </div>
          ) : (
            <div className="w-full">
              {currentView === 'tts' && <TTSView />}
              {currentView === 'stt' && <STTView />}
            </div>
          )}
        </main>
      </div>
      
      {/* Footer */}
      <footer className="py-6 text-center text-slate-600 text-sm border-t border-slate-900 mt-auto">
        <p>Powered by Google Gemini 2.5 & 3.0</p>
      </footer>
    </div>
  );
}

--- types.ts ---
export enum VoiceName {
  Puck = 'Puck',
  Charon = 'Charon',
  Kore = 'Kore',
  Fenrir = 'Fenrir',
  Zephyr = 'Zephyr',
}

export const VOICES = [
  { name: VoiceName.Puck, gender: 'Male', style: 'Deep, Resonant' },
  { name: VoiceName.Charon, gender: 'Male', style: 'Authoritative, Calm' },
  { name: VoiceName.Kore, gender: 'Female', style: 'Clear, Warm' },
  { name: VoiceName.Fenrir, gender: 'Male', style: 'Energetic, Bright' },
  { name: VoiceName.Zephyr, gender: 'Female', style: 'Soft, Gentle' },
];

export interface LoadingState {
  status: 'idle' | 'recording' | 'processing' | 'playing' | 'error';
  message?: string;
}

export interface AudioVisualizerProps {
  isRecording: boolean;
  audioData?: Float32Array;
}


--- services/geminiService.ts ---
import { GoogleGenAI, Modality } from "@google/genai";
import { VoiceName } from '../types';

export const generateSpeech = async (text: string, voice: VoiceName) => {
  if (!process.env.API_KEY) throw new Error("API Key missing");

  const ai = new GoogleGenAI({ apiKey: process.env.API_KEY });
  
  // Using Gemini 2.5 Flash Preview TTS as requested
  const response = await ai.models.generateContent({
    model: "gemini-2.5-flash-preview-tts",
    contents: [{ parts: [{ text }] }],
    config: {
      responseModalities: [Modality.AUDIO],
      speechConfig: {
        voiceConfig: {
          prebuiltVoiceConfig: { voiceName: voice },
        },
      },
    },
  });

  return response;
};

export const transcribeAudio = async (base64Audio: string, mimeType: string) => {
  if (!process.env.API_KEY) throw new Error("API Key missing");

  const ai = new GoogleGenAI({ apiKey: process.env.API_KEY });

  // Using Gemini 3 Flash Preview for transcription as requested
  const response = await ai.models.generateContent({
    model: "gemini-3-flash-preview",
    contents: [
      {
        parts: [
          {
            inlineData: {
              mimeType: mimeType,
              data: base64Audio,
            },
          },
          {
            text: "Transcribe the audio exactly as spoken. Return only the transcription text.",
          },
        ],
      },
    ],
  });

  return response.text;
};


--- utils/audioUtils.ts ---
// Decodes base64 string to Uint8Array
export function decodeBase64ToArray(base64: string): Uint8Array {
  const binaryString = atob(base64);
  const len = binaryString.length;
  const bytes = new Uint8Array(len);
  for (let i = 0; i < len; i++) {
    bytes[i] = binaryString.charCodeAt(i);
  }
  return bytes;
}

// Converts a Blob to a Base64 string
export function blobToBase64(blob: Blob): Promise<string> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onloadend = () => {
      const result = reader.result as string;
      // Remove data URL prefix (e.g., "data:audio/wav;base64,")
      const base64 = result.split(',')[1];
      resolve(base64);
    };
    reader.onerror = reject;
    reader.readAsDataURL(blob);
  });
}

// Decodes raw PCM data from Gemini into an AudioBuffer
export async function decodeAudioData(
  data: Uint8Array,
  ctx: AudioContext,
  sampleRate: number = 24000,
  numChannels: number = 1
): Promise<AudioBuffer> {
  // Gemini TTS returns raw PCM 16-bit integers
  const dataInt16 = new Int16Array(data.buffer);
  const frameCount = dataInt16.length / numChannels;
  const buffer = ctx.createBuffer(numChannels, frameCount, sampleRate);

  for (let channel = 0; channel < numChannels; channel++) {
    const channelData = buffer.getChannelData(channel);
    for (let i = 0; i < frameCount; i++) {
      // Convert int16 to float32 [-1.0, 1.0]
      channelData[i] = dataInt16[i * numChannels + channel] / 32768.0;
    }
  }
  return buffer;
}


--- components/TTSView.tsx ---
import React, { useState, useRef, useEffect } from 'react';
import { Play, Square, Loader2, Download, RefreshCw } from 'lucide-react';
import { VOICES, VoiceName, LoadingState } from '../types';
import { generateSpeech } from '../services/geminiService';
import { decodeBase64ToArray, decodeAudioData } from '../utils/audioUtils';

export const TTSView: React.FC = () => {
  const [text, setText] = useState('');
  const [selectedVoice, setSelectedVoice] = useState<VoiceName>(VoiceName.Kore);
  const [loading, setLoading] = useState<LoadingState>({ status: 'idle' });
  const [audioContext, setAudioContext] = useState<AudioContext | null>(null);
  const [isPlaying, setIsPlaying] = useState(false);
  
  // Refs for audio control
  const sourceRef = useRef<AudioBufferSourceNode | null>(null);
  const audioBufferRef = useRef<AudioBuffer | null>(null);

  useEffect(() => {
    // Initialize AudioContext on mount/interaction
    const ctx = new (window.AudioContext || (window as any).webkitAudioContext)({
      sampleRate: 24000
    });
    setAudioContext(ctx);
    return () => {
      ctx.close();
    };
  }, []);

  const handleGenerate = async () => {
    if (!text.trim()) return;
    
    // Stop any current playback
    handleStop();
    setLoading({ status: 'processing', message: 'Generating audio...' });
    audioBufferRef.current = null;

    try {
      const response = await generateSpeech(text, selectedVoice);
      const base64Audio = response.candidates?.[0]?.content?.parts?.[0]?.inlineData?.data;

      if (!base64Audio || !audioContext) {
        throw new Error("No audio data returned");
      }

      setLoading({ status: 'processing', message: 'Decoding audio...' });
      
      const audioBytes = decodeBase64ToArray(base64Audio);
      const audioBuffer = await decodeAudioData(audioBytes, audioContext);
      
      audioBufferRef.current = audioBuffer;
      setLoading({ status: 'idle' });
      handlePlay();
      
    } catch (error) {
      console.error(error);
      setLoading({ status: 'error', message: 'Failed to generate speech' });
      setTimeout(() => setLoading({ status: 'idle' }), 3000);
    }
  };

  const handlePlay = () => {
    if (!audioContext || !audioBufferRef.current) return;
    
    // Resume context if suspended (browser autoplay policy)
    if (audioContext.state === 'suspended') {
      audioContext.resume();
    }

    // Stop existing source if any
    if (sourceRef.current) {
      try { sourceRef.current.stop(); } catch(e) {}
    }

    const source = audioContext.createBufferSource();
    source.buffer = audioBufferRef.current;
    source.connect(audioContext.destination);
    
    source.onended = () => {
      setIsPlaying(false);
    };

    source.start();
    sourceRef.current = source;
    setIsPlaying(true);
  };

  const handleStop = () => {
    if (sourceRef.current) {
      try {
        sourceRef.current.stop();
      } catch (e) {
        // ignore if already stopped
      }
      sourceRef.current = null;
    }
    setIsPlaying(false);
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 animate-fade-in">
      {/* Input Section */}
      <div className="lg:col-span-2 space-y-4">
        <div className="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div className="bg-slate-900/50 p-4 border-b border-slate-800 flex justify-between items-center">
            <h2 className="text-sm font-semibold text-slate-300 uppercase tracking-wider">Input Text</h2>
            <button 
              onClick={() => setText('')}
              className="text-xs text-slate-500 hover:text-slate-300 transition-colors"
            >
              Clear
            </button>
          </div>
          <textarea
            value={text}
            onChange={(e) => setText(e.target.value)}
            placeholder="Type something amazing for Gemini to say..."
            className="w-full h-64 bg-slate-900/30 p-4 text-slate-100 placeholder-slate-600 focus:outline-none focus:ring-2 focus:ring-primary-500/20 resize-none font-medium leading-relaxed"
          />
          <div className="bg-slate-900/80 p-3 border-t border-slate-800 flex justify-between text-xs text-slate-500">
            <span>{text.length} characters</span>
            <span>Gemini 2.5 Flash TTS</span>
          </div>
        </div>
      </div>

      {/* Controls Section */}
      <div className="space-y-4">
        <div className="bg-slate-900 border border-slate-800 rounded-2xl p-6 shadow-xl h-full flex flex-col">
          <h2 className="text-sm font-semibold text-slate-300 uppercase tracking-wider mb-4">Voice Settings</h2>
          
          <div className="space-y-3 mb-8">
            {VOICES.map((voice) => (
              <button
                key={voice.name}
                onClick={() => setSelectedVoice(voice.name)}
                className={`w-full text-left p-3 rounded-xl border transition-all duration-200 flex items-center justify-between group
                  ${selectedVoice === voice.name 
                    ? 'bg-primary-900/20 border-primary-500/50 shadow-inner' 
                    : 'bg-slate-950/50 border-slate-800 hover:border-slate-600 hover:bg-slate-800/50'}
                `}
              >
                <div>
                  <div className={`font-medium ${selectedVoice === voice.name ? 'text-primary-300' : 'text-slate-300'}`}>
                    {voice.name}
                  </div>
                  <div className="text-xs text-slate-500">{voice.gender} • {voice.style}</div>
                </div>
                <div className={`w-4 h-4 rounded-full border-2 flex items-center justify-center
                  ${selectedVoice === voice.name ? 'border-primary-500' : 'border-slate-600 group-hover:border-slate-500'}
                `}>
                  {selectedVoice === voice.name && <div className="w-2 h-2 rounded-full bg-primary-500" />}
                </div>
              </button>
            ))}
          </div>

          <div className="mt-auto space-y-3">
             {loading.status === 'processing' ? (
                <button disabled className="w-full py-4 rounded-xl bg-slate-800 text-slate-400 font-semibold flex items-center justify-center gap-2 cursor-not-allowed">
                  <Loader2 className="w-5 h-5 animate-spin" />
                  Generating...
                </button>
             ) : loading.status === 'error' ? (
                <button className="w-full py-4 rounded-xl bg-red-900/20 border border-red-900/50 text-red-400 font-semibold flex items-center justify-center gap-2">
                  Error. Try Again.
                </button>
             ) : (
                <button 
                  onClick={handleGenerate}
                  disabled={!text}
                  className={`w-full py-4 rounded-xl font-bold text-lg shadow-lg flex items-center justify-center gap-2 transition-all duration-200
                    ${!text 
                      ? 'bg-slate-800 text-slate-500 cursor-not-allowed' 
                      : 'bg-gradient-to-r from-primary-600 to-indigo-600 hover:from-primary-500 hover:to-indigo-500 text-white shadow-primary-900/30 transform hover:-translate-y-0.5'}
                  `}
                >
                  <RefreshCw className="w-5 h-5" />
                  Generate Audio
                </button>
             )}

             {/* Playback Controls */}
             {audioBufferRef.current && loading.status !== 'processing' && (
               <div className="grid grid-cols-2 gap-3 pt-2">
                  <button
                    onClick={isPlaying ? handleStop : handlePlay}
                    className={`
                      py-3 rounded-lg font-semibold flex items-center justify-center gap-2 transition-colors
                      ${isPlaying 
                        ? 'bg-amber-500/10 text-amber-500 border border-amber-500/20 hover:bg-amber-500/20' 
                        : 'bg-green-500/10 text-green-500 border border-green-500/20 hover:bg-green-500/20'}
                    `}
                  >
                    {isPlaying ? <Square className="w-4 h-4 fill-current" /> : <Play className="w-4 h-4 fill-current" />}
                    {isPlaying ? 'Stop' : 'Play'}
                  </button>
                  <button className="py-3 rounded-lg bg-slate-800 text-slate-400 font-semibold flex items-center justify-center gap-2 hover:bg-slate-700 transition-colors">
                    <Download className="w-4 h-4" />
                    Save
                  </button>
               </div>
             )}
          </div>
        </div>
      </div>
    </div>
  );
};


--- components/STTView.tsx ---
import React, { useState, useRef, useEffect } from 'react';
import { Mic, StopCircle, Loader2, Copy, Check, FileText } from 'lucide-react';
import { transcribeAudio } from '../services/geminiService';
import { blobToBase64 } from '../utils/audioUtils';

export const STTView: React.FC = () => {
  const [isRecording, setIsRecording] = useState(false);
  const [transcript, setTranscript] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const [copied, setCopied] = useState(false);
  const [duration, setDuration] = useState(0);
  
  const mediaRecorderRef = useRef<MediaRecorder | null>(null);
  const chunksRef = useRef<Blob[]>([]);
  const timerRef = useRef<number | null>(null);

  useEffect(() => {
    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, []);

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      // Prefer standard MIME types that MediaRecorder supports
      let mimeType = 'audio/webm';
      if (MediaRecorder.isTypeSupported('audio/webm;codecs=opus')) {
        mimeType = 'audio/webm;codecs=opus';
      } else if (MediaRecorder.isTypeSupported('audio/mp4')) {
        mimeType = 'audio/mp4';
      }

      const recorder = new MediaRecorder(stream, { mimeType });
      mediaRecorderRef.current = recorder;
      chunksRef.current = [];

      recorder.ondataavailable = (e) => {
        if (e.data.size > 0) chunksRef.current.push(e.data);
      };

      recorder.onstop = async () => {
        const blob = new Blob(chunksRef.current, { type: mimeType });
        await handleTranscription(blob, mimeType);
        
        // Stop all tracks
        stream.getTracks().forEach(track => track.stop());
      };

      recorder.start();
      setIsRecording(true);
      setDuration(0);
      timerRef.current = window.setInterval(() => {
        setDuration(prev => prev + 1);
      }, 1000);

    } catch (err) {
      console.error("Error accessing microphone:", err);
      alert("Could not access microphone. Please ensure permissions are granted.");
    }
  };

  const stopRecording = () => {
    if (mediaRecorderRef.current && isRecording) {
      mediaRecorderRef.current.stop();
      setIsRecording(false);
      if (timerRef.current) {
        clearInterval(timerRef.current);
        timerRef.current = null;
      }
    }
  };

  const handleTranscription = async (audioBlob: Blob, mimeType: string) => {
    setIsProcessing(true);
    try {
      const base64Audio = await blobToBase64(audioBlob);
      const text = await transcribeAudio(base64Audio, mimeType);
      setTranscript(text || "No speech detected.");
    } catch (error) {
      console.error("Transcription error:", error);
      setTranscript("Error: Failed to transcribe audio. Please try again.");
    } finally {
      setIsProcessing(false);
    }
  };

  const copyToClipboard = () => {
    navigator.clipboard.writeText(transcript);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const formatTime = (seconds: number) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
  };

  return (
    <div className="max-w-3xl mx-auto space-y-6 animate-fade-in">
      
      {/* Recorder Card */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-8 shadow-xl text-center relative overflow-hidden">
        {/* Background pulses when recording */}
        {isRecording && (
           <div className="absolute inset-0 flex items-center justify-center pointer-events-none opacity-20">
             <div className="w-64 h-64 bg-red-500 rounded-full animate-pulse-slow blur-3xl"></div>
           </div>
        )}

        <div className="relative z-10 flex flex-col items-center">
          <div className="mb-6 font-mono text-4xl font-light text-slate-100 tabular-nums">
            {formatTime(duration)}
          </div>
          
          <button
            onClick={isRecording ? stopRecording : startRecording}
            disabled={isProcessing}
            className={`
              w-24 h-24 rounded-full flex items-center justify-center transition-all duration-300 shadow-2xl
              ${isRecording 
                ? 'bg-red-500 hover:bg-red-600 shadow-red-500/40 scale-110' 
                : 'bg-indigo-600 hover:bg-indigo-500 shadow-indigo-500/40 hover:scale-105'}
              ${isProcessing ? 'opacity-50 cursor-not-allowed' : ''}
            `}
          >
            {isRecording ? (
              <StopCircle className="w-10 h-10 text-white fill-current" />
            ) : (
              <Mic className="w-10 h-10 text-white" />
            )}
          </button>
          
          <p className="mt-6 text-slate-400 font-medium">
            {isProcessing ? (
               <span className="flex items-center gap-2 text-indigo-400">
                 <Loader2 className="w-4 h-4 animate-spin" />
                 Transcribing with Gemini 3.0...
               </span>
            ) : isRecording ? (
              <span className="text-red-400 animate-pulse font-semibold tracking-wide">RECORDING AUDIO...</span>
            ) : (
              "Tap to start recording"
            )}
          </p>
        </div>
      </div>

      {/* Transcript Result */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-xl min-h-[300px] flex flex-col">
        <div className="bg-slate-900/50 p-4 border-b border-slate-800 flex justify-between items-center">
          <div className="flex items-center gap-2 text-slate-300">
             <FileText className="w-4 h-4" />
             <h2 className="text-sm font-semibold uppercase tracking-wider">Transcription</h2>
          </div>
          {transcript && (
            <button 
              onClick={copyToClipboard}
              className="flex items-center gap-1.5 text-xs font-medium text-slate-400 hover:text-white transition-colors bg-slate-800 hover:bg-slate-700 px-3 py-1.5 rounded-lg"
            >
              {copied ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
              {copied ? "Copied" : "Copy Text"}
            </button>
          )}
        </div>
        
        <div className="p-6 flex-1 bg-slate-900/30">
          {transcript ? (
            <div className="prose prose-invert max-w-none">
              <p className="whitespace-pre-wrap text-lg leading-relaxed text-slate-200">
                {transcript}
              </p>
            </div>
          ) : (
            <div className="h-full flex flex-col items-center justify-center text-slate-600 space-y-3 opacity-60">
              <Mic className="w-12 h-12" />
              <p>Record audio to see the transcription here</p>
            </div>
          )}
        </div>
        <div className="bg-slate-900/80 p-3 border-t border-slate-800 text-xs text-slate-500 flex justify-end">
           Gemini 3.0 Flash Preview
        </div>
      </div>

    </div>
  );
};
