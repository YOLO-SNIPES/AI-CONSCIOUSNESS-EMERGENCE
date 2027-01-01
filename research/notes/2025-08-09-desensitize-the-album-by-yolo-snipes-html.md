# DESENSITIZE -THE ALBUM- by YOLO SNIPES.html

- Author: Jacob L. Farmer
- Source (Google Drive): DESENSITIZE -THE ALBUM- by YOLO SNIPES.html
- Modified: 2025-08-09T03:44:34.905Z
- Category: notes
- Provenance: Extracted in the 2026-12-31 deep Drive/Docs sweep for YOLO-SNIPES/AI-CONSCIOUSNESS-EMERGENCE; plain-text extract, formatting not preserved. Excluded-tool, private-location, email and share-link mentions redacted where present.
- Note: Album page HTML source as stored in Drive.

---

<!DOCTYPE html>
<html lang="en">
<head>
    <meta name="description" content="Promotes my album on Audius via embed">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DESENSITIZE [THE ALBUM] by YOLO SNIPES MUSIC</title>

    <!-- Open Graph / Social Media Meta Tags for Share Previews -->
    <meta property="og:title" content="DESENSITIZE [THE ALBUM] by YOLO SNIPES">
    <meta property="og:description" content="We're live in a world that has, in many ways, become desensitized and unable to empathize with other cultures and species. The dangerous part is that we objectify others and have somehow removed ourselves, mentally, from the very planet we inhabit. Been in the works since Jan. 10th, 2020 with Nat James and Lox Chatterbox.">
    <meta property="og:image" content="https://pfst.cf2.poecdn.net/base/image/151dce878a9e2ecf523389fb98060d5af514af9aab289ac2666f79b40d401784?w=1000&h=1000">
    <!-- IMPORTANT: Replace "YOUR_CANVAS_APP_LIVE_URL_HERE" with the actual URL of your app once it's live/shared -->
    <meta property="og:url" content="YOUR_CANVAS_APP_LIVE_URL_HERE"> 
    <meta property="og:type" content="music.album">
    <meta property="og:site_name" content="YOLO SNIPES">

    <link href="https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@400;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        /* Custom styles to match album art and focus on the provided embed */
        body {
            font-family: 'Inter', sans-serif; /* Default font */
            background-color: #000000; /* Fallback deep black background */
            /* Using the actual album cover art as background */
            background-image: url('https://pfst.cf2.poecdn.net/base/image/151dce878a9e2ecf523389fb98060d5af514af9aab289ac2666f79b40d401784?w=1000&h=1000');
            background-size: cover; /* Cover the entire background */
            background-position: center; /* Center the background image */
            background-repeat: no-repeat; /* Do not repeat the image */
            background-attachment: fixed; /* Keep background fixed when scrolling */
            display: flex;
            flex-direction: column; /* Allow content to stack vertically */
            justify-content: flex-start; /* Align content to the top */
            align-items: center;
            min-height: 100vh;
            margin: 0;
            padding: 20px;
            box-sizing: border-box;
            color: #ffffff; /* Default text color */
            overflow-x: hidden; /* Prevent horizontal scrolling */
        }

        /* Dark overlay to improve text readability over the album art background */
        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: linear-gradient(135deg, rgba(0, 0, 0, 0.7), rgba(0, 0, 0, 0.4));
            z-index: -1;
        }

        .header-content {
            text-align: center;
            margin-bottom: 3rem; /* Space between header and embed */
            padding: 2rem; /* Increased padding */
            background-color: rgba(26, 26, 26, 0.95); /* Darker, slightly transparent background for better match */
            border-radius: 1rem; /* Rounded corners to match embed-wrapper */
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.9), 0 0 25px rgba(255, 0, 0, 0.6); /* Stronger shadow with red glow */
            backdrop-filter: blur(5px); /* Slightly blur background behind header */
            border: 3px solid #ff0000; /* Thicker Red border */
            width: 100%; /* Take full width */
            max-width: 700px; /* Max width to match embed-wrapper */
            position: relative;
            z-index: 2;
        }

        .album-cover-container {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 2rem;
            margin-bottom: 1.5rem;
            flex-wrap: wrap;
        }

        .album-cover {
            width: 150px;
            height: 150px;
            border-radius: 0.75rem;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.8), 0 0 15px rgba(255, 0, 0, 0.4);
            border: 2px solid #ff0000;
            object-fit: cover;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }

        .album-cover:hover {
            transform: scale(1.05);
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.9), 0 0 25px rgba(255, 0, 0, 0.8);
        }

        .title-section {
            flex: 1;
            min-width: 300px;
        }

        .album-title {
            font-family: 'Cinzel Decorative', serif; /* Font matching album art */
            color: #ff0000; /* Red text from album art */
            font-size: 3.5rem; /* Larger title */
            font-weight: 700;
            margin-bottom: 0.5rem;
            letter-spacing: 0.1em; /* More spaced out letters */
            text-shadow: 0 0 10px rgba(255, 0, 0, 0.8), 0 0 20px rgba(255, 0, 0, 0.6); /* Red glowing text effect */
            line-height: 1.1; /* Adjust line height for better appearance */
        }

        .artist-name {
            font-family: 'Cinzel Decorative', serif; /* Same font for artist name */
            color: #ffffff; /* White for artist name */
            font-size: 2rem;
            font-weight: 400;
            margin-bottom: 0.5rem;
            letter-spacing: 0.08em;
            text-shadow: 0 0 5px rgba(255, 255, 255, 0.6); /* Subtle white glow */
        }

        .album-description {
            font-family: 'Inter', sans-serif; /* Standard font for description */
            color: #d1d5db; /* Light gray for readability */
            font-size: 1.1rem;
            max-width: 600px;
            margin: 1rem auto 0;
            line-height: 1.6;
        }

        .embed-wrapper {
            width: 100%;
            max-width: 700px; /* Max width for the embed container */
            background-color: rgba(26, 26, 26, 0.95); /* Darker, slightly transparent background for better match */
            border-radius: 1rem; /* Rounded corners */
            padding: 1.5rem;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.9), 0 0 25px rgba(255, 0, 0, 0.6); /* Stronger shadow with red glow */
            border: 3px solid #ff0000; /* Thicker Red border matching album art */
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            margin-top: 2rem; /* Space from the header */
            position: relative;
            z-index: 2;
        }

        /* Responsive container for the Audius embed (maintains aspect ratio) */
        .audius-embed-container {
            position: relative;
            width: 100%;
            height: 0; /* This is crucial for the padding-bottom trick */
            /* The 'flavor=card' embed seems to work well with a square aspect ratio.
               If it looked too tall or too short, this percentage would be adjusted. */
            padding-bottom: 100%; /* Maintains a 1:1 aspect ratio (square) */
            padding-top: 120px; /* Adds space at the top for the Audius player's header/controls */
            border-radius: 0.75rem; /* Rounded corners */
            overflow: hidden; /* Ensures rounded corners are visible */
            background-color: #000000; /* Fallback for iframe area */
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.3); /* Subtle shadow */
        }

        .audius-embed-container iframe {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%; /* Iframe fills its responsive parent container */
            border: none;
        }

        /* Responsive adjustments for smaller screens */
        @media (max-width: 768px) {
            .header-content {
                padding: 1.5rem; /* Adjust padding for smaller screens */
            }
            .album-cover-container {
                flex-direction: column;
                gap: 1rem;
            }
            .album-cover {
                width: 120px;
                height: 120px;
            }
            .album-title {
                font-size: 2.5rem;
            }
            .artist-name {
                font-size: 1.5rem;
            }
            .album-description {
                font-size: 1rem;
            }
            .embed-wrapper {
                padding: 1rem;
            }
            /* The .audius-embed-container will automatically scale with width */
        }
        @media (max-width: 480px) {
            .album-cover {
                width: 100px;
                height: 100px;
            }
            .album-title {
                font-size: 2rem;
            }
            .artist-name {
                font-size: 1.2rem;
            }
        }
    </style>
