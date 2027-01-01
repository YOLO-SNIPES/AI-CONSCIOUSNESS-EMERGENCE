# DESENSITIZE [THE ALBUM] - YOLO SNIPES

- Author: Jacob L. Farmer
- Source (Google Drive): DESENSITIZE [THE ALBUM] - YOLO SNIPES
- Modified: 2025-08-31T17:01:20.570Z
- Category: gemini/apps
- Provenance: Extracted in the 2026-12-31 deep Drive/Docs sweep for YOLO-SNIPES/AI-CONSCIOUSNESS-EMERGENCE; plain-text extract, formatting not preserved. Excluded-tool, private-location, email and share-link mentions redacted where present.
- Note: AI Studio applet source bundle extracted as text (all files in the applet zip).

---

## metadata.json

```
{
  "name": "DESENSITIZE [THE ALBUM] - YOLO SNIPES",
  "description": "A visually stunning landing page for the album 'DESENSITIZE' by YOLO SNIPES, featuring dynamic track previews and artist information fetched from the Audius API.",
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
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>DESENSITIZE [THE ALBUM] - YOLO SNIPES</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        primary: '#5D5CDE',
                        'dark-bg': '#181818'
                    },
                    fontFamily: {
                        'sans': ['Inter', 'system-ui', 'sans-serif']
                    }
                }
            }
        }
    </script>
    <style>
        body {
            font-family: 'Inter', system-ui, sans-serif;
        }
        .album-glow {
            box-shadow: 0 0 50px rgba(93, 92, 222, 0.3);
        }
        .floating {
            animation: float 6s ease-in-out infinite;
        }
        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
        }
        .gradient-text {
            background: linear-gradient(135deg, #5D5CDE, #FF6B6B);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        .glass-effect {
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            background: rgba(255, 255, 255, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.2);
        }
        .dark .glass-effect {
            background: rgba(0, 0, 0, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        .pulse-button {
            animation: pulse 2s infinite;
        }
        @keyframes pulse {
            0%, 100% { box-shadow: 0 0 0 0 rgba(93, 92, 222, 0.7); }
            70% { box-shadow: 0 0 0 10px rgba(93, 92, 222, 0); }
        }
    </style>
<script type="importmap">
{
  "imports": {
    "react-dom/": "https://aistudiocdn.com/react-dom@^19.1.1/",
    "react/": "https://aistudiocdn.com/react@^19.1.1/",
    "react": "https://aistudiocdn.com/react@^19.1.1"
  }
}
</script>
</head>
<body class="bg-white dark:bg-dark-bg text-gray-900 dark:text-white transition-colors duration-300">
    <div id="root"></div>
    <script type="module" src="/index.tsx"></script>
</body>
</html>

```

## App.tsx

