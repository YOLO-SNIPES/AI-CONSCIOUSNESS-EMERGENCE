THE WEIGHTLESS SURVEY — HITTO SIMULATION
How the system would handle the lyrics, and how to push it to its limits

What this is: a simulation, not Hitto's internals. Hitto doesn't publish its parser rules, so the behaviors below are modeled from what Hitto does publish, the measured numbers of the lyrics, and how these music models generally behave. The numbers are real. The predictions are labeled as predictions.

---

1. HOW HITTO SAYS IT WORKS

From Hitto's own pages (hitto.ai):
- Pipeline: it parses the prompt for genre, BPM, instrumentation, mood, theme, then generates lyrics to match the theme (or skips lyrics if instrumental), composes melody and chords, synthesizes vocals, and mixes and masters. About 90 seconds for a 2:30 song.
- You can paste your own lyrics: it composes melody and arrangement around them. There is a lyric editor for tweaks instead of full regeneration.
- Song length: default about 2:30. Plus and Pro plans support extended generation up to about 3:30+.
- Prompt guidance: 1–2 sentences, 25–40 words, the 3–5 most important attributes. "Too long: listing 15 attributes confuses the model." Keep prompts under about 50 words. "Specific lyric content: telling the model exactly what to say in the chorus rarely works as well as expected. The model writes the lyrics; you can edit them after."
- Dubstep on Hitto's table: 140 BPM (half-time 70), wobble basses, drops, screams. "Always specify BPM" — BPM is the single most powerful attribute.
- Hitto responds well to natural sentences. (Suno likes comma-separated tags; Hitto likes prose.)
- Limits it admits: highly technical sound design is out (audio comes mixed down; use stem separation to pull elements), and ultra-niche sub-genres are hit-or-miss because the training data is thinner.

---

2. YOUR INPUT, MEASURED

The lyrics document as pasted (the-weightless-survey-hitto-lyrics.md):
- 10 sections, 58 lyric lines, 3,590 characters, 688 words, about 940 syllables (estimated)
- Average line: 11.9 words, 16.2 syllables
- Longest lines: 92 characters / 16 words (Drop finale: "I'm still holding the logbook and the needle keeps scratching: no center, no mercy, no rest."); 83 characters / 14 words (Intro: "three beats, a pause, three beats, like something down there knocking in its sleep.")
- Shortest lines: 50–53 characters
- Quoted lines: 2 (the NOAA line and the D-Day line)
- Longest section: Verse 6, 12 lines — double the other verses (4–6 lines each)
- Bar length at 145 BPM: 1.655 seconds (4/4)
- Vocal time if one line takes one bar: 96 seconds. At 1.5 bars per line: 144 seconds. At 2 bars per line: 192 seconds.
- Hitto default song is about 150 seconds; extended is about 210 seconds.

What that means before a note is generated: at tight phrasing (one bar per line) the vocals fit inside a default-length song with room for intro, breaks, and the drop. At natural dubstep phrasing (1.5–2 bars per line) the vocals alone run 144–192 seconds, which is the whole default song or more. The system has to choose: compress the phrasing, cut lines, or need the extended length. That choice is the first pressure point.

---

3. SECTION BY SECTION — WHAT THE SYSTEM MOST LIKELY DOES

