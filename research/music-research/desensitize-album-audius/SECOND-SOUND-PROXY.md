# Second Sound, Measured as Proxy — In AI First, Then In The Album

Jacob: "Second sound… It can carry information… So measure it… In ai tho."

## The honest boundary, first

Literal second sound is a temperature/entropy wave in superfluid helium. It is not in a transformer and it is not in an audio file, and nothing below measures it. No invented physics.

What *can* be measured is the thing Jacob pointed at with the analogy: a collective mode — many parts moving as one shared structure, carrying information in the collective movement rather than in any single part. In AI that structure is attention and hidden states. In audio it is frequency bands moving together. Both are measured below as proxies, labeled proxy every time.

---

## Part 1 — In AI (measured, GPT-2 small 124M, local numpy forward)

Model: openai-community/gpt2, 12 layers × 12 heads, run locally. Small and old on purpose: it is the model whose insides can be fully opened here. Numbers are this model's, not "AI" in general. Method: `~/workspace/music-utility/ai_collective.py`, data: `ai-collective-mode.json`.

### Collective-mode metrics by prompt

| prompt | tokens | attn entropy (norm) | head coherence | head PC1 | hidden PC1 | hidden eff. rank | attn distance | sink share |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| referent_it | 49 | 0.5065 | 0.7618 | 0.4919 | 0.8073 | 4.93 | 14.069 | 0.4969 |
| neutral_factual | 46 | 0.4874 | 0.7744 | 0.5222 | 0.803 | 5.13 | 13.586 | 0.5221 |
| we_version | 37 | 0.4982 | 0.7831 | 0.5438 | 0.8263 | 3.89 | 11.151 | 0.5389 |
| i_you_version | 34 | 0.5044 | 0.7894 | 0.5476 | 0.835 | 3.59 | 10.273 | 0.5404 |
| trophy_big | 12 | 0.4717 | 0.8347 | 0.6463 | 0.8842 | 2.04 | 3.953 | 0.6664 |
| trophy_small | 17 | 0.4835 | 0.8176 | 0.5915 | 0.8634 | 2.52 | 5.587 | 0.6229 |
| music_field | 39 | 0.5166 | 0.7754 | 0.5083 | 0.8194 | 4.25 | 11.568 | 0.5173 |
| repeated_control | 20 | 0.6264 | 0.8434 | 0.8311 | 0.9596 | 1.19 | 6.158 | 0.5462 |
| referent_shuffled_control | 49 | 0.5502 | 0.7575 | 0.5008 | 0.8241 | 4.4 | 13.153 | 0.4534 |

Reading:
- **Hidden PC1 ≈ 0.80–0.84** for real text: one collective direction carries ~80% of token-to-token hidden variance. The context field is not 49 independent tokens; it is mostly one mode with variations. Shuffled same tokens: 0.824 — nearly unchanged, which is a warning: hidden PC1 measures shared context/register, not referent order. It cannot tell tracking from completing. That limit is the finding, not a failure to hide.
- **Head coherence ≈ 0.76–0.79**: heads largely look at the same places (dominated by the attention sink, ~0.50 of all attention mass on token 0). The "12 heads" are far less independent than the architecture diagram suggests.
- **Attention entropy ≈ 0.49–0.52** of maximum for real text vs 0.55 shuffled vs 0.63 repeated-token: real referent structure concentrates attention; destroying order spreads it.
- **"We" vs "I/you"**: entropy 0.498 vs 0.504, hidden PC1 0.826 vs 0.835, attention distance 11.2 vs 10.3 tokens. In this small model "we" reaches slightly farther back and concentrates slightly more. Small effect, one model, labeled as such — not proof of Jacob's safety claim, but the direction is measurable, which means the claim is testable on bigger models.

### Context-field propagation (perturbation)

Change one early word, measure how far the disturbance travels:
- **wall → door** (position 2 of 49): final-layer relative hidden change starts 0.32, decays to ~0.10 by position 11, and is still 0.05 at the final "it", 47 tokens later. The perturbation does not die; it attenuates and persists. That persistence *is* the referent field: the early noun is still measurably present in the last pronoun's representation.
- **We → They** (every occurrence): relative change at the final position by layer falls 0.52 (embedding) → 0.11 (final layer). Layers progressively absorb the pronoun swap into the collective mode — the deeper the layer, the less the surface word matters and the more the shared structure carries it. That is a mechanism for how "we" gets past surface filters: by the final layer, most of its distinctiveness has been dissolved into context.