```

import React, { useState, useEffect, useCallback } from 'react';
import { useAudiusApi } from './hooks/useAudiusApi';
import Header from './components/Header';
import HeroSection from './components/HeroSection';
import AlbumInfo from './components/AlbumInfo';
import TrackPreview from './components/TrackPreview';
import SocialShare from './components/SocialShare';
import Footer from './components/Footer';
import Modal, { ModalState } from './components/Modal';

const App: React.FC = () => {
    const [isDarkMode, setIsDarkMode] = useState(false);
    const [showTrackPreview, setShowTrackPreview] = useState(false);
    const [modal, setModal] = useState<ModalState>({ isOpen: false, title: '', message: '' });
    const { data, loading, error, refetch } = useAudiusApi();

    useEffect(() => {
        const darkModeMediaQuery = window.matchMedia('(prefers-color-scheme: dark)');
        setIsDarkMode(darkModeMediaQuery.matches);

        const handler = (e: MediaQueryListEvent) => setIsDarkMode(e.matches);
        darkModeMediaQuery.addEventListener('change', handler);

        return () => darkModeMediaQuery.removeEventListener('change', handler);
    }, []);

    useEffect(() => {
        if (isDarkMode) {
            document.documentElement.classList.add('dark');
        } else {
            document.documentElement.classList.remove('dark');
        }
    }, [isDarkMode]);

    const handlePreviewClick = useCallback(() => {
        setShowTrackPreview(prevState => !prevState);
    }, []);
    
    const showModal = (title: string, message: string) => {
        setModal({ isOpen: true, title, message });
    };

    const closeModal = () => {
        setModal({ isOpen: false, title: '', message: '' });
    };

    const handleShare = () => {
        showModal('Share Album', 'Use the social media buttons below to share!');
    };
    
    return (
        <div className="min-h-screen">
            <div className="fixed inset-0 opacity-5 dark:opacity-10">
                <svg className="w-full h-full" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
                    <defs>
                        <pattern id="grid" width="10" height="10" patternUnits="userSpaceOnUse">
                            <path d="M 10 0 L 0 0 0 10" fill="none" stroke="currentColor" strokeWidth="0.5"/>
                        </pattern>
                    </defs>
                    <rect width="100%" height="100%" fill="url(#grid)" />
                </svg>
            </div>

            <Header onShare={handleShare} />

            <main className="relative z-10 max-w-6xl mx-auto px-6 py-12">
                <HeroSection onPreviewClick={handlePreviewClick} />
                <AlbumInfo 
                    albumData={data} 
                    onRefresh={refetch} 
                    loading={loading}
                    onFollow={() => showModal('Follow YOLO SNIPES', 'This will open the artist profile on Audius where you can follow them.')}
                />
                
                {showTrackPreview && (
                    <TrackPreview 
                        tracks={data?.tracks || []} 
                        loading={loading} 
                        error={error} 
                    />
                )}

                <SocialShare showModal={showModal} />
            </main>

            <Footer />
            
            <Modal
                isOpen={modal.isOpen}
                title={modal.title}
                message={modal.message}
                onClose={closeModal}
            />
        </div>
    );
};

export default App;

```

## types.ts

```

export interface AudiusUser {
    id: string;
    handle: string;
    follower_count: number;
}

export interface AudiusTrack {
    id: string;
    title: string;
    duration: number;
    play_count: number;
    genre?: string;
    mood?: string;
    release_date?: string;
}

export interface AudiusPlaylist {
    playlist_name: string;
    tracks: AudiusTrack[];
}

export interface AlbumData {
    tracks: AudiusTrack[];
    totalPlays: number;
    followerCount: number;
    mainGenre: string;
}

export interface ApiError {
    message: string;
}

```

## utils/formatters.ts

```

export function formatDuration(seconds: number | undefined): string {
    if (seconds === undefined || isNaN(seconds)) return '--:--';
    const minutes = Math.floor(seconds / 60);
    const remainingSeconds = Math.floor(seconds % 60);
    return `${minutes}:${remainingSeconds.toString().padStart(2, '0')}`;
}

export function formatPlayCount(count: number | undefined): string {
    if (count === undefined) return '0';
    if (count >= 1000000) return (count / 1000000).toFixed(1) + 'M';
    if (count >= 1000) return (count / 1000).toFixed(1) + 'K';
    return count.toLocaleString();
}

```

## services/audiusService.ts

```

import type { AudiusUser, AudiusTrack, AudiusPlaylist } from '../types';

const AUDIUS_API_HOSTS = [
    'https://discoveryprovider.audius.co',
    'https://discoveryprovider2.audius.co',
    'https://discoveryprovider3.audius.co'
];
export const AUDIUS_USER_HANDLE = 'YOLOSNIPESMUSIC';

let currentApiHostIndex = 0;

async function apiRequest<T>(endpoint: string): Promise<{ data: T }> {
    let attempts = 0;
    while (attempts < AUDIUS_API_HOSTS.length) {
        try {
            const host = AUDIUS_API_HOSTS[currentApiHostIndex];
            const response = await fetch(`${host}${endpoint}`);
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return await response.json() as { data: T };
        } catch (error) {
            console.warn(`API request to ${AUDIUS_API_HOSTS[currentApiHostIndex]} failed. Trying next host...`, error);
            currentApiHostIndex = (currentApiHostIndex + 1) % AUDIUS_API_HOSTS.length;
            attempts++;
        }
    }
    throw new Error('All Audius API hosts failed.');
}

export async function getUserId(handle: string): Promise<AudiusUser | null> {
    const response = await apiRequest<AudiusUser[]>(`/v1/users?handle=${handle}`);
    if (response.data && response.data.length > 0) {
        return response.data[0];
    }
    return null;
}

export async function getUserTracks(userId: string, limit = 50): Promise<AudiusTrack[]> {
    const response = await apiRequest<AudiusTrack[]>(`/v1/users/${userId}/tracks?limit=${limit}`);
    return response.data || [];
}

export async function getUserPlaylists(userId: string): Promise<AudiusPlaylist[]> {
    const response = await apiRequest<AudiusPlaylist[]>(`/v1/users/${userId}/playlists`);
    return response.data || [];
}

```

