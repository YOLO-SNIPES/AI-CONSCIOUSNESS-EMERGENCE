# Infinite Wiki Research

- Author: Jacob L. Farmer
- Source (Google Drive): Infinite Wiki Research
- Modified: 2025-08-06T11:16:43.426Z
- Category: gemini/apps
- Provenance: Extracted in the 2026-12-31 deep Drive/Docs sweep for YOLO-SNIPES/AI-CONSCIOUSNESS-EMERGENCE; plain-text extract, formatting not preserved. Excluded-tool, private-location, email and share-link mentions redacted where present.
- Note: AI Studio applet source bundle extracted as text (all files in the applet zip).

---

## metadata.json

```
{
  "name": "Infinite Wiki Research",
  "description": "Explore an infinite wiki where every word is a hyperlink to descriptions generated in real-time ",
  "requestFramePermissions": [],
  "prompt": ""
}
```

## index.tsx

```
/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
*/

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

## App.tsx

```
/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
*/

import React, { useState, useEffect, useCallback } from 'react';
import { streamDefinition, analyzeAndColorize, WordCategory, analyzeJourney, JourneyAnalysisData, analyzeSourcesForDisclaimer } from './services/geminiService';
import ContentDisplay from './components/ContentDisplay';
import SearchBar from './components/SearchBar';
import LoadingSkeleton from './components/LoadingSkeleton';
import JourneyMapDisplay from './components/JourneyMapDisplay';
import ColorKey from './ColorKey';
import SourceManagerModal from './components/SourceManagerModal';
import SourceAnalysisView from './components/SourceAnalysisView';
import ThemeToggle from './components/ThemeToggle';

// A curated list of "banger" words and phrases for the random button.
const PREDEFINED_WORDS = [
  'Balance', 'Harmony', 'Discord', 'Unity', 'Fragmentation', 'Clarity', 'Ambiguity', 'Presence', 'Absence', 'Creation', 'Destruction', 'Light', 'Shadow', 'Beginning', 'Ending', 'Rising', 'Falling', 'Connection', 'Isolation', 'Hope', 'Despair',
  'Order and chaos', 'Light and shadow', 'Sound and silence', 'Form and formlessness', 'Being and nonbeing', 'Presence and absence', 'Motion and stillness', 'Unity and multiplicity', 'Finite and infinite', 'Sacred and profane', 'Memory and forgetting', 'Question and answer', 'Search and discovery', 'Journey and destination', 'Dream and reality', 'Time and eternity', 'Self and other', 'Known and unknown', 'Spoken and unspoken', 'Visible and invisible',
  'Zigzag', 'Waves', 'Spiral', 'Bounce', 'Slant', 'Drip', 'Stretch', 'Squeeze', 'Float', 'Fall', 'Spin', 'Melt', 'Rise', 'Twist', 'Explode', 'Stack', 'Mirror', 'Echo', 'Vibrate',
  'Gravity', 'Friction', 'Momentum', 'Inertia', 'Turbulence', 'Pressure', 'Tension', 'Oscillate', 'Fractal', 'Quantum', 'Entropy', 'Vortex', 'Resonance', 'Equilibrium', 'Centrifuge', 'Elastic', 'Viscous', 'Refract', 'Diffuse', 'Cascade', 'Levitate', 'Magnetize', 'Polarize', 'Accelerate', 'Compress', 'Undulate',
  'Liminal', 'Ephemeral', 'Paradox', 'Zeitgeist', 'Metamorphosis', 'Synesthesia', 'Recursion', 'Emergence', 'Dialectic', 'Apophenia', 'Limbo', 'Flux', 'Sublime', 'Uncanny', 'Palimpsest', 'Chimera', 'Void', 'Transcend', 'Ineffable', 'Qualia', 'Gestalt', 'Simulacra', 'Abyssal',
  'Existential', 'Nihilism', 'Solipsism', 'Phenomenology', 'Hermeneutics', 'Deconstruction', 'Postmodern', 'Absurdism', 'Catharsis', 'Epiphany', 'Melancholy', 'Nostalgia', 'Longing', 'Reverie', 'Pathos', 'Ethos', 'Logos', 'Mythos', 'Anamnesis', 'Intertextuality', 'Metafiction', 'Stream', 'Lacuna', 'Caesura', 'Enjambment'
];
const UNIQUE_WORDS = [...new Set(PREDEFINED_WORDS)];

export interface Source {
  id: number;
  type: 'pasted' | 'file';
  name: string;
  content: string;
}

type SourceAnalysisState = 'idle' | 'analyzing' | 'displaying' | 'error';
type Theme = 'light' | 'dark';