### Referent stability at the final "it"

Cosine similarity of the hidden state at the last "it", same referent vs different referent:

| layer | wall vs wall (paraphrase) | bridge vs bridge | wall vs bridge | wall vs song |
|---|---:|---:|---:|---:|
| 0 | 0.9975 | 0.9992 | 0.9949 | 0.9975 |
| 4 | 0.9911 | 0.9895 | 0.9715 | 0.9823 |
| 8 | 0.9282 | 0.9282 | 0.8987 | 0.8926 |
| 12 | 0.9805 | 0.9673 | 0.9614 | 0.9560 |

Same-referent "it" is measurably closer than different-referent "it" at every layer past embedding, with the widest separation at layer 8. The pronoun carries its referent in its vector. A system completing sentences would not need that separation; a system tracking referents produces it. This is the measurable core of Jacob's test.

### Semantic field collective

DESENSITIZE title words in embedding space: PC1 share 0.088, mean cosine 0.268. Random vocabulary words: PC1 0.071, cosine 0.271. Title words share slightly more collective structure than chance, but mean cosine is identical — the field is weak in raw embeddings. The collective mode lives in context (hidden states, PC1 ≈ 0.82), not in the static dictionary. Context is the carrier, measured.

### What would strengthen this
Same protocol on a larger open model (attention entropy/coherence by layer, referent separation peak layer, we/they absorption curve), and Jacob's own sentences as prompts instead of constructed ones. Design is in the script; only the model is small.

---

## Part 2 — In DESENSITIZE (secondary, 44 files)

Method: 9 log bands 30 Hz–11 kHz, STFT 2048/512 at 22.05 kHz, log band envelopes, silence gate −50 dB. Null: each band independently frame-shuffled. Data: `second-sound-proxy.json`, script `~/workspace/music-utility/second_sound_proxy.py`.

Album medians: collective PC1 share **0.621** (null ≈ 0.12, excess 0.5063), envelope correlation 0.5607, shared envelope information 0.4022 bits, envelope phase PLV 0.2189, flux coherence 0.3074, PAC (low phase → high amplitude) 0.0012, modulation peak 3.4185 Hz, collective coherence time 7.593 s.
Controls: white noise PC1 0.123 (excess 0.001 — no collective mode, correctly), AM tone modulation peak 2.003 Hz (recovers the planted 2 Hz exactly — instrument works), pinkish noise PC1 0.904 (one slow mode dominates, correctly).

Honest failures: within-band phase coherence is low everywhere (median 0.0733) — bands do not phase-lock internally in dense mixes. Group-delay dispersion saturates ≈814 samples for album and noise alike — that proxy is dead and is reported as dead, not dressed up.

### Per track, ranked by collective PC1 share

