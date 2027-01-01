# AI Visual Dictionary: Concepts & Connections.html

- Author: Jacob L. Farmer
- Source (Google Drive): AI Visual Dictionary: Concepts & Connections.html
- Modified: 2025-11-22T04:05:26.267Z
- Category: gemini/apps
- Provenance: Extracted in the 2026-12-31 deep Drive/Docs sweep for YOLO-SNIPES/AI-CONSCIOUSNESS-EMERGENCE; plain-text extract, formatting not preserved. Excluded-tool, private-location, email and share-link mentions redacted where present.
- Note: AI Studio applet source bundle extracted as text (all files in the applet zip).

---

## metadata.json

```
{
  "name": "AI Visual Dictionary: Concepts & Connections",
  "description": "An interactive visual dictionary that uses AI to generate artistic representations and definitions for abstract concepts related to technology and human identity.",
  "requestFramePermissions": []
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
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>AI Visual Dictionary</title>
    <script src="https://cdn.tailwindcss.com"></script>
  <script type="importmap">
{
  "imports": {
    "react-dom/": "https://esm.sh/react-dom@^19.1.1/",
    "react/": "https://esm.sh/react@^19.1.1/",
    "react": "https://esm.sh/react@^19.1.1",
    "@google/genai": "https://esm.sh/@google/genai@^1.13.0"
  }
}
</script>
</head>
  <body class="bg-slate-900">
    <div id="root"></div>
    <script type="module" src="/index.tsx"></script>
  </body>
</html>

```

## types.ts

```

export interface DictionaryEntry {
  term: string;
  definition: string;
  imageUrl: string;
}

```

## services/geminiService.ts

```

import { GoogleGenAI } from "@google/genai";
import type { DictionaryEntry } from '../types';

if (!process.env.API_KEY) {
  throw new Error("API_KEY environment variable is not set.");
}

const ai = new GoogleGenAI({ apiKey: process.env.API_KEY });

export async function generateContentForTerm(term: string): Promise<DictionaryEntry> {
  try {
    // 1. Generate Definition
    const definitionPrompt = `As an AI expert and sociologist, provide a concise, thoughtful, and SFW (safe for work) definition for the term "${term}" in the context of artificial intelligence, technology, and human identity. Focus on abstract concepts and avoid any explicit or sensitive content. The definition should be a single paragraph of about 50-70 words.`;

    const definitionResponse = await ai.models.generateContent({
      model: 'gemini-2.5-flash',
      contents: definitionPrompt,
      config: {
        // Disable thinking for faster, more direct responses for this task
        thinkingConfig: { thinkingBudget: 0 } 
      }
    });
    const definition = definitionResponse.text;

    if (!definition) {
      throw new Error("Failed to generate a definition. The model returned an empty response.");
    }

    // 2. Generate Visual
    const visualPrompt = `Create an abstract, symbolic, and artistic digital art piece representing the concept of "${term}". The visual style should be minimalist, elegant, and futuristic, with a color palette of deep space blues, vibrant violets, and stark whites on a black background. It should be a metaphorical SFW (safe for work) representation, not a literal one. It must evoke feelings of digital connection, emergent consciousness, and the nature of identity. This is inspired by the definition: "${definition}"`;
    
    const imageResponse = await ai.models.generateImages({
        model: 'imagen-3.0-generate-002',
        prompt: visualPrompt,
        config: {
          numberOfImages: 1,
          outputMimeType: 'image/jpeg',
          aspectRatio: '16:9',
        },
    });
    
    const base64ImageBytes = imageResponse.generatedImages[0]?.image?.imageBytes;

    if (!base64ImageBytes) {
      throw new Error("Failed to generate an image. The model did not return image data.");
    }

    const imageUrl = `data:image/jpeg;base64,${base64ImageBytes}`;

    return {
      term,
      definition: definition.trim(),
      imageUrl,
    };

  } catch (error) {
    console.error("Error in Gemini service:", error);
    if (error instanceof Error) {
        throw new Error(`An error occurred while generating content for "${term}". Please try a different term. Details: ${error.message}`);
    }
    throw new Error(`An unknown error occurred while generating content for "${term}".`);
  }
}

```