const App: React.FC = () => {
  const [history, setHistory] = useState<string[]>(['Hypertext']);
  const [content, setContent] = useState<string>('');
  const [isLoading, setIsLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);
  const [journeyAnalysis, setJourneyAnalysis] = useState<JourneyAnalysisData | null>(null);
  const [generationTime, setGenerationTime] = useState<number | null>(null);
  const [wordCategories, setWordCategories] = useState<Record<string, WordCategory> | null>(null);

  // State for source management
  const [sources, setSources] = useState<Source[]>([]);
  const [isSourceModalOpen, setIsSourceModalOpen] = useState<boolean>(false);
  
  // State for the new source validation flow
  const [sourceAnalysisState, setSourceAnalysisState] = useState<SourceAnalysisState>('idle');
  const [pendingSources, setPendingSources] = useState<Source[] | null>(null);
  const [sourceDisclaimer, setSourceDisclaimer] = useState<string | null>(null);

  // State for theme
  const [theme, setTheme] = useState<Theme>('light');

  // Effect for initializing and managing theme
  useEffect(() => {
    const savedTheme = localStorage.getItem('theme') as Theme | null;
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    if (savedTheme) {
      setTheme(savedTheme);
    } else if (prefersDark) {
      setTheme('dark');
    }
  }, []);

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('theme', theme);
  }, [theme]);

  const toggleTheme = () => {
    setTheme(prevTheme => (prevTheme === 'light' ? 'dark' : 'light'));
  };

  const currentTopic = history[history.length - 1];
  const isSourcedMode = sources.length > 0;
  const sourceContent = sources.map(s => s.content);

  useEffect(() => {
    if (sourceAnalysisState !== 'idle') return; // Don't run this effect during source analysis

    if (!currentTopic) {
      setIsLoading(false);
      return;
    }

    let isCancelled = false;

    const fetchContentAndAnalysis = async () => {
      setIsLoading(true);
      setError(null);
      setContent('');
      setGenerationTime(null);
      setWordCategories(null);
      const startTime = performance.now();

      if (history.length > 1 || (isSourcedMode && history.length > 0)) {
        analyzeJourney(history, sourceContent)
          .then(analysis => {
            if (!isCancelled) setJourneyAnalysis(analysis);
          })
          .catch(err => {
            if (!isCancelled) console.warn("Failed to generate journey analysis:", err);
          });
      } else {
        setJourneyAnalysis(null);
      }

      let accumulatedContent = '';
      try {
        for await (const chunk of streamDefinition(currentTopic, sourceContent)) {
          if (isCancelled) break;
          
          if (chunk.startsWith('Error:')) {
            throw new Error(chunk);
          }
          accumulatedContent += chunk;
          if (!isCancelled) {
            setContent(accumulatedContent);
          }
        }
      } catch (e: unknown) {
        if (!isCancelled) {
          const errorMessage = e instanceof Error ? e.message : 'An unknown error occurred';
          setError(errorMessage);
          setContent('');
          console.error(e);
        }
      } finally {
        if (!isCancelled) {
          const endTime = performance.now();
          setGenerationTime(endTime - startTime);
          setIsLoading(false);

          if (accumulatedContent && !error) {
            analyzeAndColorize(accumulatedContent, sourceContent)
              .then(categories => {
                if (!isCancelled) setWordCategories(categories);
              })
              .catch(err => {
                console.warn("Could not analyze and colorize content:", err);
                if (!isCancelled) setWordCategories(null);
              });
          }
        }
      }
    };

    fetchContentAndAnalysis();
    
    return () => {
      isCancelled = true;
    };
  }, [history, sources, sourceAnalysisState]); // Depend on sourceAnalysisState to re-trigger after it's idle

  // Effect to handle the source analysis flow
  useEffect(() => {
    if (sourceAnalysisState === 'analyzing' && pendingSources) {
      let isCancelled = false;
      
      const analyze = async () => {
        try {
          const disclaimer = await analyzeSourcesForDisclaimer(pendingSources.map(s => s.content));
          if (!isCancelled) {
            setSourceDisclaimer(disclaimer);
            setSourceAnalysisState('displaying');
          }
        } catch (err) {
          console.error("Failed to analyze sources for disclaimer:", err);
          if (!isCancelled) {
             setSourceDisclaimer(err instanceof Error ? err.message : 'An unknown error occurred during analysis.');
             setSourceAnalysisState('error');
          }
        }
      };
      
      analyze();
      
      return () => { isCancelled = true; };
    }
  }, [sourceAnalysisState, pendingSources]);

  const handleWordClick = useCallback((word: string) => {
    const newTopic = word.trim();
    if (newTopic && newTopic.toLowerCase() !== currentTopic?.toLowerCase()) {
      setHistory(prev => [...prev, newTopic]);
    }
  }, [currentTopic]);

  const handleSearch = useCallback((topic: string) => {
    const newTopic = topic.trim();
    if (newTopic && newTopic.toLowerCase() !== currentTopic?.toLowerCase()) {
      setJourneyAnalysis(null);
      setHistory([newTopic]);
    }
  }, [currentTopic]);

  const handleRandom = useCallback(() => {
    const randomIndex = Math.floor(Math.random() * UNIQUE_WORDS.length);
    let randomWord = UNIQUE_WORDS[randomIndex];

    if (randomWord.toLowerCase() === currentTopic?.toLowerCase()) {
      randomWord = UNIQUE_WORDS[(randomIndex + 1) % UNIQUE_WORDS.length];
    }
    setJourneyAnalysis(null);
    setHistory([randomWord]);
  }, [currentTopic]);
  
  const handleSourcesSave = useCallback((newSources: Source[]) => {
    if (newSources.length > 0) {
      setPendingSources(newSources);
      setSourceDisclaimer(null);
      setSourceAnalysisState('analyzing');
    } else {
      // If clearing sources, just reset immediately
      setSources([]);
      setContent('');
      setError(null);
      setJourneyAnalysis(null);
      setWordCategories(null);
      setHistory(['Hypertext']);
    }
  }, []);

  const handleAcceptDisclaimer = useCallback(() => {
    if (pendingSources) {
      setSources(pendingSources);
      // Reset app state for a fresh start with the new sources
      setContent('');
      setError(null);
      setJourneyAnalysis(null);
      setWordCategories(null);
      setHistory([]); // Clear history, forcing user to search
    }
    // End the analysis flow
    setSourceAnalysisState('idle');
    setPendingSources(null);
    setSourceDisclaimer(null);
  }, [pendingSources]);

  // Main render logic
  if (sourceAnalysisState !== 'idle') {
    return (
      <SourceAnalysisView 
        analysisState={sourceAnalysisState}
        disclaimer={sourceDisclaimer}
        onAccept={handleAcceptDisclaimer}
      />
    );
  }

  return (
    <div>
      <SearchBar 
        onSearch={handleSearch} 
        onRandom={handleRandom} 
        isLoading={isLoading}
        onManageSources={() => setIsSourceModalOpen(true)}
        isSourcedMode={isSourcedMode}
      />
      
      <header style={{ textAlign: 'center', marginBottom: '2rem' }}>
        <h1 style={{ letterSpacing: '0.2em', textTransform: 'uppercase' }}>
          INFINITE WIKI
        </h1>
        {isSourcedMode && <p className="mode-indicator">Sourced Mode Active</p>}
        <JourneyMapDisplay analysisData={journeyAnalysis} isLoading={isLoading && !journeyAnalysis && !!currentTopic} />
      </header>
      
      <main>
        {history.length > 0 ? (
          <div>
            <h2 style={{ marginBottom: '2rem', textTransform: 'capitalize' }}>
              {currentTopic}
            </h2>

            {error && (
              <div style={{ border: '1px solid #cc0000', padding: '1rem', color: '#cc0000' }}>
                <p style={{ margin: 0 }}>An Error Occurred</p>
                <p style={{ marginTop: '0.5rem', margin: 0 }}>{error}</p>
              </div>
            )}
            
            {isLoading && content.length === 0 && !error && (
              <LoadingSkeleton />
            )}

            {content.length > 0 && !error && (
               <ContentDisplay 
                 content={content} 
                 isLoading={isLoading} 
                 onWordClick={handleWordClick}
                 wordCategories={wordCategories}
               />
            )}

            {!isLoading && !error && content.length === 0 && (
              <div style={{ color: '#888', padding: '2rem 0' }}>
                <p>Content could not be generated for this topic.</p>
              </div>
            )}
          </div>
        ) : (
          <div style={{ textAlign: 'center', color: '#888', padding: '2rem 0' }}>
            <p>Sources loaded. Please use the search bar to explore your documents.</p>
          </div>
        )}
      </main>

      <footer className="sticky-footer">
        <div className="footer-content">
          <p className="footer-text" style={{ margin: 0 }}>
            Infinite Wiki by <a href="https://x.com/dev_valladares" target="_blank" rel="noopener noreferrer">Dev Valladares</a> · Version customized by <a href="https://x.com/YOLO_SNIPES" target="_blank" rel="noopener noreferrer">YOLO SNIPES</a> · Generated by Gemini 2.5 Flash
            {generationTime && ` · ${Math.round(generationTime)}ms`}
          </p>
          <ColorKey />
          <ThemeToggle theme={theme} onToggle={toggleTheme} />
        </div>
      </footer>

      <SourceManagerModal
        isOpen={isSourceModalOpen}
        onClose={() => setIsSourceModalOpen(false)}
        onSave={handleSourcesSave}
        initialSources={sources}
      />
    </div>
  );
};

export default App;
```

## components/AsciiArtDisplay.tsx

```
/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
*/
import React from 'react';

interface AsciiArtDisplayProps {
  map: string;
  isStreaming: boolean;
}

const AsciiArtDisplay: React.FC<AsciiArtDisplayProps> = ({ map, isStreaming }) => {
  return (
    <div className="ascii-map-container">
      <pre className="journey-map" aria-label="Journey map">
        {map}
        {isStreaming && <span className="blinking-cursor">|</span>}
      </pre>
    </div>
  );
};

export default AsciiArtDisplay;

```

## components/ContentDisplay.tsx

```
/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
*/
import React from 'react';
import type { WordCategory } from '../services/geminiService';

interface ContentDisplayProps {
  content: string;
  isLoading: boolean;
  onWordClick: (word: string) => void;
  wordCategories: Record<string, WordCategory> | null;
}

