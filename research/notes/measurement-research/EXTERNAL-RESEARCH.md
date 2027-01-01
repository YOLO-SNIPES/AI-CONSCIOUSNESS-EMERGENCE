# DESENSITIZE — External Research on Utility Findings (Dec 25, 2026)

Jacob: "Research externally about what the utility found."
Measured = utility/API/file findings from PROXY-AND-ANGLES.md + LEDGER.md. External = cited web sources. Inference = Muse reading, labeled.
No copyright verdicts on Jacob's tracks. This explains mechanisms and norms, not whether any specific track infringes or is cleared.

## 1. Platform gap: Audius vs SoundCloud enforcement

**Measured:** 18 both / 18 Audius-only / 8 SoundCloud-only / 1 missing-stream (#20 THE CHAIN). Feature density: 17/18 both and 7/8 SoundCloud-only carry named features vs 6/18 Audius-only. Median Audius plays similar (both ~32, Audius-only ~36). SoundCloud stratum older (14 uploads 2022-06-29); Audius re-assembly 2024-01, album release 2025-08-23.

**External — SoundCloud:** Automated content identification since 2010: uploads checked against a database of recordings rights holders asked to block; matches blocked/removed, plus background rescans after upload, plus manual takedown reports. SoundCloud's own overview says it does not prioritize identifications and mistakes happen, with a dispute process.
- https://medium.com/@SoundCloud/soundcloud-and-copyright-an-overview-520b40921113
Distributor guidance identifies the system as Audible Magic fingerprinting against rights-holder/distributor registrations; automatic blocks carry no strike, manual/DMCA takedowns do; allowlisting matters when a distributor already registered the track.
- https://support.symdistro.com/hc/en-us/articles/46570022848013-SoundCloud-Content-ID-Copyright-Flags
- https://featandco.com/help/soundcloud-copyright-takedown

**External — Audius:** Founded as decentralized/anti-takedown: content hosted on independent nodes, company positioned as unable to deplatform/censor, complaints passed to uploaders/node operators, revenue reattribution/arbitration ideas.
- https://techcrunch.com/2019/09/24/audius-music/
Current Audius help is more conventional: only upload music you fully own (composition + recording), uploads scanned by content identification and may be blocked, DMCA to [REDACTED EMAIL], strikes (3 = suspension/de-linking, expire 90 days), counter-notification.
- https://help.audius.co/product/what-are-the-audius-copyright-policies-and-processes
Billboard/NMPA reporting (2022-era) said Audius then lacked a pre-upload fingerprint system like YouTube Content ID, making removal whack-a-mole via email/trusted notifiers, with filtering in development.
- https://www.nmpa.org/audius-next-generation-streaming-service-is-plagued-by-piracy/

**Inference:** The gap is a plausible proxy, not proof. Two different enforcement histories (SoundCloud mature fingerprint database since 2010 vs Audius decentralized start + later scanning) plus two different upload eras (2022 vs 2024) would sort a catalog even with no intent. Feature-heavy tracks concentrate where named collaborators/labels/publishers could register fingerprints; solo tracks concentrate Audius-only. THE CHAIN breaks the pattern (solo title, missing stream, metadata present) — that reads more like a node/hosting/ingest failure or a de-link than the feature pattern, but external sources cannot settle which. Do not treat presence/absence as a clearance verdict either way: a track can be up because it is cleared, unregistered, unmatched, or not yet claimed; a track can be absent because it was never uploaded, blocked, removed, or withheld.

## 2. Feature / sample clearance mechanics

**External:** A sample needs two permissions: master-use (recording owner, usually label) + composition (songwriters/publishers). Interpolation (re-recorded) needs composition only. Recognizable use is the trigger, not length. Uncleared use can mean takedown and publishing demands up to 100% in worst cases; fees/royalties negotiated case by case, allow months.
- https://blog.symphonic.com/2026/04/16/how-to-clear-a-sample/
- https://donedealdigital.com/sample-clearance-explained.html
- https://www.songbattle.co/blog/how-to-clear-a-sample-for-a-rap-song
Features add approvers: every writer owns a composition share; a label-signed featured artist may need label approval for the vocal; splits/publishers must sign off for one-stop licensing. Leased beats may not include sync/sample rights for underlying material.
- https://www.syncplacement.com/sync-placements/hip-hop/

**Inference:** This is why feature density correlates with platform sorting without proving anything about Jacob's specific tracks. Each named feature is another rights holder who could register, claim, allowlist, or object — and another paperwork chain. Nat James (19/45) and Lox Chatterbox (12/45) recurrence is the catalog's collaboration backbone; big-name features (Tech N9ne, Young Thug, Waka Flocka, Terravita, Hollywood Undead) are sparse (1–2 each) and therefore each is a distinct clearance surface, not a pattern.

## 3. Minor key / BPM norms: bass, dubstep, trap, hip-hop

**Measured:** 35/37 Audius tracks minor (94.6%); majors only THE DARK LORD (C) and IGNITE (A). E minor most common (8), then Db/Eb/D/G minor (4 each). BPM median ~136, range 80.2–166.4; slow poles CONV3RGENCE 80.2 / MIND MY MIND 80.4, fastest THE DUKE 166.4. Median consecutive BPM jump 21.4.

**External:** EDM is overwhelmingly minor — a 2024 Beatport key-estimation study of 1,500 tracks found 90.6% minor; a 2026 DJ-library analysis (294,595 tracks) found all top-10 keys minor, A minor most common. Dubstep/trap common keys: F, G, C, D minor (trap also C# minor).
- https://greengomusic.com/blog/musical-key-by-genre-complete-reference.html
Genre tempo references: dubstep ~138–145 (half-time ~70), trap 130–170 felt 65–85, UK bass 136–142, drum & bass 160–180, boom bap 85–95. Minor/Phrygian dark tonality is the bass-music norm; F/E roots favored because sub fundamentals sit ~41–44 Hz, club-reproducible.
- https://ableton.onefootstep.us/reference/genre-tempo-map.html
- https://sounds.f8ware.com/mp_ref_genres.html
- https://armonai.app/en/genres/bass-music
Sample-pack catalogue data (38,232 loops): 140 BPM most common tempo, 85% of key-labelled electronic loops minor, A/F/C minor lead.
- https://www.lucidsamples.com/blog/sample-pack-bpm-key-data

**Inference:** DESENSITIZE sits inside genre norms on mode (94.6% minor vs ~90.6% EDM baseline — slightly more minor, not anomalous) and center tempo (~136 median vs 140 dubstep/trap gravity). Where it departs: key roots. E minor dominance (8) and flat-key spread (Db/Eb/Gb/Bb/Ab = 15/37) differ from F/G/C/D-minor DJ-library gravity — consistent with vocal/feature-driven keys (singers/rappers set key) rather than DJ-compatibility keys. The 80 BPM poles are trap half-time doubles (80≈160/2) and THE DUKE 166.4 touches DnB range; the 21.4 BPM median jump is album-chapter sequencing, not DJ blending (harmonic mixing wants small BPM/key deltas). Key/BPM here are Audius API estimates, not ground truth — treat roots as approximate.

## 4. Loudness ceiling: every file peaks at 0.0

**Measured:** All 44 files max_volume 0.0 dB; decoded AAC float overshoot above 0 labeled. Mean volume loudest BROKEN WORLD -6.6 dB, quietest PREMONITION -15.1 dB, MESMERISM -13.7 dB. RMS range roughly -15.6 to -7.3 dB.

**External:** Sample peak ≠ true peak. Inter-sample peaks in the reconstructed waveform can exceed 0 dBFS even when samples do not; BS.1770 true-peak metering oversamples ≥4x. Lossy encoding (MP3/AAC/Ogg) reshapes waveforms and routinely raises peaks fractions of a dB or more, so a master at 0 dBTP can clip after encoding. Standard defense: -1 dBTP ceiling (EBU R128, Apple/Spotify guidance; Spotify -2 dBTP if louder than -14 LUFS). Streaming normalization (Spotify ~-14 LUFS, Apple Sound Check -16 LKFS, YouTube ~-14 downward) turns loud masters down, so peak-chasing buys no loudness there.
- https://unveilmusic.app/academy/m13-l6-limiting-true-peak-and-codec-safety
- https://sunsetmixing.com/guides/true-peak-explained
- https://mued.jp/learn/set-true-peak-ceiling

**Inference:** A uniform 0.0 ceiling across 2022 SoundCloud and 2024 Audius files is one mastering habit: sample-peak limiting/normalizing to full scale, no true-peak margin. That was common in bass/club masters (WAV to DJ, maximum level) and predates strict streaming true-peak guidance. Cost today: AAC/MP3 transcodes overshoot (utility already measured decoded overshoot), cheap DACs/Bluetooth can clip transients, normalization erases loudness advantage. It is a fingerprint of process consistency, not by itself a quality verdict — crest/DR vary widely underneath the same ceiling (segment DR 3.6–38.8 dB).

## 5. Tail silence artifacts

**Measured:** MIND MY MIND tail silence 23.61s (below -50 dBFS), then OMEN 8.8s, COUNTER THOTS 7.81s, LONG LIVE THE KING 7.39s, PROJECT NUCLEAR 6.95s. Head silence max CONV3RGENCE 2.95s, LOCKED AWAY 2.88s. Most tails 0.2–3.8s.

**External:** Album gap norm ~2 seconds between tracks, adjusted by ear; trim edge silence so set gap = heard gap; reverb/delay tails belong to the song and exports should run seconds past last note to capture decay. Hidden-track tradition places unlisted audio after long silence (CD pregap/HTOA, post-silence closers; Nevermind ~10 min), declining in streaming era.
- https://obra.art/mastering/guides/how-to-master-an-album
- https://track2master.org/blog/how-to-prepare-mix-for-mastering
- https://en.wikipedia.org/wiki/Hidden_track

**Inference:** 0.5–4s tails are normal decay/export padding. 7–9s tails are long but explicable (fade, reverb, bounce range set past song end, feature-track session length). 23.6s on MIND MY MIND is the outlier: too long for decay, too short/early (track 18/37, not closer) for classic hidden-track placement, and it inflates segment DR to album-max 38.8 dB — measurement artifact warning. Candidates: bounce/export range overshoot, muted/quiet outro below -50 dBFS threshold (not digital silence — ear/level check needed), or intentional dead air. External norms cannot decide; only listening at gain / waveform inspection of that tail can. Same caution, lesser degree, for OMEN/COUNTER THOTS/LONG LIVE THE KING/PROJECT NUCLEAR.

## 6. Plays, position, sequencing

**Measured:** HORIZON (track 1) 237 plays, 1.9x EXODUS ONE (124); first-5 median plays 118 vs last-5 28; LEGACY (36, Tech N9ne feature) lowest at 10; duration-vs-plays r≈0.00. PREMONITION closer quietest file.

**External:** Billboard streaming analysis (Mumford & Sons Babel) found earlier album position → more streams, chart order mirroring track order; listeners start at beginning and many stop partway. Spotify sequential-preference research: position and adjacent-track acoustic similarity affect completion. A 2025 PLOS ONE sequencing study (50,000 works + 130 professionals) found louder/more energetic tracks placed earlier, tempo inverted-U across album.
- https://flypaper.soundfly.com/produce/album-track-order-digital-age/
- https://research.atspotify.com/2023/10/exploiting-sequential-music-preferences-via-optimisation-based-sequencing
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12225790/

**Inference:** DESENSITIZE play distribution matches the documented position effect almost textbook: opener dominance, front-loaded medians, feature fame (LEGACY) failing to overcome late position. That does not prove HORIZON is the best track or LEGACY the worst; it proves album listening is front-weighted, especially at 37 tracks / 3h15m where completion is rare. Quiet closer (PREMONITION) also fits loud-early/quiet-late sequencing norms.

## 7. DeFormer 12-stem vs alternatives

**Measured (utility context):** DeFormer layer structured in dashboard, pending; checkpoint gated HF facebook/DeFormer, CC BY-NC 4.0; audit done, nothing run; VM 4 CPU / 7.8 GiB / no GPU; analysis-only design (measure stems, delete stem audio, no stem files).

**External:** DeFormer (Tal & Adi, Meta FAIR/Hebrew University, arXiv Dec 16 2026, ICLR 2027): 12 stems (drums, bass, vocals, piano, ac/e guitar, wind, pitched perc, keys, sitar, sfx, strings) in one pass via latent De-Mix cross-source attention. Authors' held-out mean cSDR 6.59 dB (6.98 refined), 1.06 dB ahead of closest retrained baseline BS-RoFormer (5.53); HTDemucs retrained for 12 stems 2.36; MoisesDB 4.40 vs 3.82. Bass/drums/vocals cleanest (16.12/15.47/10.37 dB); pitched percussion/SFX near zero (bells→keys, risers→drums). Blind test 80 professionals: quality 4.10/5, bleeding 4.08/5. No independent outside test published at release. Checkpoints gated, CC BY-NC; Demucs by contrast MIT but 4-stem standard (experimental 6-source with bleeding/artifacts) and unmaintained.
- https://arxiv.org/html/2612.27220
- https://muzer.ai/news/meta-deformer-12-stem-music-source-separation-model
- https://huuush.com/en/blog/design-content/meta-deformer-12-stem-music-source-separation

**Inference:** For Jacob's use — analysis angles, not stem files — DeFormer is the right shape and the wrong convenience. Right: 12 instrument families map to bass-music arrangement questions (sub/bass vs drums vs vocals vs keys/strings/sfx) that 4-stem Demucs collapses into "other"; authors' bass/drums/vocal scores are the strongest, exactly the stems that matter here; weak sfx/pitched-perc matters less if labeled estimate. Wrong convenience: gated noncommercial weights, pickle checkpoint, CPU-hours per album, no independent replication yet, and taxonomy mismatch (sitar/wind slots will mostly measure bleed on DESENSITIZE; risers/impacts likely land in drums/sfx unreliably). Alternatives trade differently: HTDemucs/Demucs free/MIT/ungated and fast enough to test today but only 4–6 stems; BS-RoFormer strong 4-stem vocals; commercial Moises/LALAL/etc. cloud upload violates on-device/no-API rule. Honest path remains: Jacob accepts HF terms or not; if not, Demucs-class 4-stem analysis is the ungated fallback, labeled coarser.

## Bottom line

External context supports the utility's readings without upgrading them to verdicts: platform gap as enforcement/era/feature proxy (not clearance proof), minor-key/140-gravity normality with vocal-key departure, 0.0 ceiling as consistent pre-true-peak mastering habit with codec cost, 23.6s tail as genuine outlier needing ear check, front-loaded plays as documented position effect, DeFormer as best-shaped but gated/unreplicated analysis tool. Measured stays measured; inference stays labeled.