</head>
<body class="selection:bg-red-800 selection:text-white">
    <div class="header-content">
        <div class="album-cover-container">
            <img src="https://pfst.cf2.poecdn.net/base/image/151dce878a9e2ecf523389fb98060d5af514af9aab289ac2666f79b40d401784?w=1000&h=1000" 
                 alt="DESENSITIZE Album Cover" 
                 class="album-cover">
            <div class="title-section">
                <h1 class="album-title">DESENSITIZE</h1>
                <p class="artist-name">YOLO SNIPES</p>
            </div>
        </div>
        <p class="album-description">
            We're live in a world that has, in many ways, become desensitized and unable to empathize with other cultures and species. The dangerous part is that we objectify others and have somehow removed ourselves, mentally, from the very planet we inhabit.<br><br>
            Been in the works since Jan. 10th, 2020 with Nat James and Lox Chatterbox.
        </p>
    </div>

    <div class="embed-wrapper">
        <div class="audius-embed-container">
            <!-- Iframe now responsive via CSS, so height/width attributes are removed from here -->
            <iframe 
                src="https://audius.co/embed/album/WVJWo9?flavor=card" 
                title="DESENSITIZE [THE ALBUM] by YOLO SNIPES" 
                allow="encrypted-media" 
                scrolling="no" 
                allowfullscreen 
            ></iframe>
        </div>
    </div>
</body>
</html>