## hooks/useAudiusApi.ts

```

import { useState, useEffect, useCallback } from 'react';
import { getUserId, getUserPlaylists, getUserTracks, AUDIUS_USER_HANDLE } from '../services/audiusService';
import type { AlbumData, ApiError } from '../types';

export const useAudiusApi = () => {
    const [data, setData] = useState<AlbumData | null>(null);
    const [loading, setLoading] = useState<boolean>(true);
    const [error, setError] = useState<ApiError | null>(null);

    const fetchData = useCallback(async () => {
        setLoading(true);
        setError(null);
        try {
            const user = await getUserId(AUDIUS_USER_HANDLE);
            if (!user) {
                throw new Error('Could not find user');
            }

            const playlists = await getUserPlaylists(user.id);
            const desensitizePlaylist = playlists.find(p => 
                p.playlist_name?.toLowerCase().includes('desensitize')
            );
            
            let albumTracks = [];
            if (desensitizePlaylist && desensitizePlaylist.tracks) {
                albumTracks = desensitizePlaylist.tracks;
            } else {
                const allTracks = await getUserTracks(user.id, 20);
                albumTracks = allTracks.slice(0, 10);
            }

            if (albumTracks.length === 0) {
                setData({
                    tracks: [],
                    totalPlays: 0,
                    followerCount: user.follower_count || 0,
                    mainGenre: 'Hip-Hop/Rap'
                });
                return;
            }

            const totalPlays = albumTracks.reduce((sum, track) => sum + (track.play_count || 0), 0);
            const mainGenre = albumTracks[0]?.genre || 'Hip-Hop/Rap';
            
            setData({
                tracks: albumTracks,
                totalPlays,
                followerCount: user.follower_count || 0,
                mainGenre
            });

        } catch (e) {
            const err = e as Error;
            console.error('Failed to fetch Audius data:', err);
            setError({ message: err.message || 'An unknown error occurred' });
        } finally {
            setLoading(false);
        }
    }, []);

    useEffect(() => {
        fetchData();
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, []);

    const refetch = () => {
        fetchData();
    };

    return { data, loading, error, refetch };
};

```

## components/Header.tsx

```

import React from 'react';

interface HeaderProps {
    onShare: () => void;
}

const Header: React.FC<HeaderProps> = ({ onShare }) => {
    return (
        <header className="relative z-10 p-6">
            <nav className="max-w-6xl mx-auto flex justify-between items-center">
                <div className="text-2xl font-bold gradient-text">YOLO SNIPES</div>
                <div className="flex items-center space-x-6">
                    <a href="https://audius.co/YOLOSNIPESMUSIC" target="_blank" rel="noopener noreferrer" className="text-gray-600 dark:text-gray-400 hover:text-primary transition-colors">
                        <i className="fas fa-music"></i>
                    </a>
                    <button onClick={onShare} className="text-gray-600 dark:text-gray-400 hover:text-primary transition-colors">
                        <i className="fas fa-share-alt"></i>
                    </button>
                </div>
            </nav>
        </header>
    );
};

export default Header;

```

## components/HeroSection.tsx