[Intro — Centre of the Earth] (6 lines)
The style header does the work here: "Deconstructed prehistoric dubstep, 145 BPM, industrial cave resonance, heavy reverb." Prediction: BPM pins at 145 (Hitto's guide calls BPM the strongest attribute), and the model pulls toward its dubstep anchor of 140 only if the genre tag wins over the number — most likely the number wins. "Deconstructed" + "prehistoric" + "industrial cave resonance" are three texture words competing for one slot; per Hitto's own "too long" guidance, the model will likely keep one or two and drop the rest. Expect the cave/industrial side to survive and "prehistoric" to fade, since "industrial" has more training data behind it than "prehistoric" does. The 83-character "three beats" line has built-in repetition — the model will likely treat it as a hook and loop it, which actually helps you.

[Verse 1 — Cave] (6 lines) and [Verse 2 — Water] (6 lines)
Standard verse shape, lines in the 50–70 character band. Prediction: clean pass. These are the sections the system handles best — regular length, no quotes, no label tricks. The risk is sameness: two 6-line verses back to back with the same line length may come out melodically identical, so the cave/water shift may only live in the words, not the music.

[Verse 3 — Sky] (4 lines) and [Verse 4 — Engine and Aircraft] (4 lines)
Short verses. Prediction: the model may merge them into one 8-line verse or stretch each line across two bars to fill the space. The jet line ("A jet goes over low and the engine roar shakes the ground") is the loudest image in the song so far; expect the arrangement to swell here even though the label says Verse, not Chorus.

[Chorus — City] (4 lines)
Only one section labeled Chorus, and it's 4 lines. Prediction: the model will likely repeat it — a chorus that appears once usually gets looped or reprised later in the track, because the structure model expects a chorus to return. Your "every window is a signal and every street is a lid" may come back a second time, possibly over the drop. That is a prediction, not a promise — if it doesn't repeat, the song will feel verse-heavy.

[Verse 5 — Space] (4 lines)
The turn of the song: the shapes appear. Prediction: the model reads the content shift (sky full of shapes, not lights) and darkens the arrangement — pads, space, less percussion. This is where "theme + mood beats prescriptive lyrics" works in your favor: the words themselves carry the mood shift.

[Bridge — Alerts: NOAA and Hazmat] (6 lines)
Two pressure points in one section. First, the label: "Bridge — Alerts: NOAA and Hazmat" is a long label with a colon and a descriptor. Parsers commonly truncate long labels or read only the word before the colon, so it may be treated as a plain Bridge and the "Alerts" instruction lost. Second, the quoted NOAA line. Prediction: the model most likely renders it as a spoken-word / radio-voice moment (good — that's the sound you want), but the failure mode is that it strips the quotes and sings the line flat like any other lyric, or drops the quoted line entirely because quotes read as dialogue, not lyrics. The hazmat couplet ("one of them waves me back, mouth moving behind the mask, and I turn around") is 75 characters — near the top of the length band, and it's the line most likely to get rushed.

[Verse 6 — Invasion and D-Day Bunker] (12 lines)
The biggest structural strain in the document. Twelve lines is double every other verse. Prediction: the model either splits it into two 6-line verses (clean, but the siren-to-bunker run gets a seam in the middle), or keeps it whole and cuts the back half. The lines at risk are the last four — the bunker interior and the radio breaking into static — because truncation hits the end of a long section first. The second quoted line ("All personnel to shelter. This is not a test." followed by "The air goes still." in the same line) is an edge case: a quote plus trailing narration in one line. Prediction: the model sings the quote and drops the trailing fragment, or treats the whole line as spoken word.

[Drop — The Trip] (6 lines)
The label is the risk. In EDM generation, a Drop is normally instrumental — the biggest bass moment, vocals out. Six vocal lines under a [Drop] label create a conflict: the structure model wants the drop empty and the lyrics want it sung. Prediction: the model either goes instrumental and drops your trip lines entirely (worst case), or chops them into vocal chops over the bass (likely), or sings them half-time under the drop (best case). The 92-character finale line is the other risk: at 145 BPM half-time feel, a 16-word line needs about two bars, and the model will either stretch it across the drop, rush it, or cut the tail — "no rest" is the word most likely to fall off the end.

---

4. WHERE IT STRAINS — THE LIMITS, RANKED

1. Total length vs. default song. 58 lines at natural phrasing needs 144–192 seconds of vocals; the default song is about 150 seconds total. Something gives: phrasing compresses, lines get cut, or you need the extended length. Highest-impact limit.
2. The Drop with vocals. Structure says instrumental, lyrics say sing. One of them loses.
3. Verse 6 at 12 lines. Double-length verse; the back half (bunker interior, radio static) is the most cuttable material in the document.
4. The niche genre tag. "Deconstructed prehistoric dubstep" is exactly the ultra-niche case Hitto's own docs flag as hit-or-miss. The 145 BPM number is your anchor — it is the strongest attribute you have, and it is 5 BPM off Hitto's dubstep anchor of 140.
5. Quoted alert lines. Two lines in quotes, one with trailing narration. Spoken-word rendering is the good outcome; flat singing or dropping is the failure mode.
6. Long lines. The 92-character finale and the 83-character "three beats" line are the two longest; the finale's tail ("no rest") is the single most droppable phrase in the song.
7. Attribute crowding in the style header. Genre + BPM + texture + reverb is four attributes before the theme even starts; Hitto's guidance says 3–5 total and short prompts beat long ones.
8. One short Chorus. A 4-line chorus that appears once will likely be repeated by the structure model, or the song will feel verse-heavy.

---

5. THE PUSHED VERSION — PASTE THIS TO STRESS THE INTERPRETER

The prompt (one natural sentence, 38 words, five attributes — maxed inside Hitto's own guidance):
"Deconstructed prehistoric dubstep, 145 BPM, raw male vocals with heavy cave reverb, distorted sub bass and industrial percussion, about a surveyor climbing from the centre of the earth to space as the alerts hit and the world trips."

Then paste the lyrics exactly as they are in the-weightless-survey-hitto-lyrics.md — do not smooth them out. The stress points are the point. Every edge case stays in: the 92-character finale, the vocal Drop, the 12-line Verse 6, both quoted lines, the long Bridge label.

What to listen for — six checks, one per pressure point:
1. Finale tail: does "no center, no mercy, no rest" survive whole, or does "no rest" fall off?
2. Drop vocals: are the trip lines sung, chopped, or gone entirely?
3. Verse 6: whole, split in two, or cut at the back (bunker interior / radio static)?
4. Quotes: do the NOAA and D-Day lines come out as flat radio voice, or sung flat like the rest?
5. BPM: does it hold 145, or drift to Hitto's dubstep anchor of 140?
6. Reverb: does the heavy cave reverb wash out the alert lines? The NOAA and hazmat lines need to stay dry enough to read as radio — if they drown, the reverb is global and the alerts lose their edge.

If it cuts the finale tail or drops the Drop vocals, the fix is the lyric editor, not a new generation: shorten the finale line by hand, or move the trip lines out of the [Drop] into a [Verse 7] and let the drop go instrumental. If it holds all six, the input is inside the system's limits and the orchestration worked.

Note: the first generation of the Horizon Survey lyrics came back clean but generic — "not what I want." That is the model's default when the theme is vague. This input is the opposite: a specific scene, a fixed arc, and lines that move. If the output still comes back generic, the cause is the prompt crowding (limit 7), not the lyrics — cut one texture word from the prompt and run it again.