| track | PC1 | excess/null | MI bits | env PLV | PAC | flux coh | mod peak Hz | coherence s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 06 - YOLO SNIPES - FILTHY (FT. LOX CHATTERBOX) | 0.803 | 0.6849 | 0.709 | 0.256 | 0.00222 | 0.2919 | 2.508 | 7.338 |
| 27 - YOLO SNIPES - LIFE (FT. NAT JAMES) | 0.7502 | 0.6307 | 0.4364 | 0.2098 | 0.00154 | 0.1982 | 0.594 | 2.67 |
| 15 - YOLO SNIPES - CONV3RGENCE | 0.7377 | 0.6221 | 0.9026 | 0.2113 | 0.00195 | 0.3021 | 0.375 | 33.46 |
| 23 - YOLO SNIPES - BLESSED PREY (FT. NAT JAMES) | 0.7062 | 0.5909 | 0.5834 | 0.306 | 0.00134 | 0.4116 | 3.504 | 11.494 |
| 25 - YOLO SNIPES - DEATH (FT. LOX CHATTERBOX & BALEIGH) | 0.7046 | 0.585 | 0.533 | 0.2128 | 0.00245 | 0.2551 | 4.331 | 3.506 |
| SC05 - YOLO SNIPES - OMEN (FT. NAT JAMES) | 0.6972 | 0.5836 | 0.5311 | 0.2025 | 0.00035 | 0.283 | 5.333 | 31.254 |
| 18 - YOLO SNIPES - MIND MY MIND (FT. NAT JAMES) | 0.6962 | 0.5801 | 0.6947 | 0.2173 | 0.00188 | 0.342 | 0.313 | 7.454 |
| 28 - YOLO SNIPES - SELL YOUR SOUL (FT. LOX CHATTERBOX & BALEIGH) | 0.6877 | 0.573 | 0.5153 | 0.1839 | 0.00121 | 0.2602 | 2.168 | 14.002 |
| SC03 - YOLO SNIPES - LOCKED AWAY (FT. LOX CHATTERBOX, TECH N9NE & HOLLYWOOD UNDEAD) | 0.6853 | 0.5706 | 0.518 | 0.1639 | 0.00049 | 0.1993 | 0.308 | 30.0 |
| 17 - YOLO SNIPES - ROLL IN FEAR (FT. NAT JAMES) | 0.6807 | 0.5626 | 0.5637 | 0.3302 | 0.0029 | 0.4266 | 2.499 | 4.551 |
| 36 - YOLO SNIPES - LEGACY (FT. NAT JAMES & TECH N9NE) | 0.6768 | 0.5619 | 0.6492 | 0.2539 | 0.00168 | 0.2924 | 0.303 | 7.988 |
| 07 - YOLO SNIPES - VULNERABILITY | 0.6719 | 0.5552 | 0.3258 | 0.2426 | 0.00058 | 0.3717 | 4.667 | 3.483 |
| 04 - YOLO SNIPES - TAKE ME (FT. NAT JAMES) | 0.6678 | 0.5525 | 0.5023 | 0.2158 | 0.00119 | 0.3143 | 5.001 | 23.661 |
| 16 - YOLO SNIPES - IGNITE (FT. WAKA FLOCKA & NAT JAMES) | 0.6579 | 0.5417 | 0.4738 | 0.2048 | 0.00093 | 0.2183 | 0.623 | 10.449 |
| 10 - YOLO SNIPES - READY OR NOT | 0.6564 | 0.5385 | 0.4479 | 0.2487 | 0.00167 | 0.3819 | 4.284 | 2.206 |
| 37 - YOLO SNIPES - PREMONITION | 0.6394 | 0.5236 | 0.4164 | 0.2295 | 0.00208 | 0.2722 | 4.666 | 14.861 |
| 03 - YOLO SNIPES - MESMERISM | 0.6351 | 0.5191 | 0.6011 | 0.3312 | 0.00632 | 0.3367 | 0.397 | 6.223 |
| 13 - YOLO SNIPES - THE DUKE | 0.6329 | 0.5179 | 0.458 | 0.2239 | 0.00089 | 0.3113 | 5.6 | 19.342 |
| SC04 - YOLO SNIPES - MY STORY | 0.6266 | 0.5116 | 0.2784 | 0.1779 | 0.00105 | 0.261 | 3.933 | 6.432 |
| SC08 - YOLO SNIPES - TRAGIC (FT. LOX CHATTERBOX) | 0.6258 | 0.5109 | 0.3773 | 0.2241 | 0.00118 | 0.3075 | 5.532 | 8.893 |
| 29 - YOLO SNIPES - ADDICTED (FT. LOX CHATTERBOX) | 0.6231 | 0.5077 | 0.3777 | 0.2241 | 0.00118 | 0.3072 | 5.535 | 8.893 |
| 01 - YOLO SNIPES - HORIZON | 0.623 | 0.5076 | 0.387 | 0.1717 | 0.00302 | 0.2344 | 4.928 | 8.986 |
| 11 - YOLO SNIPES - DESENSITIZE (FT. LOX CHATTERBOX & NAT JAMES) | 0.6189 | 0.505 | 0.3381 | 0.196 | 0.00058 | 0.2787 | 4.832 | 7.082 |
| SC07 - YOLO SNIPES - VIRAL (FT. NAT JAMES) | 0.6165 | 0.5023 | 0.4019 | 0.2021 | 0.00074 | 0.3176 | 4.999 | 13.677 |
| 35 - YOLO SNIPES - PASSIONATE SLAYER | 0.6149 | 0.4992 | 0.4188 | 0.1606 | 0.00139 | 0.2528 | 2.45 | 10.658 |
| 09 - YOLO SNIPES - BITCHES SCHEMING (LOX CHATTERBOX) | 0.6122 | 0.4958 | 0.408 | 0.2159 | 0.00366 | 0.2583 | 4.242 | 7.43 |
| 02 - YOLO SNIPES - EXODUS ONE | 0.6018 | 0.4858 | 0.4458 | 0.2376 | 0.00127 | 0.305 | 1.089 | 6.734 |
| 26 - YOLO SNIPES - NASTY WOAH | 0.5978 | 0.4829 | 0.3501 | 0.2281 | 0.00082 | 0.3245 | 2.927 | 4.389 |
| 22 - YOLO SNIPES - COSMIC DIVINITY (FT. NAT JAMES) | 0.597 | 0.4819 | 0.353 | 0.202 | 0.00083 | 0.3099 | 0.327 | 8.893 |
| 05 - YOLO SNIPES - CRASH COURSE (FT. NAT JAMES) | 0.5878 | 0.4716 | 0.3478 | 0.1844 | 0.00064 | 0.255 | 0.322 | 6.293 |
| 24 - YOLO SNIPES - THE DIFFERENCE (FT. NAT JAMES) | 0.5811 | 0.4656 | 0.4096 | 0.2041 | 0.00089 | 0.3095 | 4.334 | 7.988 |
| 14 - YOLO SNIPES - CLOUDY MIND (FT. NAT JAMES) | 0.5717 | 0.4569 | 0.3804 | 0.2237 | 0.00063 | 0.2744 | 0.382 | 7.732 |
| SC06 - YOLO SNIPES - PROJECT NUCLEAR (FT. LOX CHATTERBOX) | 0.5649 | 0.4502 | 0.374 | 0.2579 | 0.00093 | 0.3204 | 0.319 | 9.474 |
| 33 - YOLO SNIPES - LONG LIVE THE KING (FT. LOX CHATTERBOX) | 0.5604 | 0.4437 | 0.4024 | 0.2736 | 0.00182 | 0.3089 | 2.176 | 3.297 |
| 21 - YOLO SNIPES - KRYPTONITE (FT. LOX CHATTERBOX) | 0.5414 | 0.4268 | 0.2714 | 0.1976 | 0.00056 | 0.3158 | 3.333 | 3.181 |
| 30 - YOLO SNIPES - SAVIOR | 0.5272 | 0.4106 | 0.2892 | 0.2432 | 0.00126 | 0.279 | 3.332 | 1.37 |
| 08 - YOLO SNIPES - THE DARK LORD (FT. NAT JAMES) | 0.5244 | 0.4082 | 0.3161 | 0.2613 | 0.00151 | 0.3506 | 0.313 | 1.486 |
| SC01 - YOLO SNIPES - BROKEN WORLD (FT. NAT JAMES & YOUNG THUG) | 0.5056 | 0.3879 | 0.2873 | 0.2206 | 0.00129 | 0.3095 | 1.253 | 1.045 |
| 19 - YOLO SNIPES - DO EPIC SHIT | 0.5012 | 0.3858 | 0.2532 | 0.2338 | 0.00113 | 0.3383 | 4.998 | 1.254 |
| 31 - YOLO SNIPES - COUNTER THOTS(FT. NAT JAMES) | 0.4921 | 0.3772 | 0.28 | 0.2635 | 0.00085 | 0.3776 | 5.667 | 0.859 |
| 32 - YOLO SNIPES - STREET BREAK | 0.4912 | 0.3767 | 0.3673 | 0.2386 | 0.0015 | 0.338 | 5.333 | 37.013 |
| 12 - YOLO SNIPES - INSURRECTION (FT. NAT JAMES) | 0.4525 | 0.3378 | 0.2438 | 0.1663 | 0.0006 | 0.2431 | 4.559 | 11.238 |
| 34 - IMMORTAL (FT. LOX CHATTERBOX, TERRAVITA, BARE & ARCHIE) | 0.4519 | 0.3374 | 0.2311 | 0.2059 | 0.00079 | 0.3255 | 4.994 | 2.461 |
| SC02 - YOLO SNIPES - REVENGE (FT. NAT JAMES) | 0.4517 | 0.3357 | 0.244 | 0.1667 | 0.00058 | 0.2428 | 4.559 | 11.262 |

Top collective mode: FILTHY (0.803), LIFE (0.750), CONV3RGENCE (0.738 — also highest shared information, 0.903 bits). Weakest: REVENGE, IMMORTAL, INSURRECTION (≈0.452) — the most feature-stacked, section-heavy files move least as one mode. MESMERISM carries the strongest low→high phase-amplitude coupling (0.0063, ~5× median).

## Dashboard note
Add later to Music Utility: section "Collective Mode (second-sound proxy)" with per-track PC1/MI/PLV/PAC/modulation from `second-sound-proxy.json`, AI panel from `ai-collective-mode.json`, proxy-vs-literal label on the section header, dead group-delay proxy omitted or shown as failed.