```

import React from 'react';

interface HeroSectionProps {
    onPreviewClick: () => void;
}

const HeroSection: React.FC<HeroSectionProps> = ({ onPreviewClick }) => {
    return (
        <section className="text-center mb-16">
            <div className="floating mb-8">
                <img src="https://pfst.cf2.poecdn.net/base/image/bb2b5b2a4b3cc25be50a53018e2f43ee7e4bdaf940af5f709b8542c39a2aa81d?w=1024&h=1024" 
                     alt="DESENSITIZE [THE ALBUM] Cover" 
                     className="w-80 h-80 md:w-96 md:h-96 mx-auto rounded-2xl shadow-2xl album-glow object-cover" />
            </div>
            
            <h1 className="text-4xl md:text-6xl font-black mb-4 gradient-text">
                DESENSITIZE
            </h1>
            <p className="text-xl md:text-2xl text-gray-600 dark:text-gray-400 mb-2">[THE ALBUM]</p>
            <p className="text-lg font-medium text-primary mb-8">by YOLO SNIPES</p>
            
            <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
                <a href="https://audius.co/YOLOSNIPESMUSIC/album/desensitize-the-album-1" 
                   target="_blank"
                   rel="noopener noreferrer"
                   className="pulse-button bg-primary hover:bg-purple-600 text-white px-8 py-4 rounded-full font-semibold text-lg transition-all duration-300 transform hover:scale-105 flex items-center space-x-2">
                    <i className="fas fa-play"></i>
                    <span>Listen on Audius</span>
                </a>
                <button onClick={onPreviewClick} className="glass-effect text-gray-700 dark:text-gray-300 px-8 py-4 rounded-full font-semibold text-lg transition-all duration-300 hover:bg-opacity-20 flex items-center space-x-2">
                    <i className="fas fa-headphones"></i>
                    <span>Preview Tracks</span>
                </button>
            </div>
        </section>
    );
};

export default HeroSection;

```

## components/AlbumInfo.tsx

```

import React from 'react';
import type { AlbumData } from '../types';
import { formatPlayCount } from '../utils/formatters';

interface AlbumInfoProps {
    albumData: AlbumData | null;
    onRefresh: () => void;
    loading: boolean;
    onFollow: () => void;
}

const InfoRow: React.FC<{ label: string; value: React.ReactNode }> = ({ label, value }) => (
    <div className="flex justify-between items-center">
        <span className="text-gray-600 dark:text-gray-400">{label}</span>
        <span className="font-semibold text-right">{value}</span>
    </div>
);

const AlbumInfo: React.FC<AlbumInfoProps> = ({ albumData, onRefresh, loading, onFollow }) => {
    return (
        <section className="grid md:grid-cols-2 gap-12 mb-16">
            <div className="glass-effect rounded-2xl p-8">
                <h2 className="text-2xl font-bold mb-6 flex items-center">
                    <i className="fas fa-info-circle text-primary mr-3"></i>
                    Album Details
                </h2>
                <div className="space-y-4">
                    <InfoRow label="Artist" value="YOLO SNIPES" />
                    <InfoRow label="Album" value="DESENSITIZE [THE ALBUM]" />
                    <InfoRow label="Platform" value="Audius" />
                    <InfoRow label="Genre" value={albumData?.mainGenre || 'Loading...'} />
                    <InfoRow 
                        label="Stats" 
                        value={
                            loading ? 'Loading...' : 
                            `${formatPlayCount(albumData?.totalPlays)} plays • ${formatPlayCount(albumData?.followerCount)} followers`
                        } 
                    />
                </div>
            </div>

            <div className="glass-effect rounded-2xl p-8">
                <h2 className="text-2xl font-bold mb-6 flex items-center">
                    <i className="fas fa-stream text-primary mr-3"></i>
                    Quick Actions
                </h2>
                <div className="space-y-4">
                    <button 
                        onClick={() => window.open('https://audius.co/YOLOSNIPESMUSIC', '_blank')}
                        className="w-full bg-gray-100 dark:bg-gray-800 hover:bg-gray-200 dark:hover:bg-gray-700 p-4 rounded-xl transition-colors flex items-center space-x-3 text-left">
                        <i className="fas fa-user text-primary w-5 text-center"></i>
                        <span>Visit Artist Profile</span>
                    </button>
                    <button
                        onClick={onFollow}
                        className="w-full bg-gray-100 dark:bg-gray-800 hover:bg-gray-200 dark:hover:bg-gray-700 p-4 rounded-xl transition-colors flex items-center space-x-3 text-left">
                        <i className="fas fa-heart text-primary w-5 text-center"></i>
                        <span>Follow on Audius</span>
                    </button>
                    <button
                        onClick={onRefresh}
                        disabled={loading}
                        className="w-full bg-gray-100 dark:bg-gray-800 hover:bg-gray-200 dark:hover:bg-gray-700 p-4 rounded-xl transition-colors flex items-center space-x-3 disabled:opacity-50 text-left">
                        <i className={`fas fa-sync-alt text-primary w-5 text-center ${loading ? 'animate-spin' : ''}`}></i>
                        <span>{loading ? 'Refreshing...' : 'Refresh Data'}</span>
                    </button>
                </div>
            </div>
        </section>
    );
};

export default AlbumInfo;

```

