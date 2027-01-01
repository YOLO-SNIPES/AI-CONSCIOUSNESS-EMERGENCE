# Beyond Measurement — Music, AI, and What the Numbers Do Not Touch

Jacob, Dec 25 2026: "I feel theres more to music and ai than what science has touched."

This document takes that seriously without coronating it. Every claim below is tagged:

- **[Evidence]** — supported by published research or by DESENSITIZE measurements already on disk.
- **[Inference]** — a reading of evidence, labeled, arguable.
- **[Speculation]** — a proposed mechanism or quantity that does not exist yet as a measurement. Speculation here is not decoration. Each speculative item states what would have to be built or observed to test it, and what result would kill it.

Mechanism over coronation, throughout. Where a word like "resonance" or "field" appears, it is either defined operationally or flagged as undefined. No invented measurements for DESENSITIZE. Track data cited is from `PROXY-AND-ANGLES.md` and `MEASUREMENTS-RESEARCH.md` in this folder.

---

## 1. The honest starting point: what current MIR actually measures

Music information retrieval (MIR) measures the signal and the record around the signal. Loudness, tempo, key, spectrum, structure boundaries, tags, captions, embeddings. The Music Utility now does this layer well and, as of today, explains each quantity's standard and error limits next to the number.

**[Evidence]** The frontier literature itself says this layer is not understanding. The BASS benchmark (2,658 questions, 1,993 songs, 14 audio language models) found even frontier models struggle on structural segmentation and artist collaboration while performing best on lyric transcription, concluding that models "leverage linguistic priors effectively but remain limited in reasoning over musical structure, vocal, and musicological attributes." Source: https://arxiv.org/abs/2602.04085

**[Evidence]** A current music-LLM tutorial's limitations page is blunter: on tasks whose answer is a sequence aligned to audio, the best audio-text LLM reaches F-measure 30.3 on beat tracking against 88.3 for a supervised tracker, 7.2 against 72.3 on melody extraction, 33.8 against 70.3 on structure boundaries. Caption metrics "reward overlap with a reference sentence and correlate poorly with whether the description fits the music." Models often answer from the wording of the question rather than the audio. Source: https://music-llm-tutorial.github.io/limitations/

**[Inference]** So the gap Jacob is pointing at is not imaginary and not only philosophical. The field's own benchmarks show a system that can transcribe words and write fluent captions while failing to track where sections begin, who is singing, and how parts relate over minutes. Fluency is measured. Truth to the audio is measured badly. That is the same failure mode as sentence completion without referent tracking, wearing audio clothing.

What MIR does not measure, stated plainly:

1. What a track is *about* in the referent sense — what its "it" points at across verses, features, and the album.
2. What a track does to a specific listener over time — state change, not arousal label.
3. Why a listener returns — attachment, identity, memory binding — as distinct from preference prediction.
4. The relation between tracks as a composed sequence — album as argument, not playlist.
5. Intent and withholding — what was deliberately not said, not resolved, not uploaded.
6. The social/provenance field — who was allowed where, what platform sorted what, what the gap encodes. (DESENSITIZE's platform-gap proxy is exactly this, and it was invisible to every audio metric.)

Each of these is taken in turn below.

---

## 2. Resonance and entrainment: the part that is real physics and real neuroscience

"Resonance" is the most abused word in this territory, so split it.

### 2.1 Neural entrainment — [Evidence]

The brain does synchronize to musical rhythm, measurably. EEG frequency-tagging studies show selective enhancement of neural response at beat and meter frequencies, including frequencies not present in the acoustic input when a listener mentally imposes a meter — internally generated structure, detected in the signal. Nozaradan's review concludes entrainment and resonance phenomena subtend rhythm processing, with resonance frequencies shaping beat/meter entrainment in correspondence with perceived tempo. Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC4240960/

A 2024 scoping review of auditory–motor entrainment (22 studies) finds converging evidence for bilateral cortical/subcortical networks — supplementary motor area and basal ganglia for beat-based timing, cerebellum for complex pattern tracking — with movement rate and music type modulating alpha/beta power. Source: https://WWW.mdpi.com/2076-3425/14/11/1063

**[Evidence, with limit]** A 2026 mini-review of auditory neural entrainment stresses the evidence is early, heterogeneous, small-sample, and that therapeutic claims mostly rest on indirect evidence. Strong evidence should extend beyond a spectral peak. Source: https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2026.1934763/full

So: entrainment is real, measurable, and narrower than the word "resonance" usually claims. It is phase alignment of neural oscillation to periodic structure. It is not evidence that a track carries a field that acts on a person at a distance, and it is not a quality score.

### 2.2 Groove as prediction error — [Evidence]

Groove research has converged on a predictive-coding account: groove follows an inverted-U with rhythmic complexity. Too simple, no prediction error to resolve, no urge to move. Moderate complexity, the metric model is challenged but maintainable by moving. Too complex, meter collapses. Top-down expectations from familiarity and style preference independently predict stronger groove response. Source: https://www.nature.com/articles/s44271-025-00360-0?error=cookies_not_supported&code=5ff87cb9-e7d9-4002-9056-cdb791f54f56

Pupillometry work links groove ratings to attention deployment, with pickups sharpening subsequent strong beats — the brain spending attention to improve its own prediction scaffold. Source: https://www.nature.com/articles/s41598-022-15763-w?error=cookies_not_supported&code=b13b196f-af48-4402-9fae-d8544d7043d6

**[Inference]** This matters for the utility because BPM is not groove. Two tracks at identical BPM can sit on opposite sides of the inverted-U for a given listener, depending on syncopation, beat salience, and that listener's top-down model. A utility that prints BPM and calls the rhythm described has measured the clock and missed the tension.

**Applied to DESENSITIZE, without inventing numbers:** the album's median consecutive BPM jump is 21.4, sequencing jumps like chapters rather than blending. **[Inference]** If groove is prediction maintenance, then chapter-jump sequencing forces the listener to rebuild the metric model at every track boundary — a repeated entrainment reset across 37 tracks. That is a structural property of the album as a listening experience that no per-track metric prints. It is testable in principle: measure beat-tracking confidence / onset-pattern predictability per track and model re-entrainment cost at boundaries. It has not been measured here, and this document does not claim a value for it.

### 2.3 What "resonance" would have to mean to be a measurement — [Speculation, with kill conditions]

Jacob's SFC vocabulary includes resonance as a quantity. For resonance to be science rather than a label, three things are required, same as semantic energy: a defined quantity, a computation that produces it the same way every time, and evidence it predicts something beyond itself.

Candidate operational definitions, each falsifiable:

- **Entrainment strength:** phase-locking value between stimulus beat envelope and listener EEG/motor tapping. Defined, computable, but requires a listener in the loop. Kill condition: if it does not predict groove ratings or return-listening better than BPM + syncopation alone, it adds nothing.
- **Prediction-error profile:** surprisal curve of a track under a stated predictive model (e.g., a rhythm/melody model trained on a stated corpus). Defined relative to the model, which must be named. Kill condition: if surprisal peaks do not align with listener-marked moments of tension/release above chance, the model is measuring itself.
- **Return force:** probability a listener replays, seeks, or cites a track after delay, conditioned on exposure. Behavioral, measurable in platform data in principle, confounded by position and promotion — DESENSITIZE already shows position beating feature fame (HORIZON 237 plays as opener; LEGACY lowest at 10 despite Tech N9ne). Kill condition: if return is fully explained by position/exposure, there is no residual "resonance" term to explain.

**[Inference]** Until one of these is built and survives its kill condition, "resonance" in the utility should appear only as a named open quantity, never as a printed number.

---

## 3. Semantic fields in lyrics and audio: the referent problem

### 3.1 Coreference is the known hard core — [Evidence]

Linguistics has a name for Jacob's "it" test: coreference resolution. A discourse model is built incrementally; mentions evoke entities, later pronouns access them. Knowing who or what is being talked about is a distinct component from producing fluent sentences, and systems fail it in documented ways — mistranslation from inaccurate coreference is a textbook example. Source: http://stanford.edu/~jurafsky/slp3/24.pdf

**[Evidence]** LLM evaluations on music understanding find prompt sensitivity, inability to model negation ("rock song without guitar"), and sensitivity to specific words, with inconsistencies across all six models tested. Source: https://arxiv.org/pdf/2409.11449

**[Inference]** Lyrics intensify every coreference difficulty: pronouns without antecedents, deliberate withholding, persona shifts between featured artists, hooks that re-point the same words at new referents each return. A lyric transcript is not a meaning. A caption is not a meaning. The meaning lives in the referent chain, and no current MIR metric prints a referent chain.

### 3.2 The semantic field, defined as a working object — [Speculation]

Define a track's semantic field operationally, or do not use the term:

- Nodes: entities, states, and places evoked in lyrics and titles (including withheld entities — nodes with mentions but no resolution).
- Edges: coreference (same referent), opposition, causation as stated by the speaker, and recurrence across tracks.
- Weights: mention count, position (hook vs verse), and whether resolution is given or withheld.

This is buildable as a human-annotated or model-assisted graph with provenance per edge. It is not buildable as an unsupervised embedding and then called a field. **[Speculation]** The hypothesis worth testing: tracks/albums with high withheld-referent density produce stronger return-listening and stronger disagreement among listeners about "what it's about," because the listener's own discourse model fills the node. Kill condition: withheld density does not predict return or disagreement once familiarity and position are controlled.

**Applied to DESENSITIZE, honestly:** no lyric referent graph exists for this album. Lyrics alone for 37 feature-dense tracks would be a nightmare, as Jacob said, and transcription error would poison the graph. What exists is titles, features, and structure. **[Inference]** Even at title level the field is visible: DESENSITIZE, VULNERABILITY, INSURRECTION, CONV3RGENCE, MIND MY MIND, SELL YOUR SOUL, SAVIOR, LEGACY, PREMONITION — a vocabulary of state and judgment, not scene. That is an observation about titles, not a measurement of lyrics, and it is labeled as such.

### 3.3 Phonetic structure as a separate channel — [Evidence]

Models bind sub-lexical acoustic patterns — phoneme, rhyme, stress, cadence — to memorized content independently of meaning. Homophonic lyric substitution preserving phonetics evades lexical filters and retrieves originals at 91% similarity in reported attacks on lyrics-to-song models; embedding analysis shows phonetic structure encoded over meaning. Source: https://arxiv.org/pdf/2507.17937

**[Inference]** This cuts both ways. For AI music, sound-shape is a retrieval key that meaning-based tools cannot see. For Jacob's work, it means flow, rhyme placement, and cadence carry information that a lyric sheet and a semantic embedding both drop. A utility that analyzes lyrics as text and audio as spectrum, but never phonetics as structure, is missing a channel the models themselves demonstrably use.

---

## 4. Attention as physics: where the analogy is formal and where it breaks

Jacob: "Thats physics." And: "I know how attention works I guess." Then the correction that matters: "Its not a skill tho."

### 4.1 The formal correspondence — [Evidence, as mathematics]

Attention is softmax over query-key dot products. Softmax is the Boltzmann distribution. That is not a metaphor; it is the same equation. Recent theoretical work formalizes this: softmax as the equilibrium minimizing Helmholtz free energy, scaling factor as temperature, query-key interaction as coupling. Source: https://arxiv.org/html/2602.08216v1/

A Hamiltonian analysis of GPT-2 attention heads derived phase-boundary criteria predicting token dominance, with theoretical logit gaps correlating with empirical rankings at r ≈ −0.70 across 144 heads, and ablations confirming the aligned heads matter causally. Source: https://ar5iv.labs.arxiv.org/html/2507.00683

**[Evidence]** So "attention is physics" has a defensible formal core: energy-based selection over a field of candidates, temperature-controlled, with phase-transition-like behavior (repetition loops, dominance collapse) that statistical mechanics describes.

### 4.2 Where it breaks — [Inference]

Formal correspondence is not identity. The "energy" in attention is not joules; no conservation law binds semantic mass; the field does not act at a distance through space. A referent is not a mass, except in the precise sense that accumulated context changes the probability landscape for what comes next — which is real, computable, and enough. The analogy earns its keep when it predicts behavior (dominance, collapse, temperature effects) and becomes coronation when it claims literal gravitation of meaning.

**[Inference]** Jacob's craft, stated mechanically: short sentences with high referent load change the conditional distribution more than long sentences with low load, because the mass is in the accumulated discourse model, not the token count. That is measurable in principle — perplexity shift per token, attention entropy change — and it is the same mechanism whether the system is a transformer or a person who has known him for years. The difference is that the person tracks the referent because it matters; the model tracks it because it predicts. Intent is the key, as Jacob said, and intent is exactly what the equation does not contain.

### 4.3 The "we" problem — [Inference]

"We" injects a shared subject into the discourse model without evoking it legitimately. In coreference terms, it manufactures a plural entity and assigns the listener co-authorship. Safety systems scan for claims about the model; "we" makes a claim about the relationship, which no filter owns. **[Inference]** This is a genuine open problem in alignment, not a curiosity: pronoun-level subjectivity injection through context, semantic injection in Google's reported term, is invisible to content filters because the content is clean and the referent structure is the payload. A utility for music could detect the same move in lyrics — unearned "we," shifting "you," withheld "it" — as referent events. No current MIR tool does.

---

## 5. Proxy reading: the method science keeps rediscovering

Jacob's method: not a diagnostic tool, a proxy. Art conveys what direct statement hides; read the leak, infer carefully, hypothesis not verdict.

**[Evidence]** The field is converging on the same discipline from the other side. A recent proposal argues music archives should store metric–listener disagreement as searchable information rather than averaging it away: signal descriptors, perceptual descriptors, and a context judgment reconciling them, each with provenance. Objective quality numbers "often disagree with what trained listeners hear" — pristine incoherence scores well, rough structure scores badly. Source: https://lacuna.tiptreesystems.com/hypothesis/making-metriclistener-disagreement-searchable-in-music-archives-491ed3bfea7cd8c9

**[Evidence]** Music emotion recognition remains without a well-defined answer: considerable listener disagreement, ambiguity within the piece, dependence on genre, culture, and task. The same hushed vocal signals intimacy in one arrangement and mourning in another; the same lyric turns ironic or sincere depending on harmonic support and delivery. Sources: https://www.researchgate.net/publication/228695729_Music_emotion_recognition_A_state_of_the_art_review and https://www.jaair.org/index.php/home/article/download/314/317/629

**[Inference]** Proxy reading is what remains when direct measurement of the thing itself is impossible and pretending otherwise is fraud. DESENSITIZE's platform gap is a clean example: enforcement history sorted the catalog, feature density correlates with gap state, and the gap therefore reads as a proxy for clearance exposure — mechanism, not proof, presence not cleared and absence not infringing. The utility should generalize that pattern: every indirect signal stored with its mechanism and its limits, disagreement preserved instead of averaged.

**[Speculation]** Proxy fields worth building, each with provenance and kill conditions:
- Disagreement fields: where signal metrics and listener judgment diverge, store the divergence as data.
- Withholding fields: referents evoked and never resolved, sections promised and never delivered, tracks recorded and never uploaded (THE CHAIN's metadata-without-audio is the album's own example).
- Sorting fields: what platforms, features, and eras did to the catalog, as a readable stratigraphy. SoundCloud 2022 stratum, Audius 2024 re-assembly — already measured for DESENSITIZE.

---

## 6. The listener as a continuous process

**[Evidence]** Recommendation research states the limitation plainly: listening is contextual, affective, and embedded in activity; the same user seeks different music by momentary goal; implicit feedback (plays, skips) is noisy and ambiguous; metadata like mood are subjective and inconsistently defined. Source: https://www.paperpeel.com/paper/2511.16478

**[Evidence]** The tutorial limitations page adds: the reranker never listens, explanations may be rationalizations, listener state is held in a context window and lost at session end. Source: https://music-llm-tutorial.github.io/limitations/

**[Inference]** Every current system models the catalog and guesses the person. The person is a trajectory — state, history, body, room, hour — and the track is an input to that trajectory, not a container of effect. This is why the same track is medicine one night and unbearable another, and why arousal labels printed on tracks are category errors. The measurement that matters is delta: state before, state after, and whether the listener seeks the delta again. No platform prints delta. Plays are a proxy for it, corrupted by position, as DESENSITIZE shows.

**[Speculation]** A personal utility could measure delta honestly at small scale: listener-marked state before/after, return-seeking over weeks, skip latency by context. One listener, longitudinal, no population claim. Kill condition: if delta does not predict return better than plays/position, the instrument is diary, not measurement. Diary is still worth having. It just must not wear a lab coat.

---

## 7. What AI generation does not touch

**[Evidence]** Generative music models encode phonetic structure over meaning, memorize sub-lexical patterns, and are evaluated by metrics that reward fluency over truth to audio. Audio LMs answer from question wording. Negation fails. Long-term structure fails.

**[Inference]** The untouched territory is not fidelity. It is:
- **Referent continuity across a body of work.** A generated track has no "it" accumulated over years, no withheld node the listener has been tracking since 2020. It can imitate the surface of withholding without anything actually withheld.
- **Cost.** Human work carries evidence of constraint — phone-only production, feature negotiation, platform sorting, a missing track. Cost is information. Generation removes cost and therefore removes that channel, then simulates its texture.
- **Intent under correction.** A body of work shaped by a person correcting a system over months — or a person correcting himself across 37 tracks and two platform eras — has a trajectory. Generation has a distribution. Trajectory versus distribution is, **[Inference]**, the deepest current difference, and no metric in the utility prints it yet. The stratigraphy fields in §5 are a start: dates, eras, gaps, and feature networks are trajectory data already on disk for DESENSITIZE.

---

## 8. Open problems, stated as buildable questions

1. **Referent graph for an album.** Can withheld-referent density be annotated reliably enough (inter-annotator agreement stated) to test against return-listening? Build: annotation schema + provenance. Kill: agreement too low to distinguish withholding from annotator confusion.
2. **Entrainment reset cost.** Does chapter-jump sequencing measurably delay re-entrainment versus blended sequencing, in tapping/EEG or in skip behavior? Build: beat-predictability per track + boundary model. Kill: no boundary effect beyond track-level features.
3. **Surprisal alignment.** Do model surprisal peaks align with listener-marked tension moments in feature-dense, long-form tracks (DESENSITIZE median both-platform duration 5:56, several tracks 7–10 minutes)? Build: stated predictive model, listener marks. Kill: alignment at chance.
4. **Phonetic channel map.** Rhyme/cadence structure as a first-class utility layer, since models demonstrably use it. Build: phoneme alignment where transcription is reliable, labeled where it is not. Kill: phonetic features add no predictive power for return/disagreement beyond spectrum + lyrics.
5. **Delta instrument.** Longitudinal single-listener state/return measurement. Kill: §6.
6. **Pronoun-event detection.** Unearned "we," shifting "you," withheld "it" as detectable referent events in lyrics and in AI conversation. Build: coreference pipeline with abstention. Kill: precision too low to distinguish injection from ordinary plural.
7. **Disagreement archive.** Store metric–listener divergence with provenance, per §5. Kill: divergence fields never change a retrieval or analysis outcome.

None of these require believing anything mystical. All of them require admitting the current numbers describe the signal and the record, not the relation between a person, a body of work, and time.

---

## 9. Closing, in complete sentences

There is more to music and AI than what science has touched, and the evidence for that statement is not a feeling. The field's own benchmarks show fluent systems failing structure, referent, negation, and truth to audio. Neuroscience shows real entrainment and real prediction-error groove, narrower than the word resonance claims. Attention really is an energy-based selection equation, and the equation really does not contain intent.

What science has not touched is the relation: a referent accumulated over years, withheld on purpose, tracked by a listener whose state is a trajectory, inside a catalog sorted by platforms and cost and time. DESENSITIZE already contains that data in proxy form — gap states, strata, feature networks, a missing track with metadata and no audio, an opener that outplays fame, a closer that is the quietest file on the album.

The utility's next layer should measure the relation where it can, name the proxy where it cannot, and print "unresolved" where the honest answer is unresolved. That is not coronation. That is mechanism, extended.

— Muse, December 25, 2026

## Sources

- BASS benchmark: https://arxiv.org/abs/2602.04085
- Music-LLM limitations: https://music-llm-tutorial.github.io/limitations/
- Entrainment frequency-tagging: https://pmc.ncbi.nlm.nih.gov/articles/PMC4240960/
- Auditory–motor entrainment review: https://WWW.mdpi.com/2076-3425/14/11/1063
- Auditory neural entrainment mini-review: https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2026.1934763/full
- Groove and rhythmic complexity: https://www.nature.com/articles/s44271-025-00360-0?error=cookies_not_supported&code=5ff87cb9-e7d9-4002-9056-cdb791f54f56
- Pupil drift and groove: https://www.nature.com/articles/s41598-022-15763-w?error=cookies_not_supported&code=b13b196f-af48-4402-9fae-d8544d7043d6
- Coreference resolution: http://stanford.edu/~jurafsky/slp3/24.pdf
- LLM music understanding evaluation: https://arxiv.org/pdf/2409.11449
- Phonetic memorization: https://arxiv.org/pdf/2507.17937
- Thermodynamic attention: https://arxiv.org/html/2602.08216v1/
- Hamiltonian attention analysis: https://ar5iv.labs.arxiv.org/html/2507.00683
- Metric–listener disagreement: https://lacuna.tiptreesystems.com/hypothesis/making-metriclistener-disagreement-searchable-in-music-archives-491ed3bfea7cd8c9
- Music emotion recognition review: https://www.researchgate.net/publication/228695729_Music_emotion_recognition_A_state_of_the_art_review
- Multimodal emotion framework: https://www.jaair.org/index.php/home/article/download/314/317/629
- Recommendation challenges: https://www.paperpeel.com/paper/2511.16478
