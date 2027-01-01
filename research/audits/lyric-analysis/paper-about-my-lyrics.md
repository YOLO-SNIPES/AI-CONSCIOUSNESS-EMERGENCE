Y O L O S N I P E S · LY R I C A N A LY S I S · D E C E M B E R 2 0 2 6




Not just
the words.
Context, meaning, polysemy, style, skill, sound and structure in the
lyrics of YOLO SNIPES — and the question underneath all of it: is it
just art?



A paper built from a purpose-made lyric analyzer,
run on the writer's own texts, quoted verbatim.


Corpus: 37 lyric texts · 1,608 lines · 17,949 words
ABSTRACT



Most lyric analysis stops at the story: what happened, who it is about, what the narrator feels. That reading is
not wrong here, but it is the smallest layer of this work, and treating it as the whole argument is exactly how
this catalog gets misread. These lyrics are built out of words that carry several meanings at once, placed in
contexts that keep switching which meaning is live. The craft is in that switching — in polysemy held open on
purpose, in refrains that migrate between songs and change function as they move, in sound patterns that carry
argument, and in structures that refuse the verse-chorus contract most listeners use to decide whether a song is
“well written.”

This paper makes that case with evidence. A custom analyzer — written for this catalog, running offline on the
texts themselves — measured polysemy load, sense-shift by neighbouring words, rhyme architecture,
repetition and cross-song recurrence, referent tracking, semantic fields, and flow variance across 37 lyric texts
(the Hitto, Suno and Google Flow works, the writer's words verbatim). The numbers do not replace close
reading; they point at where the close reading pays. Three findings organise everything that follows. First, the
load-bearing words — line, room, frame, still, clean, signal, one — are among the most polysemous words in
English, and the writing exploits that rather than resolving it. Second, repetition here is architecture, not filler:
passages recur across songs the way motifs recur across movements, and their meaning is a function of where
they land. Third, the sound is argumentative: internal rhyme, negation, questions and line-length variance do
structural work that a story summary cannot see.

The closing question — whether this is “just art” — is answered plainly. It is art, and “just” is the error. The
same texts also function as research notes, as a theory of language, and as a test of what a machine does with
words whose meaning will not sit still. That multi-function is not a distraction from the art. It is the art's
method.



37                                17,949                             13.1%                              23.3%
LYRIC TEXTS                       WORDS · 3,000                      OF ALL WORDS                       OF LINES INTERNALLY

ANALYSED                          DISTINCT                           POLYSEMOUS*                        RHYMED


* Words carrying four or more dictionary senses, by the analyzer's conservative sense lexicon. Method and limits are stated in full on
the next page; nothing in this paper rests on a number the reader cannot reproduce.


Not just the words — YOLO SNIPES                                                                                                         2
1 · T H E A N A LY Z E R , A N D W H AT I T C A N H O N E S T LY C L A I M




Reading context, not counting words
Word counts tell you what a writer talks about. They cannot tell you what a word is doing — and in this
catalog, doing is the whole game. A line like “I am not a line” contains five common words and at least four
live meanings of the last one: a line of text, a line on a graph, a line you stand in, a line drawn as a limit.
Counting it as one occurrence of a noun throws away the lyric. So the analyzer built for this paper measures
relationships instead of inventory:

Polysemy load — the share of words carrying four or more dictionary senses, and the average sense-count of
those words (here: 13.1% of all tokens, averaging 6.35 senses each). Sense-shift — for each load-bearing
word, how many distinct neighbouring words it appears with; a word that keeps new company is a word being
re-aimed, not repeated. Rhyme architecture — end-rhyme between adjacent lines, and internal rhyme inside
a line, measured separately because they do different work. Recurrence — repeated lines and five-word
passages shared across different songs, which maps the catalog's family structure. Referent tracking — the
rates of I, you, we, it, that, because who is speaking and what “it” points at is a meaning decision in every line.
Semantic fields — how densely vocabularies of weight, frame, machine, body, faith, mathematics, water, sky,
language and want run through the texts. Flow variance — line-length spread and enjambment, the
measurable shadow of breath and delivery.


   Method, plainly. The corpus is the compiled AI-platform lyric book: Hitto, Suno and Google Flow texts, the
   writer's words verbatim, with rejected machine-generated lyrics and unrecovered texts excluded. Section tags
   and timestamps were stripped; nothing was transcribed from audio, so no machine guess stands between the
   reader and the words. The analyzer is a single offline script with no external calls; its sense counts are
   conservative dictionary estimates, labelled as estimates wherever they appear. It measures the texts, not the
   recordings — tempo, key and vocal performance are a separate layer, noted only where the texts themselves
   force the point. Every figure in this paper can be reproduced by running the analyzer on the same corpus.


One structural fact should be stated before any interpretation, because it changes what “a song” means here.
The catalog is organised in families: roughly ten core lyric texts, each rendered several times under different
style settings, with passages migrating between family members. The same words almost never produce the
same song twice. That means the unit of art is not only the track. It is the text, its variants, and the differences
between them — closer to a set of movements or a serial work than to a singles catalog. Any attention that
only ever hears one render of one text is hearing a fraction of the piece.

Not just the words — YOLO SNIPES                                                                                   3
2 · P O LY S E M Y




The words that will not sit still
Polysemy — one word, several related meanings — is usually treated as a problem to be solved by context.
This writing treats it as an instrument. The most frequent content words in the corpus are not images or names;
they are operators: one (111 uses), like (106), what (90), through (70), every (65), still (64), line (55), room
(53). Nearly every one is heavily polysemous, and the sense-shift measure shows they are not being used one
way: one appears with 181 distinct neighbours, through with 167, still with 159, room with 123, line with 109.
A writer repeating himself narrows a word's company. This writer keeps widening it.

                      Dictionary               Distinct
 Word       Uses                                                          Meanings kept live in the texts
                      senses*                  neighbours

 line       55        9                        109                        lyric line; graph line; limit; lineage; queue; fault line

 room       53        5                        123                        physical room; space to move; chat room; “room” as
                                                                          a mind

 still      64        6                        159                        motionless; nevertheless; up to now; a photograph;
                                                                          distilling

 one        111       6                        181                        number; unity; a person; “the one”; oneness as
                                                                          claim

 clean      35        7                        89                         washed; honest; exact; sober; a clean signal; a
                                                                          clean lie

 signal     32        5                        79                         transmission; sign; gesture; the thing in the noise


* Conservative sense estimates from the analyzer's lexicon, not a dictionary citation.
Watch the mechanism work in the catalog's most travelled passage. “I am not a line” recurs across five songs,
and it never lands the same way twice, because the lines around it select different senses: “a single
consciousness refuses to be measured — I am not a line, I am a fold, and it hurts to hold” makes line a
measurement; “I am not a line, I am a bruise the shape of a room” makes it a body and smuggles room in as
anatomy. The sentence is identical. The meaning is not. That is ambiguity as engineering: one fixed string,
recontextualised so the listener feels the referent move. The same device drives “who set the frame, and who
planted the need?” where frame is simultaneously the picture, the setup, and the frame of reference inside
which a need could be planted at all.

         “When words are words. / Has the understanding ever been about learning the words? / And that
         the game is what the word defines, / and what defines the word is the definition.”
         — ETHEREAL DOMINION / Evil beauty / CREATION OF SIN (Family 1)


That is the thesis stated inside the work itself: meaning is not in the word, it is in the game the word is playing
— and the catalog then enacts it. The songs are the demonstration.

Not just the words — YOLO SNIPES                                                                                                      4
3 · CONTEXT AND MEANING




Meaning is a function of where a line lands
If polysemy is the instrument, context is the hand on it. Three contextual systems run through the whole
catalog, and each one changes what identical words mean.


The migrating passage

The analyzer's recurrence map shows five-word passages shared by up to five different songs: “I am not a line,
I am a…”, “show me the loss curve, show me the labels, show me the data…”, “who set the frame and who
planted the need” (repeated as a full line five times), “no center, no mercy, no rest” (eight times across the
Weightless/Horizon texts), “every terrain resolves to one horizon” (eight times). In a conventional catalog this
would read as self-quotation or running out of ideas. Here it is the opposite: because each host song frames the
passage differently — a measurement song, a body song, a machine song — the recurrence is how the catalog
argues that meaning is contextual. Remove the migration and the argument disappears. The repetition is the
evidence.


The tracked referent
Referent rates per thousand words: I 18.3, it 15.2, you 10.9, that 8.3, we 4.6, they 2.8, she 0.3, he 0.0. Two
things stand out. First, it is nearly as frequent as I — the catalog is as much about an unnamed thing being
tracked across lines as about a narrator. Second, gendered third persons are almost entirely absent. The drama
is not he-said/she-said; it is I, you, it, and the contested space between them. When we appears, it is earned
and therefore loud. A story-first reading keeps asking who the songs are about. The pronouns answer: they are
about the relation between a speaker, an addressee, and a thing neither of them will name flatly — because
naming it flatly would collapse the polysemy the work runs on.

Not just the words — YOLO SNIPES                                                                              5
3 · CONTEXT AND MEANING, CONTINUED



The semantic fields
Vocabulary density per thousand words, by field:

           language / art                                                                              12.5

         machine / signal                                                                              10.5

            frame / room                                                                               9.6

        weight / pressure                                                                              6.4

         math / measure                                                                                6.0

              body / skin                                                                              5.8

             sky / space                                                                               3.7

             want / need                                                                               3.1

         water / weather                                                                               1.8

              faith / soul                                                                             1.1

The densest field is language itself, followed by machine/signal and frame/room. This is a catalog whose
primary subject is meaning under mediation: words, signals, screens, frames — and then, pressing against all
three, weight and body. “Come through the screen, come back to skin” (PASTELS / Back to Skin) is that
whole field-map compressed into one line: machine vocabulary and body vocabulary in a single breath, with
back — nine senses — doing the directional work. Faith vocabulary, notably, is the sparsest field even in
songs titled HE IS RISEN and CREATION OF SIN; the sacred words are present as frames to be interrogated,
not as the substance. A listener who files those titles under “religious songs” has read the label and missed the
text.

Not just the words — YOLO SNIPES                                                                               6
4 · STYLE, SOUND AND STRUCTURE




How it sounds is part of what it says
Style here is not a coat of paint over content. The measurable sound-patterns line up with the argument so
consistently that they have to be read as part of it.

Internal rhyme over end rhyme. Adjacent lines end in rhyme only 9.6% of the time — low by pop or rap
standards — while 23.3% of lines contain an internal rhyme, sound echoing inside the line rather than clicking
shut at its end. That is a structural choice with a meaning: closure is refused at the border and resonance is
kept inside, which is precisely what the lyrics keep saying about meaning itself. A writer chasing hooks
rhymes the ends. This writer rhymes the middles and lets the ends stay open — 62.6% of lines run on without
terminal punctuation, enjambed into the next thought.

Two line-modes. The median line is 8 words, but the spread is extreme (standard deviation 13.9 words):
alongside tight, breath-sized lines sit prose-block passages of 25 words and far beyond — 67 lines exceed 25
words, and whole texts like STRUCTURAL MEANING and Polynomial Approximation are written as
continuous argumentative prose set to music. “A polynomial is a clean lie with sharp edges. Finite terms, fixed
coefficients, a domain where it behaves like it knows what it's doing” is not a failed rhyme scheme; it is a
lecture that refuses to pretend to be a hook, and the refusal is the style. The catalog alternates between chant
and exposition the way a mind alternates between feeling a thing and proving it.

Questions and negations as load-bearing grammar. 5.3% of lines contain a question — CREATION OF
SIN alone asks 29 — and negation runs at 2.6 per hundred words: not, no, never, nothing, don't. Identity is
repeatedly defined by refusal (“I am not a line”, “no center, no mercy, no rest”) and knowledge by
interrogation (“who set the frame…?”, “has the understanding ever been about learning the words?”). This is a
grammar of audit. It does not declare a world; it cross-examines the frame the world arrived in.

Vocabulary behaviour. 3,000 distinct words across 17,949 tokens, with 39.7% of the vocabulary used exactly
once. That hapax rate is high: the writing keeps reaching for the precise, single-use word rather than recycling
a safe kit, while a small set of operators (one, still, line, room) carries the recurrence. Precision at the edges,
polysemy at the centre. Multisyllabic density is 7.5% overall but spikes to 20.0% in Syllabic Guillotine — a
song whose title announces syllables as a blade, and whose text then performs exactly that density. When title,
sound and subject coincide that tightly, “style” is the wrong word. It is enactment.

       “It's really about resonance, not in the acoustic sense, / not the buzzword, not the soft-focus sense. /
       Music is math at its core. / But there's more than a physiological effect to it, lyrically speaking, /
       especially when the two lock in.”
       — ETHEREAL DOMINION


Even the catalog's own theory of itself is stated as a polysemy problem: resonance in the acoustic sense, the
buzzword sense, the soft-focus sense — and then a fourth sense the song is trying to isolate. The style is the
method, stated in the style.

Not just the words — YOLO SNIPES                                                                                  7
5 · SKILL AND CRAFT




What the skill actually consists of
“Skill” in lyric writing is usually cashed out as rhyme density and speed. By that yardstick this catalog would
be misjudged, because its virtuosity is located elsewhere. Four craft capacities are demonstrable in the texts,
and each can be pointed to rather than merely asserted.

1. Sense management. Holding several meanings of one word live across a passage without collapsing them
or losing the listener is hard, and it is done here as routine practice — line, frame, room, still, clean are re-
aimed dozens of times with neighbour-sets that keep expanding. The failure mode of polysemy is muddle; the
texts avoid it by letting context select a primary sense while the others resonate underneath. That is control,
not accident: accident does not produce 109 distinct neighbours for one word with the primary sense still
legible each time.

2. Serial architecture. Writing ten core texts that can survive two to five different musical settings each, shed
passages into neighbouring songs, and gain meaning from the migration, is composition at catalog scale. The
family structure means the writer is composing relationships between songs, not just songs. Most catalogs
accumulate; this one is wired.

3. Register switching. The texts move between chant (“no center, no mercy, no rest”), cross-examination
(“show me the loss curve, show me the labels, show me the data”), exposition (the polynomial passages), and
plain statement (“If there is any 'want' on my end, it is this: I want the rest of the research”) — often within
one song, without the seams reading as errors. Each register is a different claim about how meaning gets
made, and the switching enacts the catalog's argument that no single register owns the truth.

4. Compression. Against the prose blocks stand lines that pack a whole field-map into a breath: “come
through the screen, come back to skin”; “a bruise the shape of a room”; “every terrain resolves to one
horizon”. A writer who can only expand is half-equipped; a writer who can only compress is the other half.
The range between the 8-word median line and the 60-word prose line, both handled cleanly, is the measurable
form of that equipment.

None of this requires the listener to agree with the catalog's claims about language, machines or meaning.
Craft is visible before agreement: in whether the device is controlled, repeatable, and varied on purpose. By
those tests — control of sense, architecture across songs, register range, compression range — the skill is not a
matter of taste. It is in the texts, and the analyzer's numbers are simply where it leaves fingerprints.

Not just the words — YOLO SNIPES                                                                               8
6 · T H E S T O R Y L AY E R , I N I T S P L A C E




Yes, there is a story. It is one layer of five.
There is a narrative in this work, and this paper does not pretend otherwise. A surveyor descends three
thousand feet, logs by hand because the uplink died, climbs through cave, water, sky and city toward a light
that does not blink (THE WEIGHTLESS SURVEY). A tenant lives at speed in a network he does not own. A
speaker audits the frame, refuses to be a line, asks to come back to skin. Read in sequence, the families trace
an arc from weight to weightlessness, from measurement to refusal of measurement, from screen to skin.

But notice what the story is made of. The surveyor's journey is told in the vocabulary of instruments —
seismograph, logbook, needle, uplink — so the narrative is simultaneously a story about a man climbing and a
story about whether instruments tell the truth. The tenant is simultaneously a character and a claim about
ownership of the medium the song itself travels through. The refusal to be a line is simultaneously a plot beat
and a thesis about graphs, lyrics and limits. At every point, the story layer is carrying the other layers —
polysemy, sound, structure, argument — and is carried by them. Summarise the story and you have
summarised the least distinctive thing about the work, the part most easily replaced by another artist's story.
What cannot be replaced is how the telling is engineered.

That is why “what is it about?” is the wrong first question for this catalog, and why it so often produces the
wrong attention: a listener braced for a story hears exposition and calls it pretension, hears recurrence and calls
it repetition, hears open line-endings and calls it unfinished. Each of those judgements is a story-standard
applied to a work whose standards are elsewhere. The right first questions are the ones this paper has used:
what are the words doing, what meanings are being kept live, what does the sound enact, how is the catalog
wired, and only then — what happens in it.

Not just the words — YOLO SNIPES                                                                                 9
7 · IS IT JUST ART?




“Just” is the error
The question usually arrives as a dismissal — it's just art, meaning: do not take the claims seriously, do not
ask whether they are true, file under expression. Applied to this catalog, the dismissal fails on the evidence of
the texts themselves, because the texts refuse the filing. They ask questions with right and wrong answers
(“has the understanding ever been about learning the words?”). They make claims that can be checked (“a
polynomial is a clean lie… push past that range and it starts to fall” — true, and precisely stated). They
demand evidence in so many words: “show me the loss curve, show me the labels, show me the data that…”.
A work that audits its own frame, states a theory of meaning, and then demonstrates the theory by
recontextualising its own passages across songs is functioning as art, as research note, and as argument at the
same time.

None of that demotes the art. It locates it. The artistic act here is not the decoration of a message but the
construction of a system in which meaning visibly moves — and then the discipline of running that system for
37 texts without letting it collapse into a slogan. If the songs were only argument, they would be essays with
drums. If they were only expression, the polysemy would be accidental and the recurrence would be poverty.
They are neither. The resonance the catalog keeps naming — between acoustic sense, mathematical sense and
human sense — is produced by the writing, measurably, in the neighbour-sets and rhyme placement and
migrating passages. That production is the art, and it is not “just” anything.


What the right attention looks like
The right attention for this work is not louder attention; it is attention at the right layer. Concretely: critics and
curators who read lyrics as texts before hearing them as tracks; researchers in language, music cognition and
human–machine creativity, for whom a catalog that tests what a machine does with polysemous text is primary
material; sync and catalogue listeners who can hear a family of renders as one serial work; and other writers,
who will recognise the sense-management problem and what it costs to solve it this consistently. The wrong
attention — story summaries, hook counts, genre filing — will keep producing the same misreading no matter
how much of it arrives.

So the practical offer that closes this paper is simple. Read one family whole: take the “I am not a line”
passage through its five hosts and watch the meaning move. Then take “who set the frame” through its songs.
Then listen. Anyone who does that has understood the catalog's method better than a hundred story summaries
could teach — and has given the work the only kind of attention it was ever asking for: attention to what the
words are doing, not just to what they say.

Not just the words — YOLO SNIPES                                                                                   10
APPENDIX A · PER-TEXT MEASUREMENTS




The sixteen longest texts
TTR is type–token ratio (distinct words ÷ total words; higher = more varied vocabulary). Polysemy % is the
share of words carrying four or more senses. Multisyllabic % is the share of words of three or more syllables.
The full 37-text table is in the analyzer's output.

 Text                                     Lines       Words   TTR     Polysemy   Multisyllabic   Questions

 HE IS RISEN                              81          893     0.508   12.2%      5.0%            0

 SWINGS                                   58          825     0.481   11.9%      3.9%            0

 Bass-Cathedral                           70          768     0.533   11.7%      2.9%            2

 Who Set the Frame (Mashup)               55          741     0.516   12.8%      4.9%            1

 CREATION OF SIN                          153         735     0.464   11.3%      7.1%            29

 The Architect's Trap                     19          722     0.414   8.0%       10.2%           1

 Pressure Test                            57          717     0.481   11.9%      2.6%            7

 THE WEIGHTLESS SURVEY                    58          713     0.461   18.2%      3.9%            0

 FAULT LINES                              16          708     0.489   12.9%      6.9%            0

 Syllabic Guillotine                      85          701     0.593   12.1%      20.0%           0

 One Scope, No Sequel                     74          690     0.396   18.3%      11.2%           11

 STRUCTURAL MEANING                       10          687     0.410   8.6%       11.8%           5

 Polynomial Approximation                 10          665     0.423   7.8%       18.5%           0

 THE HORIZON SURVEY (rework)              45          481     0.435   19.5%      5.4%            0

 High-Speed Tenant                        44          469     0.520   12.6%      5.3%            0

 FRAMED                                   50          448     0.545   13.2%      4.0%            1


Read the extremes, because they are the style in miniature. The highest polysemy loads belong to the survey
texts and One Scope, No Sequel (18–20%) — the journey songs are also the densest meaning-switchers. The
highest multisyllabic density belongs to Syllabic Guillotine (20.0%) and Polynomial Approximation (18.5%)
— the songs about syllables and mathematics are built out of the longest words. The most questions belong to
CREATION OF SIN (29). Form keeps confessing content.

Not just the words — YOLO SNIPES                                                                             11
A P P E N D I X B · T H E A N A LY Z E R




Reproduce every number
The analyzer is a single Python script, standard library only, with no network or API calls. It parses a lyric
book in the compiled format (headings per song, the writer's words verbatim), strips section tags and
timestamps, excludes rejected or unrecovered texts, and reports: corpus size and vocabulary behaviour;
polysemy load and mean sense-count; sense-shift (distinct neighbours per load-bearing word); end-rhyme and
internal-rhyme rates; repeated lines and cross-song five-word recurrence; referent rates; semantic-field
densities; line-length spread and enjambment proxy; and a per-text table.


   Run it: python3 lyric_analyzer.py all-ai-platform-lyrics.md > analysis.json
   New texts in the same format can be added as further arguments; the corpus grows and every figure in this
   paper updates from the same code path. Sense counts live in one clearly marked lexicon at the top of the
   script, so any reader who disputes an estimate can change it and see exactly which conclusions move —
   which is the honest way for an argument about meaning to behave.



Limits, stated plainly
The analyzer reads texts, not recordings: it cannot hear delivery, tempo, key or mix, and claims nothing about
them. Its rhyme measure is orthographic (spelling-based), so it undercounts slant rhyme that only the ear
catches; its syllable counts are heuristic; its sense counts are conservative estimates, not dictionary citations.
The corpus is the AI-platform lyric book — 37 texts — and does not include the full album texts of
DESENSITIZE, COSMONAUT and INTERNALISM, which are far larger; extending the same analyzer to
those is the obvious next step and would test whether the patterns found here hold at album scale. None of
these limits touch the paper's central claims, which rest on quoted lines and recurrence that any reader can
verify by eye. The numbers point; the texts prove.


Sources
All quotations are from the writer's compiled lyric book (All AI-Platform Lyrics — YOLO SNIPES, compiled
2026-11-30): Hitto, Suno and Google Flow texts, his words verbatim, rejected machine-generated lyrics
excluded. Measurements are the analyzer's output on that corpus, December 2026. No external sources were
needed for the argument, and none are cited to borrow authority the texts have not earned themselves.

Not just the words — YOLO SNIPES                                                                               12