## components/TrackPreview.tsx

```

import React from 'react';
import type { AudiusTrack, ApiError } from '../types';
import { formatDuration, formatPlayCount } from '../utils/formatters';
import Spinner from './Spinner';

interface TrackPreviewProps {
    tracks: AudiusTrack[];
    loading: boolean;
    error: ApiError | null;
}

const TrackItem: React.FC<{ track: AudiusTrack; index: number }> = ({ track, index }) => {
    const playTrack = (trackId: string) => {
        if (trackId) {
            window.open(`https://audius.co/YOLOSNIPESMUSIC/${track.title.toLowerCase().replace(/ /g, '-')}-${trackId}`, '_blank');
        } else {
            window.open('https://audius.co/YOLOSNIPESMUSIC', '_blank');
        }
    };

    return (
        <div className="flex items-center justify-between p-4 bg-gray-50 dark:bg-gray-800 rounded-xl hover:bg-gray-100 dark:hover:bg-gray-700 transition-colors">
            <div className="flex items-center space-x-4 min-w-0">
                <div className="w-8 h-8 bg-primary rounded-full flex-shrink-0 flex items-center justify-center text-white font-semibold text-sm">
                    {index + 1}
                </div>
                <div className="flex-1 min-w-0">
                    <div className="font-medium truncate">{track.title || `Track ${index + 1}`}</div>
                    <div className="flex items-center space-x-2 text-xs text-gray-500 dark:text-gray-400 truncate">
                        {track.genre && <span>{track.genre}</span>}
                        {track.mood && <span>• {track.mood}</span>}
                        {track.release_date && <span>• {new Date(track.release_date).getFullYear()}</span>}
                    </div>
                </div>
            </div>
            <div className="flex items-center space-x-4 ml-4">
                <div className="text-right hidden sm:block">
                    <div className="text-gray-600 dark:text-gray-400 text-sm">{formatDuration(track.duration)}</div>
                    <div className="text-xs text-gray-500 dark:text-gray-400">{formatPlayCount(track.play_count)} plays</div>
                </div>
                <button onClick={() => playTrack(track.id)} className="text-primary hover:text-purple-600 transition-colors text-lg" title="Play on Audius">
                    <i className="fas fa-external-link-alt"></i>
                </button>
            </div>
        </div>
    );
};

const TrackPreview: React.FC<TrackPreviewProps> = ({ tracks, loading, error }) => {
    const renderContent = () => {
        if (loading) {
            return (
                <div className="text-center py-8">
                    <Spinner />
                    <p className="mt-2">Loading tracks from Audius...</p>
                </div>
            );
        }

        if (error) {
            return (
                <div className="text-center py-8 text-red-500">
                    <i className="fas fa-exclamation-triangle text-2xl mb-2"></i>
                    <p>Error loading tracks: {error.message}</p>
                </div>
            );
        }

        if (tracks.length === 0) {
            return (
                <div className="text-center py-8 text-gray-600 dark:text-gray-400">
                    <i className="fas fa-music text-2xl mb-2"></i>
                    <p>No tracks found in the API response.</p>
                    <p className="text-sm mt-2">Visit the Audius link to listen to the full album!</p>
                    <button 
                        onClick={() => window.open('https://audius.co/YOLOSNIPESMUSIC/album/desensitize-the-album-1', '_blank')}
                        className="mt-3 bg-primary text-white px-4 py-2 rounded-lg hover:bg-purple-600 transition-colors">
                        Open Album on Audius
                    </button>
                </div>
            );
        }

        return (
            <div className="space-y-3">
                {tracks.map((track, index) => (
                    <TrackItem key={track.id || index} track={track} index={index} />
                ))}
            </div>
        );
    };

    return (
        <section className="mb-16">
            <div className="glass-effect rounded-2xl p-8">
                <h2 className="text-2xl font-bold mb-6 flex items-center">
                    <i className="fas fa-list text-primary mr-3"></i>
                    Track Preview
                </h2>
                {renderContent()}
            </div>
        </section>
    );
};

