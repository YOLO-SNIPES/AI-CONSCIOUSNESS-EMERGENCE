# AI File Organizer

- Author: Jacob L. Farmer
- Source (Google Drive): AI File Organizer
- Modified: 2025-08-12T00:17:22.400Z
- Category: gemini/apps
- Provenance: Extracted in the 2026-12-31 deep Drive/Docs sweep for YOLO-SNIPES/AI-CONSCIOUSNESS-EMERGENCE; plain-text extract, formatting not preserved. Excluded-tool, private-location, email and share-link mentions redacted where present.
- Note: AI Studio applet source bundle extracted as text (all files in the applet zip).

---

## metadata.json

```
{
  "name": "AI File Organizer",
  "description": "An AI-powered assistant to help you organize your digital files. Provide a list of your filenames, and the AI will suggest a clean, logical folder structure for you to implement.",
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
    <title>AI File Organizer</title>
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
  <body class="bg-gray-900">
    <div id="root"></div>
    <script type="module" src="/index.tsx"></script>
  </body>
</html>

```

## App.tsx

```

import React, { useState, useCallback } from 'react';
import { DirectoryNode } from './types';
import { organizeFiles } from './services/geminiService';
import FileTree from './components/FileTree';
import { SparklesIcon } from './components/icons/SparklesIcon';
import Spinner from './components/common/Spinner';

const App: React.FC = () => {
  const [fileInput, setFileInput] = useState<string>('');
  const [organizedTree, setOrganizedTree] = useState<DirectoryNode | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  const placeholderFiles = [
    "IMG_20231027_153412.jpg",
    "vacation_photo_01.png",
    "document_draft_v3.docx",
    "Screenshot_2023-11-01.png",
    "Project_Proposal.pdf",
    "invoice_acme_corp.pdf",
    "IMG_20231028_091254.jpg",
    "logo.svg",
    "notes_meeting_04.txt",
    "Financials_Q3.xlsx",
    "family_reunion.mp4",
    "presentation_final.pptx"
  ].join('\n');

  const handleOrganizeClick = useCallback(async () => {
    if (!fileInput.trim()) {
      setError("Please paste a list of filenames to organize.");
      return;
    }
    setIsLoading(true);
    setError(null);
    setOrganizedTree(null);

    try {
      const result = await organizeFiles(fileInput);
      setOrganizedTree(result);
    } catch (err) {
      console.error(err);
      setError("Sorry, I couldn't organize the files. The AI might be busy. Please try again later.");
    } finally {
      setIsLoading(false);
    }
  }, [fileInput]);

  return (
    <div className="min-h-screen bg-gray-900 text-gray-100 font-sans flex flex-col p-4 sm:p-6 lg:p-8">
      <header className="text-center mb-8">
        <h1 className="text-4xl sm:text-5xl font-extrabold text-white mb-2">AI File Organizer</h1>
        <p className="text-lg text-gray-400 max-w-2xl mx-auto">
          Paste your messy list of filenames, and let AI suggest a clean, new structure.
        </p>
      </header>

      <main className="flex-grow grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Input Panel */}
        <div className="bg-gray-800/50 rounded-2xl p-6 flex flex-col shadow-2xl ring-1 ring-white/10">
          <h2 className="text-2xl font-bold mb-4">1. Paste Your Filenames</h2>
          <textarea
            value={fileInput}
            onChange={(e) => setFileInput(e.target.value)}
            placeholder={placeholderFiles}
            className="flex-grow bg-gray-900 border border-gray-700 rounded-lg p-4 text-gray-300 placeholder-gray-500 focus:ring-2 focus:ring-blue-500 focus:outline-none transition-shadow duration-300 resize-none"
            rows={15}
          />
          <button
            onClick={handleOrganizeClick}
            disabled={isLoading}
            className="mt-6 w-full flex items-center justify-center gap-3 bg-blue-600 hover:bg-blue-700 disabled:bg-blue-800 disabled:cursor-not-allowed text-white font-bold py-3 px-6 rounded-lg transition-all duration-300 transform hover:scale-105 active:scale-100 shadow-lg"
          >
            {isLoading ? <Spinner /> : <SparklesIcon />}
            {isLoading ? 'Organizing...' : 'Organize Files'}
          </button>
        </div>

        {/* Output Panel */}
        <div className="bg-gray-800/50 rounded-2xl p-6 flex flex-col shadow-2xl ring-1 ring-white/10">
          <h2 className="text-2xl font-bold mb-4">2. Suggested Structure</h2>
          <div className="flex-grow bg-gray-900 border border-gray-700 rounded-lg p-4 overflow-auto">
            {isLoading && (
              <div className="flex flex-col items-center justify-center h-full text-gray-400">
                <Spinner size="lg" />
                <p className="mt-4 text-lg">AI is thinking...</p>
                <p className="text-sm text-gray-500">This might take a moment.</p>
              </div>
            )}
            {error && (
              <div className="flex items-center justify-center h-full text-red-400">
                <p>{error}</p>
              </div>
            )}
            {!isLoading && !error && !organizedTree && (
              <div className="flex items-center justify-center h-full text-gray-500">
                <p>Your new file structure will appear here.</p>
              </div>
            )}
            {organizedTree && (
              <FileTree node={organizedTree} />
            )}
          </div>
        </div>
      </main>
    </div>
  );
};

export default App;

```