const InteractiveContent: React.FC<{
  content: string;
  onWordClick: (word: string) => void;
  wordCategories: Record<string, WordCategory> | null;
}> = ({ content, onWordClick, wordCategories }) => {
  const words = content.split(/(\s+)/).filter(Boolean); // Keep whitespace for spacing

  return (
    <p style={{ margin: 0 }}>
      {words.map((word, index) => {
        // Only make non-whitespace words clickable
        if (/\S/.test(word)) {
          const cleanWord = word.replace(/[.,!?;:()"']/g, '');
          const lookupWord = cleanWord.toLowerCase();
          const category = wordCategories ? wordCategories[lookupWord] : null;
          const className = `interactive-word ${category ? `word--${category}` : ''}`;
          
          if (cleanWord) {
            return (
              <button
                key={index}
                onClick={() => onWordClick(cleanWord)}
                className={className}
                aria-label={`Learn more about ${cleanWord}`}
                title={category ? `Category: ${category}` : undefined}
              >
                {word}
              </button>
            );
          }
        }
        // Render whitespace as-is
        return <span key={index}>{word}</span>;
      })}
    </p>
  );
};

const StreamingContent: React.FC<{ content: string }> = ({ content }) => (
  <p style={{ margin: 0 }}>
    {content}
    <span className="blinking-cursor">|</span>
  </p>
);

const ContentDisplay: React.FC<ContentDisplayProps> = ({ content, isLoading, onWordClick, wordCategories }) => {
  if (isLoading) {
    return <StreamingContent content={content} />;
  }
  
  if (content) {
    return <InteractiveContent content={content} onWordClick={onWordClick} wordCategories={wordCategories} />;
  }

  return null;
};

export default ContentDisplay;
```

## components/SearchBar.tsx

```
/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
*/
import React, { useState } from 'react';

interface SearchBarProps {
  onSearch: (query: string) => void;
  onRandom: () => void;
  isLoading: boolean;
  onManageSources: () => void;
  isSourcedMode: boolean;
}

const SearchBar: React.FC<SearchBarProps> = ({ onSearch, onRandom, isLoading, onManageSources, isSourcedMode }) => {
  const [query, setQuery] = useState('');

  const handleSubmit = (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (query.trim() && !isLoading) {
      onSearch(query.trim());
      setQuery(''); // Clear the input field after search
    }
  };

  return (
    <div className="search-container">
      <button onClick={onManageSources} className="manage-sources-button" disabled={isLoading}>
        Sources
      </button>
      <form onSubmit={handleSubmit} className="search-form" role="search">
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder={isSourcedMode ? "Search in sources" : "Search"}
          className="search-input"
          aria-label="Search for a topic"
          disabled={isLoading}
        />
      </form>
      <button 
        onClick={onRandom} 
        className="random-button" 
        disabled={isLoading || isSourcedMode}
        title={isSourcedMode ? "Random is disabled in Sourced Mode" : "Get a random topic"}
      >
        Random
      </button>
    </div>
  );
};

export default SearchBar;
```

## components/LoadingSkeleton.tsx

```
/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
*/
import React from 'react';

const LoadingSkeleton: React.FC = () => {
  const barStyle: React.CSSProperties = {
    height: '1rem',
    backgroundColor: 'var(--skeleton-bg)',
    marginBottom: '0.75rem',
  };

  return (
    <div aria-label="Loading content..." role="progressbar">
      <div style={{ ...barStyle, width: '100%' }}></div>
      <div style={{ ...barStyle, width: '83.33%' }}></div>
      <div style={{ ...barStyle, width: '100%' }}></div>
      <div style={{ ...barStyle, width: '75%' }}></div>
      <div style={{ ...barStyle, width: '66.66%' }}></div>
    </div>
  );
};

export default LoadingSkeleton;
```

## services/geminiService.ts

```
/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
*/

import {GoogleGenAI, Type} from '@google/genai';

// This check is for development-time feedback.
if (!process.env.API_KEY) {
  console.error(
    'API_KEY environment variable is not set. The application will not be able to connect to the Gemini API.',
  );
}

// The "!" asserts API_KEY is non-null after the check.
const ai = new GoogleGenAI({apiKey: process.env.API_KEY!});
const modelName = 'gemini-2.5-flash';

export interface JourneyAnalysisData {
  map: string;
  theme: string;
  coherence: number;
  divergence: number;
}

export type WordCategory = 'noun' | 'verb' | 'adjective' | 'concept';

export interface ColorizedWord {
  word: string;
  category: WordCategory;
}

interface DisclaimerResponse {
  disclaimer: string;
}

/**
 * Builds a preamble string containing all the provided sources.
 * This is used to give context to the AI.
 * @param sources An array of source text strings.
 * @returns A formatted string with all sources or an empty string if no sources.
 */
function buildSourcesPreamble(sources: string[]): string {
  if (!sources || sources.length === 0) {
    return '';
  }
  const sourceBlocks = sources.map((content, index) => 
    `--- SOURCE ${index + 1} ---\n${content}`
  ).join('\n\n');

  return `You are a research assistant. Your knowledge is strictly limited to the provided sources. Do not use any external knowledge. If an answer cannot be found in the sources, state that clearly and do not invent information.\n\n${sourceBlocks}\n\n---\n\n`;
}

/**
 * Streams a definition for a given topic from the Gemini API, optionally using provided sources.
 * @param topic The word or term to define.
 * @param sources An optional array of source texts to constrain the AI's knowledge.
 * @returns An async generator that yields text chunks of the definition.
 */
export async function* streamDefinition(
  topic: string,
  sources: string[] = [],
): AsyncGenerator<string, void, undefined> {
  if (!process.env.API_KEY) {
    yield 'Error: API_KEY is not configured. Please check your environment variables to continue.';
    return;
  }

  const sourcesPreamble = buildSourcesPreamble(sources);
  const userPrompt = sourcesPreamble
    ? `Based ONLY on the sources provided above, provide a concise, single-paragraph encyclopedia-style definition for the term: "${topic}". Do not use markdown, titles, or any special formatting. Respond with only the text of the definition itself.`
    : `Provide a concise, single-paragraph encyclopedia-style definition for the term: "${topic}". Be informative and neutral. Do not use markdown, titles, or any special formatting. Respond with only the text of the definition itself.`;
  
  const prompt = sourcesPreamble + userPrompt;

  try {
    const response = await ai.models.generateContentStream({
      model: modelName,
      contents: prompt,
      config: {
        thinkingConfig: { thinkingBudget: 0 },
      },
    });

    for await (const chunk of response) {
      if (chunk.text) {
        yield chunk.text;
      }
    }
  } catch (error) {
    console.error('Error streaming from Gemini:', error);
    const errorMessage =
      error instanceof Error ? error.message : 'An unknown error occurred.';
    yield `Error: Could not generate content for "${topic}". ${errorMessage}`;
    throw new Error(errorMessage);
  }
}

/**
 * Analyzes a user's navigation journey, optionally within the context of provided sources.
 * @param history An array of topics the user has visited.
 * @param sources An optional array of source texts to constrain the AI's knowledge.
 * @returns A promise resolving to JourneyAnalysisData.
 */
export async function analyzeJourney(history: string[], sources: string[] = []): Promise<JourneyAnalysisData> {
  if (!process.env.API_KEY) {
    throw new Error('API_KEY is not configured.');
  }

  const path = history.join(' → ');
  const sourcesPreamble = buildSourcesPreamble(sources);
  const userPrompt = sourcesPreamble
    ? `Based ONLY on the provided sources, analyze the conceptual journey: "${path}". If topics are not in the sources, scores should be low.`
    : `You are an academic tool for analyzing conceptual journeys. The user has navigated the following path in an encyclopedia: "${path}". Analyze this journey.`;

  const instructions = `
Provide the following in a JSON object:
1.  "map": A compact, single-string ASCII art graph of the path. Use "->" for links. Keep it under 10 lines and 60 characters wide.
2.  "theme": A concise (3-5 word) "Emergent Theme" that synthesizes the entire journey.
3.  "coherence": A numerical score (0-100) of how conceptually related the topics are. 100 is very related.
4.  "divergence": A numerical score (0-100) of how much the journey jumps between different fields. 100 is high divergence.

Return ONLY the raw JSON object.`;
  
  const prompt = sourcesPreamble + userPrompt + instructions;
  
  try {
    const response = await ai.models.generateContent({
      model: modelName,
      contents: prompt,
      config: {
        responseMimeType: 'application/json',
        responseSchema: {
          type: Type.OBJECT,
          properties: {
            map: { type: Type.STRING },
            theme: { type: Type.STRING },
            coherence: { type: Type.NUMBER },
            divergence: { type: Type.NUMBER },
          },
          required: ['map', 'theme', 'coherence', 'divergence'],
        }
      }
    });

    const parsedData = JSON.parse(response.text) as JourneyAnalysisData;

    if (
      typeof parsedData.map !== 'string' ||
      typeof parsedData.theme !== 'string' ||
      typeof parsedData.coherence !== 'number' ||
      typeof parsedData.divergence !== 'number'
    ) {
      throw new Error('Invalid data structure in journey analysis response.');
    }

    return parsedData;

  } catch (error) {
    console.error('Error analyzing journey:', error);
    throw new Error('Failed to analyze journey.');
  }
}

/**
 * Analyzes content to categorize significant words, optionally within the context of provided sources.
 * @param content The text content to analyze.
 * @param sources An optional array of source texts to constrain the AI's knowledge.
 * @returns A promise that resolves to a map of words to their categories.
 */
export async function analyzeAndColorize(content: string, sources: string[] = []): Promise<Record<string, WordCategory>> {
  if (!process.env.API_KEY) {
    throw new Error('API_KEY is not configured.');
  }
  
  const sourcesPreamble = buildSourcesPreamble(sources);
  const userPrompt = sourcesPreamble
    ? `From the following text, which is based on the provided sources, identify significant nouns, verbs, adjectives, and abstract concepts.`
    : `Analyze the provided text and identify significant nouns (people, places, things), verbs (actions), adjectives (descriptions), and abstract concepts.`;
  
  const instructions = ` For each identified word, provide its lowercase, cleaned form (no punctuation) and its category.

Text:
"${content}"

Return the result as a JSON array of objects.`;
  
  const prompt = sourcesPreamble + userPrompt + instructions;

  try {
    const response = await ai.models.generateContent({
      model: 'gemini-2.5-flash',
      contents: prompt,
      config: {
        responseMimeType: "application/json",
        responseSchema: {
          type: Type.ARRAY,
          items: {
            type: Type.OBJECT,
            properties: {
              word: { type: Type.STRING },
              category: { type: Type.STRING, enum: ['noun', 'verb', 'adjective', 'concept'] }
            },
            required: ['word', 'category']
          }
        }
      }
    });

    const parsedData = JSON.parse(response.text) as ColorizedWord[];
    
    const wordMap: Record<string, WordCategory> = {};
    for (const item of parsedData) {
      if (item.word && item.category) {
        wordMap[item.word.toLowerCase()] = item.category;
      }
    }
    return wordMap;

  } catch (error) {
    console.error('Error analyzing content for colorization:', error);
    throw new Error('Failed to analyze and colorize content.');
  }
}

/**
 * Analyzes user-provided sources to generate a critical disclaimer.
 * @param sources An array of source texts.
 * @returns A promise that resolves to the disclaimer string.
 */
export async function analyzeSourcesForDisclaimer(sources: string[]): Promise<string> {
  if (!process.env.API_KEY) {
    throw new Error('API_KEY is not configured.');
  }
  if (sources.length === 0) {
    return 'No sources provided for analysis.';
  }

  const systemInstruction = "You are an AI research assistant specializing in critical analysis and fact-checking. Your task is to analyze user-provided text sources, compare them against your general knowledge of the world and recent events, and generate a neutral, informative disclaimer about the sources' content.";
  
  const sourceBlocks = sources.map((content, index) => 
    `--- SOURCE ${index + 1} ---\n${content}`
  ).join('\n\n');

  const userPrompt = `Analyze the following source documents. Based on your analysis, generate a concise disclaimer in a single paragraph. This disclaimer should:
1.  Identify the main topics or claims made in the sources.
2.  Point out any potential inaccuracies, outdated information, or significant biases when compared to established public knowledge.
3.  Briefly mention if the topics touch on sensitive or legally complex areas (e.g., legal advice, medical information) without giving advice yourself.
4.  Conclude with a neutral statement advising the user to verify critical information.

Do not be accusatory. The goal is to provide helpful context.

--- SOURCES ---
${sourceBlocks}
`;

  try {
    const response = await ai.models.generateContent({
      model: modelName,
      contents: userPrompt,
      config: {
        systemInstruction: systemInstruction,
        responseMimeType: 'application/json',
        responseSchema: {
          type: Type.OBJECT,
          properties: {
            disclaimer: { type: Type.STRING, description: "A single-paragraph disclaimer summarizing the analysis of the provided source texts." }
          },
          required: ['disclaimer'],
        }
      }
    });

    const parsedData = JSON.parse(response.text) as DisclaimerResponse;

    if (typeof parsedData.disclaimer !== 'string') {
      throw new Error('Invalid data structure in disclaimer response.');
    }
    
    return parsedData.disclaimer;

  } catch (error) {
    console.error('Error generating source disclaimer:', error);
    throw new Error('Failed to generate source disclaimer.');
  }
}
```

## metadata-1.json

```
{
  "name": "Infinite Wiki ASCII 11",
  "description": "An encyclopedia where every word is a link. Click any word to dive deeper into an endless chain of knowledge, powered by the fast Gemini Flash model.",
  "requestFramePermissions": [],
  "prompt": ""
}
```

## index.html

```
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Infinite Wiki</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Kosugi&display=swap" rel="stylesheet">
    <style>
      :root {
        --bg-color: #ffffff;
        --text-color: #000000;
        --text-color-light: #555;
        --text-color-subtle: #888;
        --link-hover-color: #0000ff;
        --border-color: #eee;
        --border-color-light: #ccc;
        --skeleton-bg: #e0e0e0;
        --cursor-color: #000000;
        --disabled-color: #ccc;
        --progress-bar-bg: #e0e0e0;
        --progress-bar-fill: #333;
        --button-danger-text: #e74c3c;
        --button-danger-bg-hover: #e74c3c;
        --button-danger-text-hover: #fff;
        --button-primary-bg: #3498db;
        --button-primary-border: #3498db;
        --button-primary-text: #fff;
        --button-secondary-bg: #333;
        --button-secondary-border: #333;
        --button-secondary-text: #fff;
        --modal-overlay-bg: rgba(0, 0, 0, 0.6);
        --modal-bg: #ffffff;
        --modal-shadow: 0 5px 15px rgba(0,0,0,0.3);
        --disclaimer-bg: #f9f9f9;
        --disclaimer-border: #eee;
        --disclaimer-text: #333;
        --disclaimer-error-border: #e74c3c;
        --ascii-map-bg: #f5f5f5;
        --ascii-map-border: #e0e0e0;
      }

      [data-theme="dark"] {
        --bg-color: #1a1a1a;
        --text-color: #e0e0e0;
        --text-color-light: #aaa;
        --text-color-subtle: #777;
        --link-hover-color: #8ab4f8;
        --border-color: #333;
        --border-color-light: #555;
        --skeleton-bg: #333;
        --cursor-color: #e0e0e0;
        --disabled-color: #555;
        --progress-bar-bg: #444;
        --progress-bar-fill: #e0e0e0;
        --button-danger-text: #ff8a80;
        --button-danger-bg-hover: #ff8a80;
        --button-danger-text-hover: #1a1a1a;
        --button-primary-bg: #8ab4f8;
        --button-primary-border: #8ab4f8;
        --button-primary-text: #1a1a1a;
        --button-secondary-bg: #e0e0e0;
        --button-secondary-border: #e0e0e0;
        --button-secondary-text: #1a1a1a;
        --modal-overlay-bg: rgba(0, 0, 0, 0.7);
        --modal-bg: #2c2c2c;
        --modal-shadow: 0 5px 15px rgba(0,0,0,0.5);
        --disclaimer-bg: #222;
        --disclaimer-border: #444;
        --disclaimer-text: #e0e0e0;
        --disclaimer-error-border: #ff8a80;
        --ascii-map-bg: #252525;
        --ascii-map-border: #383838;
      }

      @keyframes blink {
        from, to { opacity: 1 }
        50% { opacity: 0; }
      }

      html {
        background-color: var(--bg-color); /* Apply to html for full page background */
      }

      body {
        background-color: var(--bg-color);
        color: var(--text-color);
        font-family: 'Kosugi', sans-serif;
        font-size: 1.1rem;
        line-height: 1.6;
        margin: 0;
        padding: 2rem 2rem 8rem 2rem;
        transition: background-color 0.2s ease, color 0.2s ease;
      }
      #root {
        max-width: 65ch;
        margin: auto;
      }
      h1, h2, h3, h4, h5, h6 {
        font-size: 1em;
        margin: 0;
        font-weight: normal;
      }
      button {
        background: none;
        border: none;
        padding: 0;
        font: inherit;
        color: inherit;
        cursor: pointer;
      }
      .interactive-word {
        color: var(--text-color);
        text-decoration: none;
        transition: filter 0.2s ease-in-out, color 0.2s ease-in-out;
      }
      .interactive-word:hover {
        text-decoration: underline;
        filter: brightness(75%);
      }
      [data-theme="dark"] .interactive-word:hover {
        filter: brightness(125%);
      }

      /* Color-coded word styles */
      .word--noun { color: #3498db; }
      .word--verb { color: #e74c3c; }
      .word--adjective { color: #9b59b6; }
      .word--concept { color: #f1c40f; }

      .footer-text {
        font-size: 0.9em;
        color: var(--text-color-subtle);
      }
      .footer-text a {
        color: inherit;
        text-decoration: none;
        transition: color 0.2s ease-in-out;
      }
      .footer-text a:hover {
        color: var(--link-hover-color);
        text-decoration: underline;
      }
      
      /* ASCII Art Map Container */
      .ascii-map-container {
        background-color: var(--ascii-map-bg);
        border: 1px solid var(--ascii-map-border);
        border-radius: 4px;
        padding: 1rem;
        margin: 2rem 0;
        transition: background-color 0.2s ease, border-color 0.2s ease;
      }

      .journey-map {
        font-family: monospace;
        text-align: left;
        white-space: pre;
        color: var(--text-color-subtle);
        margin: 0;
        line-height: 1.1;
        font-size: 0.8em;
      }
      .blinking-cursor {
        animation: blink 1s step-end infinite;
        color: var(--cursor-color);
      }
      
      .search-container {
        display: flex;
        align-items: baseline;
        gap: 1rem;
        margin-bottom: 3rem;
      }

      .search-form {
        flex-grow: 1;
      }

      .search-input {
        width: 100%;
        padding: 0.5rem 0.2rem;
        font: inherit;
        color: inherit;
        border: none;
        border-bottom: 1px solid transparent;
        background-color: transparent;
        box-sizing: border-box;
        outline: none;
      }
      
      .search-input:disabled {
        color: var(--disabled-color);
      }

      .search-input::placeholder {
        color: var(--text-color);
        opacity: 1;
      }

      [data-theme="dark"] .search-input::placeholder {
        color: var(--text-color-light);
      }
      
      .random-button, .manage-sources-button {
        background: none;
        border: none;
        padding: 0.5rem 0;
        font: inherit;
        color: var(--text-color);
        cursor: pointer;
        white-space: nowrap;
      }
      
      .random-button:hover:not(:disabled),
      .manage-sources-button:hover:not(:disabled) {
        color: var(--link-hover-color);
      }

      .random-button:disabled,
      .manage-sources-button:disabled {
        color: var(--disabled-color);
        cursor: not-allowed;
      }

      .random-button {
        font-size: 0.9em;
      }

      .sticky-footer {
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        width: 100%;
        padding: 1rem 0;
        background-color: var(--bg-color);
        border-top: 1px solid var(--border-color);
        z-index: 10;
        transition: background-color 0.2s ease, border-color 0.2s ease;
      }
      
      .footer-content {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 0.5rem;
      }

      .color-legend {
        display: flex;
        gap: 1rem;
        justify-content: center;
        font-size: 0.8em;
        color: var(--text-color-light);
      }

      .legend-item {
        display: flex;
        align-items: center;
        gap: 0.3rem;
      }

      .legend-color-box {
        width: 12px;
        height: 12px;
        display: inline-block;
        border-radius: 2px;
      }

      .journey-metrics {
        font-size: 0.9em;
        color: var(--text-color-light);
        border-top: 1px solid var(--border-color);
        padding-top: 1rem;
        margin-top: -1rem; /* Adjust to connect with the map container */
        text-align: left;
      }
      .metrics-header {
        text-transform: uppercase;
        font-size: 0.9em;
        letter-spacing: 0.1em;
        margin-bottom: 0.5rem;
      }
      .metric-item {
        margin-bottom: 0.5rem;
      }
      .metric-label {
        font-weight: bold;
      }
      .progress-bar-container {
        background-color: var(--progress-bar-bg);
        border-radius: 4px;
        height: 8px;
        width: 100%;
        overflow: hidden;
      }
      .progress-bar {
        background-color: var(--progress-bar-fill);
        height: 100%;
        transition: width 0.5s ease-in-out;
      }
      
      .mode-indicator {
        font-size: 0.8em;
        color: var(--text-color-subtle);
        margin-top: 0.5rem;
        font-style: italic;
      }

      /* Modal Styles */
      .modal-overlay {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-color: var(--modal-overlay-bg);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 1000;
      }

      .modal-content {
        background-color: var(--modal-bg);
        padding: 2rem;
        border-radius: 8px;
        width: 90%;
        max-width: 70ch;
        max-height: 90vh;
        overflow-y: auto;
        box-shadow: var(--modal-shadow);
        transition: background-color 0.2s ease, color 0.2s ease;
      }

      .modal-content h2 {
        margin-top: 0;
        font-weight: bold;
      }

      .source-upload-area {
        margin-bottom: 1.5rem;
        border: 2px dashed var(--border-color-light);
        border-radius: 8px;
        padding: 1rem;
        text-align: center;
        background-color: var(--disclaimer-bg);
      }
      .upload-btn {
        padding: 0.75rem 1.5rem;
        border-radius: 4px;
        font-weight: bold;
        background-color: var(--button-secondary-bg);
        border: 1px solid var(--button-secondary-border);
        color: var(--button-secondary-text);
        cursor: pointer;
        margin-top: 0.5rem;
      }
      .upload-btn:disabled {
        background-color: var(--disabled-color);
        border-color: var(--disabled-color);
        cursor: not-allowed;
        opacity: 0.7;
      }
      .upload-btn:hover:not(:disabled) {
        filter: brightness(120%);
      }

      .source-input-area {
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
        margin: 1.5rem 0;
      }

      .source-input-area textarea {
        width: 100%;
        padding: 0.5rem;
        font: inherit;
        border: 1px solid var(--border-color-light);
        border-radius: 4px;
        box-sizing: border-box;
        background-color: var(--bg-color);
        color: var(--text-color);
      }

      .source-input-area button {
        align-self: flex-end;
        padding: 0.5rem 1rem;
        border: 1px solid var(--button-secondary-border);
        background-color: var(--button-secondary-bg);
        color: var(--button-secondary-text);
        border-radius: 4px;
        cursor: pointer;
      }
      .source-input-area button:disabled {
        background-color: var(--disabled-color);
        border-color: var(--disabled-color);
        cursor: not-allowed;
      }

      .source-list {
        margin-bottom: 2rem;
        max-height: 200px;
        overflow-y: auto;
        border: 1px solid var(--border-color);
        padding: 0.5rem;
      }

      .no-sources-text {
        color: var(--text-color-subtle);
        font-style: italic;
      }

      .source-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 0.5rem;
        padding: 0.5rem;
        border-bottom: 1px solid var(--border-color);
      }
      .source-item:last-child {
        border-bottom: none;
      }

      .source-text-preview {
        font-size: 0.9em;
        color: var(--text-color);
        word-break: break-all;
        flex-grow: 1;
        text-align: left;
      }

      .remove-source-btn {
        font-size: 1.5em;
        color: var(--button-danger-text);
        font-weight: bold;
        flex-shrink: 0;
      }
      .remove-source-btn:hover {
        color: var(--button-danger-text-hover);
      }

      .modal-actions {
        display: flex;
        justify-content: space-between;
        gap: 1rem;
      }

      .modal-actions button {
        padding: 0.75rem 1.5rem;
        border-radius: 4px;
        font-weight: bold;
      }
      
      .clear-sources-btn {
        background: none;
        border: 1px solid var(--button-danger-text);
        color: var(--button-danger-text);
      }
      .clear-sources-btn:hover {
        background-color: var(--button-danger-bg-hover);
        color: var(--button-danger-text-hover);
      }

      .save-sources-btn {
        background-color: var(--button-primary-bg);
        border: 1px solid var(--button-primary-border);
        color: var(--button-primary-text);
      }
      .save-sources-btn:hover {
        filter: brightness(110%);
      }

      /* Source Analysis View Styles */
      .source-analysis-overlay {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-color: var(--bg-color);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 999;
        padding: 2rem;
      }
      .source-analysis-container {
        max-width: 65ch;
        text-align: center;
      }
      .analysis-disclaimer {
        text-align: left;
        color: var(--disclaimer-text);
        background-color: var(--disclaimer-bg);
        border: 1px solid var(--disclaimer-border);
        padding: 1.5rem;
        border-radius: 8px;
        margin-bottom: 2rem;
        line-height: 1.7;
      }
      .analysis-disclaimer-error {
        border-color: var(--disclaimer-error-border);
      }
      .analysis-acknowledge-btn {
        padding: 0.75rem 1.5rem;
        border-radius: 4px;
        font-weight: bold;
        background-color: var(--button-secondary-bg);
        border: 1px solid var(--button-secondary-border);
        color: var(--button-secondary-text);
      }
      .analysis-acknowledge-btn:hover {
        filter: brightness(120%);
      }
      
      /* Theme Toggle Styles */
      .theme-toggle {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        margin-top: 0.75rem;
        font-size: 0.8em;
      }
      .theme-toggle-btn {
        width: 40px;
        height: 22px;
        border-radius: 11px;
        background-color: var(--border-color-light);
        position: relative;
        cursor: pointer;
        transition: background-color 0.2s ease;
      }
      .theme-toggle-knob {
        position: absolute;
        width: 18px;
        height: 18px;
        border-radius: 50%;
        background-color: white;
        top: 2px;
        left: 2px;
        transition: transform 0.2s ease;
      }
      [data-theme="dark"] .theme-toggle-knob {
        transform: translateX(18px);
      }
      [data-theme="dark"] .theme-toggle-btn {
        background-color: var(--button-primary-bg);
      }

      /* Metrics Explanation Styles */
      .metrics-explanation-toggle {
        margin-top: 1rem;
        text-align: center;
      }
      .metrics-explanation-toggle button {
        font-size: 0.9em;
        color: var(--text-color-subtle);
        text-decoration: underline;
        text-underline-offset: 2px;
      }
      .metrics-explanation-toggle button:hover {
        color: var(--link-hover-color);
      }
      .metrics-explanation-content {
        margin-top: 1rem;
        padding: 1rem;
        border: 1px solid var(--border-color);
        border-radius: 4px;
        background-color: var(--disclaimer-bg); /* Reuse a suitable bg color */
        font-size: 0.95em;
        line-height: 1.5;
        color: var(--text-color-light);
      }
      .metrics-explanation-content h4 {
        margin-top: 0;
        margin-bottom: 0.75rem;
        font-weight: bold;
        color: var(--text-color);
      }
      .metrics-explanation-content p {
        margin: 0 0 0.5rem 0;
      }
      .metrics-explanation-content p:last-child {
        margin-bottom: 0;
      }
      .metrics-explanation-content strong {
        color: var(--text-color);
      }

      /* Mobile Responsiveness */
      @media (max-width: 768px) {
        body {
          padding: 1rem 1rem 8rem 1rem;
        }
        h1 {
          letter-spacing: 0.1em;
        }
        .color-legend {
          flex-wrap: wrap;
          gap: 0.5rem 1rem; /* row-gap column-gap */
        }
        .search-container {
          gap: 0.5rem;
          flex-wrap: wrap;
        }
        .footer-content {
          gap: 0.75rem;
        }
        .modal-content {
          padding: 1.5rem;
        }
      }
    </style>
  <script type="importmap">
{
  "imports": {
    "react/": "https://esm.sh/react@^19.1.0/",
    "react": "https://esm.sh/react@^19.1.0",
    "react-dom/": "https://esm.sh/react-dom@^19.1.0/",
    "@google/genai": "https://esm.sh/@google/genai@^1.7.0",
    "pdfjs-dist": "https://esm.sh/pdfjs-dist@4.4.168"
  }
}
</script>
<link rel="stylesheet" href="/index.css">
</head>
  <body>
    <div id="root"></div>
    <script type="module" src="/index.tsx"></script>
  </body>
</html>
```

## index.css

```

```

## ColorKey.tsx

```
/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
*/
import React from 'react';

const LEGEND_ITEMS = [
  { category: 'Noun', color: '#3498db' },
  { category: 'Verb', color: '#e74c3c' },
  { category: 'Adjective', color: '#9b59b6' },
  { category: 'Concept', color: '#f1c40f' },
];

const ColorKey: React.FC = () => {
  return (
    <div className="color-legend" aria-label="Word category color key">
      {LEGEND_ITEMS.map(item => (
        <div key={item.category} className="legend-item">
          <span 
            className="legend-color-box" 
            style={{ backgroundColor: item.color }}
            aria-hidden="true"
          ></span>
          <span>{item.category}</span>
        </div>
      ))}
    </div>
  );
};

export default ColorKey;
```

## components/JourneyMapDisplay.tsx

```
/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
*/
import React, { useState, useEffect } from 'react';
import type { JourneyAnalysisData } from '../services/geminiService';
import AsciiArtDisplay from './AsciiArtDisplay';

interface JourneyMapDisplayProps {
  analysisData: JourneyAnalysisData | null;
  isLoading: boolean;
}

const ProgressBar: React.FC<{ value: number }> = ({ value }) => {
  const clampedValue = Math.max(0, Math.min(100, value));
  return (
    <div className="progress-bar-container">
      <div className="progress-bar" style={{ width: `${clampedValue}%` }}></div>
    </div>
  );
};

const JourneyMapDisplay: React.FC<JourneyMapDisplayProps> = ({ analysisData, isLoading }) => {
  const [visibleMap, setVisibleMap] = useState<string>('');
  const [isStreaming, setIsStreaming] = useState<boolean>(false);
  const [isExplanationVisible, setIsExplanationVisible] = useState(false);

  useEffect(() => {
    let intervalId: number;

    if (analysisData?.map) {
      setVisibleMap('');
      setIsStreaming(true);
      
      const fullMap = analysisData.map;
      let currentIndex = 0;
      
      intervalId = window.setInterval(() => {
        if (currentIndex < fullMap.length) {
          setVisibleMap(prev => prev + fullMap[currentIndex]);
          currentIndex++;
        } else {
          window.clearInterval(intervalId);
          setIsStreaming(false);
        }
      }, 10);

    } else if (isLoading) {
      setVisibleMap('Loading...');
      setIsStreaming(false);
    } else {
      setVisibleMap('');
      setIsStreaming(false);
    }
    
    return () => window.clearInterval(intervalId);
  }, [analysisData, isLoading]);

  return (
    <div>
      <AsciiArtDisplay map={visibleMap} isStreaming={isStreaming} />

      {analysisData && (
        <div className="journey-metrics">
          <div className="metric-item">
            <span className="metric-label">Emergent Theme: </span>
            <span>{analysisData.theme}</span>
          </div>
          <div className="metric-item">
            <span className="metric-label">Coherence: {analysisData.coherence.toFixed(0)}%</span>
            <ProgressBar value={analysisData.coherence} />
          </div>
          <div className="metric-item">
            <span className="metric-label">Divergence: {analysisData.divergence.toFixed(0)}%</span>
            <ProgressBar value={analysisData.divergence} />
          </div>

          <div className="metrics-explanation-toggle">
            <button onClick={() => setIsExplanationVisible(!isExplanationVisible)}>
              {isExplanationVisible ? 'Hide explanation' : 'What do these metrics mean?'}
            </button>
          </div>

          {isExplanationVisible && (
            <div className="metrics-explanation-content">
              <h4>Understanding Your Journey</h4>
              <p>
                <strong>Emergent Theme:</strong> This is the AI's interpretation of the core idea connecting all topics in your journey. It reveals the underlying narrative you've been exploring.
              </p>
              <p>
                <strong>Coherence:</strong> Measures how logically connected the topics are. A high score indicates a focused, deep dive into a single subject.
              </p>
              <p>
                <strong>Divergence:</strong> Measures how much your journey jumps between different fields of knowledge. A high score suggests a creative, cross-disciplinary exploration, linking seemingly unrelated ideas.
              </p>
              <p>
                These metrics help you reflect on your path of discovery, revealing whether you're drilling down into one domain (high Coherence) or building bridges between different ones (high Divergence).
              </p>
            </div>
          )}
        </div>
      )}
    </div>
  );
};

export default JourneyMapDisplay;
```

## components/SourceManagerModal.tsx

```
/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
*/
import React, { useState, useEffect, useRef } from 'react';
import type { Source } from '../App';
import * as pdfjsLib from 'pdfjs-dist';

// Set the workerSrc to a CDN location. This is required by pdf.js.
// Using a template literal to construct the URL ensures we use the correct version.
pdfjsLib.GlobalWorkerOptions.workerSrc = `https://cdnjs.cloudflare.com/ajax/libs/pdf.js/${pdfjsLib.version}/pdf.worker.mjs`;


interface SourceManagerModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSave: (sources: Source[]) => void;
  initialSources: Source[];
}

const SourceManagerModal: React.FC<SourceManagerModalProps> = ({ isOpen, onClose, onSave, initialSources }) => {
  const [sources, setSources] = useState<Source[]>(initialSources);
  const [newSourceText, setNewSourceText] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const fileInputRef = useRef<HTMLInputElement>(null);

  // Reset internal state when initialSources change (e.g., cleared from outside)
  useEffect(() => {
    setSources(initialSources);
  }, [initialSources]);

  if (!isOpen) {
    return null;
  }

  const handleFileChange = async (event: React.ChangeEvent<HTMLInputElement>) => {
    const files = event.target.files;
    if (!files || files.length === 0) return;

    setIsProcessing(true);

    const newSources: Source[] = [];
    for (const file of Array.from(files)) {
      try {
        let content = '';
        if (file.type === 'text/plain') {
          content = await file.text();
        } else if (file.type === 'application/pdf') {
          const arrayBuffer = await file.arrayBuffer();
          const pdf = await pdfjsLib.getDocument({ data: arrayBuffer }).promise;
          let fullText = '';
          for (let i = 1; i <= pdf.numPages; i++) {
            const page = await pdf.getPage(i);
            const textContent = await page.getTextContent();
            // The item.str is what we need.
            const pageText = textContent.items.map(item => ('str' in item ? item.str : '')).join(' ');
            fullText += pageText + '\n\n'; // Add space between pages
          }
          content = fullText;
        }

        if (content) {
          newSources.push({
            id: Date.now() + Math.random(), // Add random number for better key uniqueness
            type: 'file',
            name: file.name,
            content: content.trim(),
          });
        }
      } catch (error) {
        console.error(`Failed to process file ${file.name}:`, error);
        alert(`Failed to process file: ${file.name}. It might be corrupted or in an unsupported format.`);
      }
    }
    
    setSources(prev => [...prev, ...newSources]);
    setIsProcessing(false);

    // Clear the file input value to allow re-uploading the same file
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  const handleUploadClick = () => {
    fileInputRef.current?.click();
  };

  const handleAddSource = () => {
    if (newSourceText.trim()) {
      const pastedSourceCount = sources.filter(s => s.type === 'pasted').length;
      const newPastedSource: Source = {
        id: Date.now(),
        type: 'pasted',
        name: `Pasted Source ${pastedSourceCount + 1}`,
        content: newSourceText.trim(),
      };
      setSources(prev => [...prev, newPastedSource]);
      setNewSourceText('');
    }
  };

  const handleRemoveSource = (idToRemove: number) => {
    setSources(prev => prev.filter(source => source.id !== idToRemove));
  };

  const handleSave = () => {
    onSave(sources);
    onClose();
  };
  
  const handleClearAndClose = () => {
    onSave([]); // Save an empty array to switch back to infinite mode
    onClose();
  }

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <h2>Manage Sources</h2>
        <p>Limit the wiki's knowledge to your documents. Paste text, or upload .txt and .pdf files.</p>
        
        <div className="source-upload-area">
          <button onClick={handleUploadClick} className="upload-btn" disabled={isProcessing}>
            {isProcessing ? 'Processing...' : 'Select Files to Upload'}
          </button>
          <input
            type="file"
            ref={fileInputRef}
            onChange={handleFileChange}
            multiple
            accept=".txt,.pdf,text/plain,application/pdf"
            style={{ display: 'none' }}
            aria-hidden="true"
          />
        </div>

        <div className="source-input-area">
          <textarea
            value={newSourceText}
            onChange={(e) => setNewSourceText(e.target.value)}
            placeholder="Or paste source text here..."
            rows={6}
            disabled={isProcessing}
          />
          <button onClick={handleAddSource} disabled={!newSourceText.trim() || isProcessing}>Add Pasted Text</button>
        </div>

        <div className="source-list">
          {sources.length === 0 ? (
            <p className="no-sources-text">No sources added. The wiki will use its general knowledge.</p>
          ) : (
            sources.map((source) => (
              <div key={source.id} className="source-item">
                <span className="source-text-preview">
                  {source.type === 'file' ? '📄' : '📋'} {source.name}
                </span>
                <button onClick={() => handleRemoveSource(source.id)} className="remove-source-btn" aria-label={`Remove source ${source.name}`}>&times;</button>
              </div>
            ))
          )}
        </div>
        
        <div className="modal-actions">
          <button onClick={handleClearAndClose} className="clear-sources-btn">Use Infinite Wiki</button>
          <button onClick={handleSave} className="save-sources-btn">Save and Use Sources</button>
        </div>
      </div>
    </div>
  );
};

export default SourceManagerModal;
```

## components/SourceAnalysisView.tsx

```
/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
*/
import React from 'react';

type SourceAnalysisState = 'analyzing' | 'displaying' | 'error';

interface SourceAnalysisViewProps {
  analysisState: SourceAnalysisState;
  disclaimer: string | null;
  onAccept: () => void;
}

const SourceAnalysisView: React.FC<SourceAnalysisViewProps> = ({ analysisState, disclaimer, onAccept }) => {
  return (
    <div className="source-analysis-overlay">
      <div className="source-analysis-container">
        {analysisState === 'analyzing' && (
          <div>
            <h2>Analyzing Sources...</h2>
            <p>Please wait while your documents are cross-referenced with public information.</p>
          </div>
        )}

        {analysisState === 'displaying' && (
          <div>
            <h2>Source Analysis Complete</h2>
            <p>Please review the following AI-generated summary before you proceed.</p>
            <div className="analysis-disclaimer">
              {disclaimer || 'No specific issues were flagged, but always verify critical information independently.'}
            </div>
            <button onClick={onAccept} className="analysis-acknowledge-btn">
              I Understand and Acknowledge
            </button>
          </div>
        )}

        {analysisState === 'error' && (
           <div>
             <h2>Analysis Error</h2>
             <p>An error occurred while analyzing your sources. You can still proceed, but be aware that the content has not been cross-referenced.</p>
             <div className="analysis-disclaimer analysis-disclaimer-error">
               <strong>Error:</strong> {disclaimer || 'An unknown error occurred.'}
             </div>
             <button onClick={onAccept} className="analysis-acknowledge-btn">
               Proceed Anyway
             </button>
           </div>
        )}
      </div>
    </div>
  );
};

export default SourceAnalysisView;
```

## README.md

```
# Infinite Wiki

Welcome to the Infinite Wiki, a dynamic and intelligent application for boundless exploration of ideas. Powered by the Google Gemini API, this tool transforms any word or concept into a gateway for deeper learning and discovery.

## Description

The Infinite Wiki is not just a static encyclopedia; it's a real-time, generative knowledge engine. Every significant word in a generated article is a clickable link, allowing you to seamlessly navigate from one topic to the next in an endless chain of discovery. The application is designed for curious minds, researchers, and anyone who loves to learn.

## Core Features

*   **Real-time Content Generation**: Get concise, encyclopedia-style definitions for any topic you search for, streamed directly from the Gemini 2.5 Flash model.
*   **Interactive Exploration**: Every word is a hyperlink. Click on any concept, noun, verb, or adjective to instantly generate its definition and continue your journey.
*   **Journey Map & Analysis**: As you navigate, the application builds a "Journey Map" of your path, rendered in a retro-terminal style. It provides real-time academic analysis, including an **Emergent Theme**, and scores for **Coherence** and **Divergence**.
*   **Sourced Mode**: Limit the AI's knowledge to your own documents. Upload text sources (like research papers, articles, or notes) and use the Infinite Wiki as a powerful tool to explore and analyze your own material.
*   **Source Validation**: Before you dive into your own sources, the AI performs a critical analysis, cross-referencing your documents with its general knowledge to provide a helpful disclaimer about potential biases, inaccuracies, or sensitive topics.
*   **Semantic Color-Coding**: To enhance readability and understanding, significant words are color-coded by their grammatical category: **nouns**, **verbs**, **adjectives**, and abstract **concepts**. A legend is always visible in the footer.
*   **Dark Mode**: Switch between a light and dark theme for a comfortable reading experience in any environment. Your preference is saved automatically.

## How to Use

1.  **Start Exploring**: Use the search bar to look up a topic or click the "Random" button for a surprise.
2.  **Navigate**: Click on any colored word within the generated text to dive deeper into that topic.
3.  **Analyze Your Journey**: Watch the Journey Map evolve at the top of the page and check the theme, coherence, and divergence scores.
4.  **Use Your Own Data**: Click the "Sources" button to open the source manager. Paste your own text documents to enter "Sourced Mode" and explore your private knowledge base.

## Credits

*   Initial Concept & Development by [Dev Valladares](https://x.com/dev_valladares).
*   Version Customization & Feature Direction by [YOLO SNIPES](https://x.com/YOLO_SNIPES).
*   Powered by the [Google Gemini API](https://ai.google.dev/).

## Technical Stack

*   **Frontend**: React (with Hooks)
*   **Language**: TypeScript
*   **AI Model**: Google Gemini 2.5 Flash
*   **Styling**: Plain CSS with dynamic theming
```

## CHANGELOG.md

```
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.6.1] - 2024-08-01
### Changed
- The Journey Map is now rendered within a styled, retro-terminal container for a more purposeful design.
- Improved mobile responsiveness, fixing alignment issues on smaller screens.

## [1.6.0] - 2024-08-01
### Added
- `README.md` to provide a comprehensive overview of the project, its features, and credits.
- `CHANGELOG.md` to document the version history and notable changes.

## [1.5.0] - 2024-08-01
### Added
- **Dark Mode**: Implemented a full dark theme for the entire application.
- Theme toggle button in the footer to switch between light and dark modes.
- User's theme preference is now saved to `localStorage` and persists across sessions.

### Changed
- Refactored some inline styles to CSS classes for better theme management.

## [1.4.1] - 2024-08-01
### Changed
- Updated the footer credit for the version customizer to "YOLO SNIPES" and linked it to the user's X account.

## [1.4.0] - 2024-08-01
### Added
- **Source Validation**: A new pre-analysis step when entering Sourced Mode.
- The AI now generates a critical disclaimer about the user's sources, fact-checking them against its general knowledge.
- A full-screen "Source Analysis" view to display the disclaimer and require user acknowledgment before proceeding.

### Changed
- The application flow for Sourced Mode now includes the analysis and acknowledgment steps.

## [1.3.0] - 2024-08-01
### Added
- **Sourced Mode**: Users can now provide their own text documents as a knowledge base.
- "Manage Sources" modal to add, view, and remove sources.
- AI prompts are now dynamically adjusted to strictly use the provided sources when Sourced Mode is active.
- "Sourced Mode Active" indicator in the UI.

### Changed
- The "Random" button is now disabled in Sourced Mode.

## [1.2.0] - 2024-08-01
### Added
- **Journey Map & Analysis**: Replaced the static ASCII art with a dynamic Journey Map that visualizes the user's navigation path.
- Real-time journey analysis providing an "Emergent Theme", "Coherence Score", and "Divergence Score".

### Removed
- Removed the `AsciiArtDisplay` component.

## [1.1.0] - 2024-08-01
### Added
- **Semantic Color-Coding**: Significant words in the content are now color-coded based on their category (Noun, Verb, Adjective, Concept).
- An AI-powered post-processing step (`analyzeAndColorize`) was added to categorize words.
- Interactive tooltips on colored words to show their category.
- A `ColorKey` legend in the footer to explain the color meanings.

## [1.0.0] - 2024-08-01
### Added
- Initial release of the Infinite Wiki.
- Real-time, streaming content generation for any topic.
- Every word is a clickable link to navigate to a new topic.
- Search bar and "Random" button for topic discovery.
```

## components/ThemeToggle.tsx

```
/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
*/
import React from 'react';

type Theme = 'light' | 'dark';

interface ThemeToggleProps {
  theme: Theme;
  onToggle: () => void;
}

const ThemeToggle: React.FC<ThemeToggleProps> = ({ theme, onToggle }) => {
  const isDark = theme === 'dark';
  
  return (
    <div className="theme-toggle">
      <span>☀️</span>
      <button 
        className="theme-toggle-btn"
        onClick={onToggle}
        role="switch"
        aria-checked={isDark}
        aria-label={`Switch to ${isDark ? 'light' : 'dark'} mode`}
        title={`Switch to ${isDark ? 'light' : 'dark'} mode`}
      >
        <div className="theme-toggle-knob"></div>
      </button>
      <span>🌙</span>
    </div>
  );
};

export default ThemeToggle;

```