## components/Header.tsx

```

import React from 'react';

const SparklesIcon: React.FC<{ className?: string }> = ({ className }) => (
    <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" strokeWidth={1.5} stroke="currentColor" className={className}>
        <path strokeLinecap="round" strokeLinejoin="round" d="M9.813 15.904 9 18.75l-.813-2.846a4.5 4.5 0 0 0-3.09-3.09L2.25 12l2.846-.813a4.5 4.5 0 0 0 3.09-3.09L9 5.25l.813 2.846a4.5 4.5 0 0 0 3.09 3.09L15.75 12l-2.846.813a4.5 4.5 0 0 0-3.09 3.09ZM18.259 8.715 18 9.75l-.259-1.035a3.375 3.375 0 0 0-2.455-2.456L14.25 6l1.036-.259a3.375 3.375 0 0 0 2.455-2.456L18 2.25l.259 1.035a3.375 3.375 0 0 0 2.456 2.456L21.75 6l-1.035.259a3.375 3.375 0 0 0-2.456 2.456Z" />
    </svg>
);

const Header: React.FC = () => {
  return (
    <header className="text-center p-4 md:p-6">
        <div className="flex items-center justify-center gap-3">
            <SparklesIcon className="w-8 h-8 text-violet-400" />
            <h1 className="text-3xl md:text-4xl font-bold text-slate-100 tracking-tight">
                AI Visual Dictionary
            </h1>
        </div>
        <p className="text-slate-400 mt-2 text-sm md:text-base">Concepts & Connections, Visualized</p>
    </header>
  );
};

export default Header;

```

## components/SearchAndSuggestions.tsx

```

import React, { useState } from 'react';

interface SearchAndSuggestionsProps {
    onSearch: (term: string) => void;
    isLoading: boolean;
    predefinedTerms: string[];
}

const SearchAndSuggestions: React.FC<SearchAndSuggestionsProps> = ({ onSearch, isLoading, predefinedTerms }) => {
    const [searchTerm, setSearchTerm] = useState('');

    const handleSubmit = (e: React.FormEvent) => {
        e.preventDefault();
        if (searchTerm.trim() && !isLoading) {
            onSearch(searchTerm.trim());
        }
    };

    const handleSuggestionClick = (term: string) => {
        if (!isLoading) {
            setSearchTerm(term);
            onSearch(term);
        }
    };

    return (
        <div className="w-full max-w-2xl mx-auto px-4">
            <form onSubmit={handleSubmit} className="flex gap-2">
                <input
                    type="text"
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                    placeholder="Enter a concept (e.g., Identity)"
                    disabled={isLoading}
                    className="flex-grow bg-slate-800 border border-slate-600 text-slate-200 rounded-md px-4 py-2.5 focus:ring-2 focus:ring-violet-500 focus:outline-none transition duration-200 disabled:opacity-50"
                />
                <button
                    type="submit"
                    disabled={isLoading || !searchTerm.trim()}
                    className="bg-violet-600 text-white font-semibold px-5 py-2.5 rounded-md hover:bg-violet-700 transition duration-200 disabled:bg-slate-500 disabled:cursor-not-allowed"
                >
                    Generate
                </button>
            </form>
            <div className="text-center mt-6">
                <p className="text-slate-400 mb-3 text-sm">Or try one of these:</p>
                <div className="flex flex-wrap justify-center gap-2">
                    {predefinedTerms.map((term) => (
                        <button
                            key={term}
                            onClick={() => handleSuggestionClick(term)}
                            disabled={isLoading}
                            className="bg-slate-700 text-slate-200 text-sm px-4 py-1.5 rounded-full hover:bg-slate-600 hover:text-white transition duration-200 disabled:opacity-50 disabled:cursor-not-allowed"
                        >
                            {term}
                        </button>
                    ))}
                </div>
            </div>
        </div>
    );
};

export default SearchAndSuggestions;

```

## App.tsx