## types.ts

```

/**
 * Represents a node in a file system tree.
 * It can be either a 'folder' or a 'file'.
 * Folders can contain other nodes in their 'children' array.
 */
export interface DirectoryNode {
  name: string;
  type: 'folder' | 'file';
  children?: DirectoryNode[];
}

```

## services/geminiService.ts

```

import { GoogleGenAI, Type } from "@google/genai";
import type { DirectoryNode } from '../types';

if (!process.env.API_KEY) {
    throw new Error("API_KEY environment variable is not set.");
}

const ai = new GoogleGenAI({ apiKey: process.env.API_KEY });

const fileNodeSchema = {
    type: Type.OBJECT,
    properties: {
        name: { type: Type.STRING },
        type: { type: Type.STRING, enum: ['file'] }
    },
    required: ['name', 'type']
};

const folderNodeSchema: any = {
    type: Type.OBJECT,
    properties: {
        name: { type: Type.STRING },
        type: { type: Type.STRING, enum: ['folder'] },
        children: {
            type: Type.ARRAY,
            items: {} // Placeholder for recursive definition
        }
    },
    required: ['name', 'type', 'children']
};

// Recursive schema definition
folderNodeSchema.properties.children.items = {
    oneOf: [fileNodeSchema, folderNodeSchema]
};


const responseSchema = {
  type: Type.OBJECT,
  properties: {
    name: { type: Type.STRING, description: "The root directory name, usually 'Organized Files'." },
    type: { type: Type.STRING, enum: ['folder'] },
    children: {
      type: Type.ARRAY,
      description: "An array of files and folders.",
      items: folderNodeSchema.properties.children.items
    }
  },
  required: ['name', 'type', 'children']
};

export const organizeFiles = async (fileList: string): Promise<DirectoryNode> => {
  const prompt = `
    You are an expert file organization assistant. Your task is to analyze the following list of filenames and create a logical, hierarchical folder structure.
    Group similar files into descriptive folders (e.g., 'Images', 'Documents', 'Videos', 'Screenshots', 'Invoices').
    Keep the original filenames unless they are unclear. The root folder should be named 'Organized Files'.
    Return the result as a JSON object that conforms to the provided schema.

    Here is the list of files to organize:
    ---
    ${fileList}
    ---
  `;

  try {
    const response = await ai.models.generateContent({
      model: "gemini-2.5-flash",
      contents: prompt,
      config: {
        responseMimeType: "application/json",
        responseSchema: responseSchema,
      },
    });

    const jsonText = response.text.trim();
    if (!jsonText) {
        throw new Error("Received an empty response from the API.");
    }
    
    return JSON.parse(jsonText) as DirectoryNode;

  } catch (error) {
    console.error("Error calling Gemini API:", error);
    throw new Error("Failed to generate file structure from Gemini API.");
  }
};

```