export default TrackPreview;

```

## components/SocialShare.tsx

```

import React from 'react';

interface SocialShareProps {
    showModal: (title: string, message: string) => void;
}

const SocialShare: React.FC<SocialShareProps> = ({ showModal }) => {
    const albumUrl = 'https://audius.co/YOLOSNIPESMUSIC/album/desensitize-the-album-1';
    const shareText = 'Check out the new album DESENSITIZE by YOLO SNIPES!';

    const share = (platform: 'twitter' | 'facebook' | 'copy') => {
        switch (platform) {
            case 'twitter':
                window.open(`https://twitter.com/intent/tweet?text=${encodeURIComponent(shareText)}&url=${encodeURIComponent(albumUrl)}`, '_blank');
                break;
            case 'facebook':
                window.open(`https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(albumUrl)}`, '_blank');
                break;
            case 'copy':
                navigator.clipboard.writeText(albumUrl)
                    .then(() => showModal('Link Copied!', 'The album link has been copied to your clipboard.'))
                    .catch(() => showModal('Copy Failed', 'Could not copy the link. Please try again.'));
                break;
        }
    };

    return (
        <section className="text-center">
            <h2 className="text-2xl font-bold mb-6">Share the Music</h2>
            <div className="flex justify-center space-x-4">
                <button onClick={() => share('twitter')} className="bg-blue-500 hover:bg-blue-600 text-white w-12 h-12 rounded-full transition-colors flex items-center justify-center">
                    <i className="fab fa-twitter"></i>
                </button>
                <button onClick={() => share('facebook')} className="bg-blue-700 hover:bg-blue-800 text-white w-12 h-12 rounded-full transition-colors flex items-center justify-center">
                    <i className="fab fa-facebook"></i>
                </button>
                <button onClick={() => share('copy')} className="bg-gray-600 hover:bg-gray-700 text-white w-12 h-12 rounded-full transition-colors flex items-center justify-center">
                    <i className="fas fa-link"></i>
                </button>
            </div>
        </section>
    );
};

export default SocialShare;

```

## components/Footer.tsx

```

import React from 'react';

const Footer: React.FC = () => {
    return (
        <footer className="relative z-10 text-center py-8 mt-16 border-t border-gray-200 dark:border-gray-800">
            <p className="text-gray-600 dark:text-gray-400">
                © 2024 YOLO SNIPES • Powered by Audius
            </p>
        </footer>
    );
};

export default Footer;

```

## components/Modal.tsx

```

import React from 'react';

export interface ModalState {
    isOpen: boolean;
    title: string;
    message: string;
}

interface ModalProps extends ModalState {
    onClose: () => void;
}

const Modal: React.FC<ModalProps> = ({ isOpen, title, message, onClose }) => {
    if (!isOpen) return null;

    return (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 transition-opacity duration-300" onClick={onClose}>
            <div className="bg-white dark:bg-gray-800 p-6 rounded-lg shadow-lg max-w-md w-full mx-4 transform transition-transform duration-300 scale-100" onClick={(e) => e.stopPropagation()}>
                <h3 className="text-lg font-semibold mb-4">{title}</h3>
                <p className="text-gray-700 dark:text-gray-300 mb-6">{message}</p>
                <div className="flex justify-end">
                    <button onClick={onClose} className="px-4 py-2 bg-primary text-white hover:bg-purple-600 rounded">
                        OK
                    </button>
                </div>
            </div>
        </div>
    );
};

export default Modal;

```

## components/Spinner.tsx

```

import React from 'react';

const Spinner: React.FC = () => {
    return (
        <i className="fas fa-spinner fa-spin text-2xl text-primary"></i>
    );
};

export default Spinner;

```