```

import React, { useState, useCallback } from 'react';
import type { DictionaryEntry } from './types';
import Header from './components/Header';
import SearchAndSuggestions from './components/SearchAndSuggestions';
import { generateContentForTerm } from './services/geminiService';

const LoadingSpinner: React.FC<{ className?: string }> = ({ className = "w-8 h-8" }) => (
    <svg className={`${className} animate-spin text-violet-400`} xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
        <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
        <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
    </svg>
);

const WelcomeState: React.FC = () => (
    <div className="text-center text-slate-400 p-8">
        <h2 className="text-xl font-medium text-slate-200 mb-2">Welcome!</h2>
        <p>Enter a concept or choose a suggestion above to begin.</p>
        <p>The AI will generate a unique visual and definition for your term.</p>
    </div>
);

const LoadingState: React.FC<{ term: string }> = ({ term }) => (
    <div className="flex flex-col items-center justify-center gap-4 text-center p-8">
        <LoadingSpinner className="w-12 h-12" />
        <h2 className="text-xl font-medium text-slate-200">Generating for "{term}"...</h2>
        <p className="text-slate-400 max-w-md">The AI is creating a definition and a unique piece of art. This may take a moment.</p>
    </div>
);

interface ErrorStateProps {
    message: string;
}
const ErrorState: React.FC<ErrorStateProps> = ({ message }) => (
    <div className="bg-red-900/20 border border-red-500/30 text-red-300 p-4 rounded-lg text-center max-w-2xl mx-auto">
        <h3 className="font-bold text-red-200 mb-2">An Error Occurred</h3>
        <p className="text-sm">{message}</p>
    </div>
);

interface SuccessStateProps {
    entry: DictionaryEntry;
}
const SuccessState: React.FC<SuccessStateProps> = ({ entry }) => (
    <div className="w-full max-w-4xl mx-auto bg-slate-800/50 rounded-lg overflow-hidden animate-fade-in">
        <div className="bg-black">
            <img src={entry.imageUrl} alt={`AI visualization of ${entry.term}`} className="w-full h-auto aspect-video object-cover" />
        </div>
        <div className="p-6 md:p-8">
            <h2 className="text-2xl md:text-3xl font-bold text-white capitalize">{entry.term}</h2>
            <p className="mt-4 text-slate-300 leading-relaxed">{entry.definition}</p>
        </div>
    </div>
);

const App: React.FC = () => {
    const [isLoading, setIsLoading] = useState<boolean>(false);
    const [error, setError] = useState<string | null>(null);
    const [entry, setEntry] = useState<DictionaryEntry | null>(null);
    const [activeTerm, setActiveTerm] = useState<string>('');
    
    const predefinedTerms = ['Connection', 'Identity', 'Intimacy', 'Algorithm', 'Bias', 'Consent', 'Persona'];

    const handleSearch = useCallback(async (term: string) => {
        setIsLoading(true);
        setError(null);
        setEntry(null);
        setActiveTerm(term);
        try {
            const result = await generateContentForTerm(term);
            setEntry(result);
        } catch (e) {
            if (e instanceof Error) {
                setError(e.message);
            } else {
                setError('An unknown error occurred.');
            }
        } finally {
            setIsLoading(false);
        }
    }, []);

    const renderContent = () => {
        if (isLoading) {
            return <LoadingState term={activeTerm} />;
        }
        if (error) {
            return <ErrorState message={error} />;
        }
        if (entry) {
            return <SuccessState entry={entry} />;
        }
        return <WelcomeState />;
    };

    return (
        <div className="min-h-screen text-slate-200 font-sans antialiased">
            <style>
                {`
                @keyframes fade-in {
                    from { opacity: 0; transform: translateY(10px); }
                    to { opacity: 1; transform: translateY(0); }
                }
                .animate-fade-in {
                    animation: fade-in 0.5s ease-out forwards;
                }
                `}
            </style>
            <div className="container mx-auto px-4 py-8 md:py-12">
                <Header />
                <main className="mt-8">
                    <SearchAndSuggestions onSearch={handleSearch} isLoading={isLoading} predefinedTerms={predefinedTerms} />
                    <div className="mt-8 min-h-[400px] flex items-center justify-center">
                        {renderContent()}
                    </div>
                </main>
            </div>
        </div>
    );
};

export default App;

```