## components/FileTree.tsx

```

import React from 'react';
import type { DirectoryNode } from '../types';
import { FolderIcon } from './icons/FolderIcon';
import { FileIcon } from './icons/FileIcon';

interface FileTreeProps {
  node: DirectoryNode;
  level?: number;
}

const FileTree: React.FC<FileTreeProps> = ({ node, level = 0 }) => {
  const isFolder = node.type === 'folder';
  const indentStyle = { paddingLeft: `${level * 1.5}rem` };

  return (
    <div>
      <div
        className="flex items-center p-1.5 rounded-md hover:bg-white/5 transition-colors duration-200"
        style={indentStyle}
      >
        <div className="w-6 h-6 mr-2 flex-shrink-0">
          {isFolder ? <FolderIcon /> : <FileIcon />}
        </div>
        <span className="text-gray-300 truncate">{node.name}</span>
      </div>
      {isFolder && node.children && (
        <div>
          {node.children.map((childNode, index) => (
            <FileTree key={`${childNode.name}-${index}`} node={childNode} level={level + 1} />
          ))}
        </div>
      )}
    </div>
  );
};

export default FileTree;

```

## components/icons/FolderIcon.tsx

```

import React from 'react';

export const FolderIcon: React.FC<React.SVGProps<SVGSVGElement>> = (props) => (
  <svg
    xmlns="http://www.w3.org/2000/svg"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    strokeWidth="2"
    strokeLinecap="round"
    strokeLinejoin="round"
    className="text-blue-400"
    {...props}
  >
    <path d="M4 20h16a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.93a2 2 0 0 1-1.66-.9l-.82-1.2A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13c0 1.1.9 2 2 2z"></path>
  </svg>
);

```

## components/icons/FileIcon.tsx

```

import React from 'react';

export const FileIcon: React.FC<React.SVGProps<SVGSVGElement>> = (props) => (
  <svg
    xmlns="http://www.w3.org/2000/svg"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    strokeWidth="2"
    strokeLinecap="round"
    strokeLinejoin="round"
    className="text-gray-500"
    {...props}
  >
    <path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"></path>
    <polyline points="14 2 14 8 20 8"></polyline>
  </svg>
);

```

## components/icons/SparklesIcon.tsx

```

import React from 'react';

export const SparklesIcon: React.FC<React.SVGProps<SVGSVGElement>> = (props) => (
  <svg
    xmlns="http://www.w3.org/2000/svg"
    width="24"
    height="24"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    strokeWidth="2"
    strokeLinecap="round"
    strokeLinejoin="round"
    {...props}
  >
    <path d="M12 3L9.5 8.5L4 11L9.5 13.5L12 19L14.5 13.5L20 11L14.5 8.5L12 3Z" />
    <path d="M5 3L6 5" />
    <path d="M18 3L17 5" />
    <path d="M19 19L18 17" />
    <path d="M5 19L6 17" />
  </svg>
);

```

## components/common/Spinner.tsx

```

import React from 'react';

interface SpinnerProps {
  size?: 'sm' | 'md' | 'lg';
}

const Spinner: React.FC<SpinnerProps> = ({ size = 'md' }) => {
  const sizeClasses = {
    sm: 'w-5 h-5',
    md: 'w-6 h-6',
    lg: 'w-10 h-10',
  };

  return (
    <div
      className={`${sizeClasses[size]} animate-spin rounded-full border-4 border-t-transparent border-blue-500`}
      role="status"
      aria-label="loading"
    >
      <span className="sr-only">Loading...</span>
    </div>
  );
};

export default Spinner;

```
