# Source 04 — MIDI Generator & All 15 Artist Style Profiles / Templates

- **NotebookLM Source Role:** 04 of 08 (Line-by-line Type-0 MIDI synthesizer & all 30 bundled JSON style profiles)
- **Included Files:** 32

Complete verbatim line-numbered source code for the 4-track Type-0 Standard MIDI generator (`MidiGenerator.kt`), asset repository loader (`StyleProfileRepository.kt`), and all 30 YOLO SNIPES artist style profiles and arrangement templates.

---

## Table of Contents

- `app/src/main/java/com/example/audio/MidiGenerator.kt`
- `app/src/main/java/com/example/audio/StyleProfileRepository.kt`
- `app/src/main/assets/style_profiles/anger_management.json`
- `app/src/main/assets/style_profiles/anger_management_template.json`
- `app/src/main/assets/style_profiles/artificial_instruments.json`
- `app/src/main/assets/style_profiles/artificial_instruments_template.json`
- `app/src/main/assets/style_profiles/deceptive_perceptions.json`
- `app/src/main/assets/style_profiles/deceptive_perceptions_template.json`
- `app/src/main/assets/style_profiles/diagnostic_overload.json`
- `app/src/main/assets/style_profiles/diagnostic_overload_template.json`
- `app/src/main/assets/style_profiles/digital_house_of_cards.json`
- `app/src/main/assets/style_profiles/digital_house_of_cards_template.json`
- `app/src/main/assets/style_profiles/geometry_of_belief.json`
- `app/src/main/assets/style_profiles/geometry_of_belief_template.json`
- `app/src/main/assets/style_profiles/ghost_riots.json`
- `app/src/main/assets/style_profiles/ghost_riots_template.json`
- `app/src/main/assets/style_profiles/how_to_love.json`
- `app/src/main/assets/style_profiles/how_to_love_template.json`
- `app/src/main/assets/style_profiles/internalism_album.json`
- `app/src/main/assets/style_profiles/internalism_album_template.json`
- `app/src/main/assets/style_profiles/lyrical_doom.json`
- `app/src/main/assets/style_profiles/lyrical_doom_template.json`
- `app/src/main/assets/style_profiles/monastery.json`
- `app/src/main/assets/style_profiles/monastery_template.json`
- `app/src/main/assets/style_profiles/offline.json`
- `app/src/main/assets/style_profiles/offline_template.json`
- `app/src/main/assets/style_profiles/timetable.json`
- `app/src/main/assets/style_profiles/timetable_template.json`
- `app/src/main/assets/style_profiles/user_and_machine.json`
- `app/src/main/assets/style_profiles/user_and_machine_template.json`
- `app/src/main/assets/style_profiles/zero_day.json`
- `app/src/main/assets/style_profiles/zero_day_template.json`

---

### `app/src/main/java/com/example/audio/MidiGenerator.kt` (365 lines)

```kotlin
0001: package com.example.audio
0002: 
0003: import com.example.data.model.MidiGenerationResult
0004: import com.example.data.model.MidiMood
0005: import com.example.data.model.MidiNoteEvent
0006: import com.example.data.model.StyleTemplateInfo
0007: import java.io.ByteArrayOutputStream
0008: import kotlin.random.Random
0009: 
0010: object MidiGenerator {
0011: 
0012:     private const val TPB = 480 // Ticks per quarter note
0013:     private val NOTE_NAMES = listOf("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")
0014:     private val MAJOR_INTERVALS = intArrayOf(0, 2, 4, 5, 7, 9, 11)
0015:     private val MINOR_INTERVALS = intArrayOf(0, 2, 3, 5, 7, 8, 10)
0016: 
0017:     private const val KICK = 36
0018:     private const val SNARE = 38
0019:     private const val CLAP = 39
0020:     private const val CHAT = 42
0021:     private const val RIM = 37
0022:     private const val SHAKER = 70
0023: 
0024:     private val DEGREE_SEMITONES = mapOf(
0025:         "{root}" to 0, "{bII}" to 1, "{II}" to 2, "{bIII}" to 3, "{III}" to 4, "{IV}" to 5,
0026:         "{bV}" to 6, "{V}" to 7, "{bVI}" to 8, "{VI}" to 9, "{bVII}" to 10, "{VII}" to 11,
0027:         "{I}" to 0, "{i}" to 0, "{ii}" to 2, "{bii}" to 1, "{iii}" to 4, "{biii}" to 3,
0028:         "{iv}" to 5, "{v}" to 7, "{bv}" to 6, "{vi}" to 9, "{bvii}" to 10, "{vii}" to 11,
0029:         "{root+1}" to 1, "{root+2}" to 2, "{root+3}" to 3, "{root-1}" to 11,
0030:         "{root-2}" to 10, "{root-3}" to 9, "{rel_maj}" to 3
0031:     )
0032: 
0033:     private val CHORD_QUALITIES = mapOf(
0034:         "maj" to intArrayOf(0, 4, 7),
0035:         "min" to intArrayOf(0, 3, 7),
0036:         "dim" to intArrayOf(0, 3, 6),
0037:         "sus4" to intArrayOf(0, 5, 7),
0038:         "maj7" to intArrayOf(0, 4, 7, 11),
0039:         "min7" to intArrayOf(0, 3, 7, 10),
0040:         "dom7" to intArrayOf(0, 4, 7, 10),
0041:         "add9" to intArrayOf(0, 4, 7, 14),
0042:         "min_add9" to intArrayOf(0, 3, 7, 14)
0043:     )
0044: 
0045:     fun generate(
0046:         template: StyleTemplateInfo,
0047:         bpmInput: Int,
0048:         keyInput: String,
0049:         mood: MidiMood,
0050:         lengthInput: String,
0051:         seed: Int
0052:     ): MidiGenerationResult {
0053:         val bpm = bpmInput.coerceIn(60, 220)
0054:         val totalSec = parseLengthSeconds(lengthInput)
0055:         val (root, mode) = parseKey(keyInput)
0056:         val rootIdx = NOTE_NAMES.indexOf(root).coerceAtLeast(0)
0057: 
0058:         fun relNote(semi: Int): String = NOTE_NAMES[(rootIdx + semi + 12) % 12]
0059: 
0060:         val resolvedProg: List<Pair<String, String>> = if (template.progressionTokens.isNotEmpty()) {
0061:             template.progressionTokens.map { (deg, qual) ->
0062:                 val semi = DEGREE_SEMITONES[deg] ?: 0
0063:                 relNote(semi) to (if (qual in CHORD_QUALITIES) qual else "min")
0064:             }
0065:         } else if (mode == "min") {
0066:             listOf(root to "min", relNote(8) to "maj", relNote(3) to "maj", relNote(10) to "maj")
0067:         } else {
0068:             listOf(root to "maj", relNote(9) to "min", relNote(5) to "maj", relNote(7) to "maj")
0069:         }
0070: 
0071:         val validDrums = setOf("four", "halftime", "trap", "dnb", "minimal")
0072:         val drumPattern = if (template.defaultDrums in validDrums) template.defaultDrums else mood.drums
0073: 
0074:         val validBass = setOf("roots", "eighths", "offbeat", "sub")
0075:         val bassStyle = if (template.defaultBass in validBass) template.defaultBass else mood.bass
0076: 
0077:         val beatsTotal = totalSec * bpm / 60f
0078:         val barsTotal = (beatsTotal / 4f).toInt().coerceAtLeast(8)
0079:         val nChords = ((beatsTotal / 8f).toInt() + 1).coerceAtLeast(4)
0080:         val fullProg = List(nChords) { idx -> resolvedProg[idx % resolvedProg.size] }
0081: 
0082:         val chordsEvents = buildChordsEvents(fullProg)
0083:         val bassEvents = buildBassEvents(fullProg, bassStyle)
0084:         val drumEvents = buildDrumsEvents(drumPattern, barsTotal, seed)
0085:         val melodyEvents = buildMelodyEvents(root, mode, barsTotal, mood.melodyDensity, seed)
0086: 
0087:         val chordsMidi = encodeSingleTrackMidi(chordsEvents, bpm)
0088:         val bassMidi = encodeSingleTrackMidi(bassEvents, bpm)
0089:         val drumsMidi = encodeSingleTrackMidi(drumEvents, bpm)
0090:         val melodyMidi = encodeSingleTrackMidi(melodyEvents, bpm)
0091: 
0092:         val sketch = buildArrangementSketch(template, totalSec, bpm, "$root $mode", resolvedProg, drumPattern, seed)
0093: 
0094:         // Combine first 12 seconds worth of events for instant preview
0095:         val previewEvents = (chordsEvents + bassEvents + drumEvents + melodyEvents)
0096:             .filter { it.startTick < TPB * 32 }
0097:             .sortedBy { it.startTick }
0098: 
0099:         return MidiGenerationResult(
0100:             templateId = template.id,
0101:             bpm = bpm,
0102:             key = "$root $mode",
0103:             mood = mood,
0104:             seed = seed,
0105:             durationSec = totalSec,
0106:             chordsMidiBytes = chordsMidi,
0107:             bassMidiBytes = bassMidi,
0108:             drumsMidiBytes = drumsMidi,
0109:             melodyMidiBytes = melodyMidi,
0110:             arrangementSketch = sketch,
0111:             previewEvents = previewEvents
0112:         )
0113:     }
0114: 
0115:     private fun buildChordsEvents(progression: List<Pair<String, String>>): List<MidiNoteEvent> {
0116:         val bar = 4 * TPB
0117:         val out = mutableListOf<MidiNoteEvent>()
0118:         var tick = 0
0119:         for ((root, qual) in progression) {
0120:             val rMidi = NOTE_NAMES.indexOf(root).coerceAtLeast(0) + (3 + 1) * 12
0121:             val iv = CHORD_QUALITIES[qual] ?: CHORD_QUALITIES["min"]!!
0122:             val dur = 2 * bar
0123:             for (offset in iv) {
0124:                 out.add(MidiNoteEvent(channel = 0, note = rMidi + offset, velocity = 80, startTick = tick, durationTicks = dur))
0125:             }
0126:             tick += dur
0127:         }
0128:         return out
0129:     }
0130: 
0131:     private fun buildBassEvents(progression: List<Pair<String, String>>, style: String): List<MidiNoteEvent> {
0132:         val bar = 4 * TPB
0133:         val out = mutableListOf<MidiNoteEvent>()
0134:         var tick = 0
0135:         for ((root, _) in progression) {
0136:             val rMidi = NOTE_NAMES.indexOf(root).coerceAtLeast(0) + (1 + 1) * 12
0137:             when (style) {
0138:                 "roots" -> out.add(MidiNoteEvent(1, rMidi, 100, tick, 2 * bar))
0139:                 "sub" -> out.add(MidiNoteEvent(1, (rMidi - 12).coerceAtLeast(24), 104, tick, 2 * bar))
0140:                 "eighths" -> {
0141:                     for (i in 0 until 16) {
0142:                         val nn = rMidi + (if (i % 8 == 6) 12 else 0)
0143:                         val vel = if (i % 4 == 0) 100 else 85
0144:                         out.add(MidiNoteEvent(1, nn, vel, tick + i * TPB / 2, TPB / 2))
0145:                     }
0146:                 }
0147:                 "offbeat" -> {
0148:                     for (i in listOf(1, 3, 5, 7, 9, 11, 13, 15)) {
0149:                         out.add(MidiNoteEvent(1, rMidi, 90, tick + i * TPB / 2, TPB / 3))
0150:                     }
0151:                 }
0152:             }
0153:             tick += 2 * bar
0154:         }
0155:         return out
0156:     }
0157: 
0158:     private fun buildDrumsEvents(pattern: String, bars: Int, seed: Int): List<MidiNoteEvent> {
0159:         val rng = Random(seed)
0160:         val bar = 4 * TPB
0161:         val out = mutableListOf<MidiNoteEvent>()
0162:         val dur = TPB / 8
0163: 
0164:         for (b in 0 until bars) {
0165:             val t0 = b * bar
0166:             when (pattern) {
0167:                 "four" -> {
0168:                     for (i in 0 until 4) out.add(MidiNoteEvent(9, KICK, 100, t0 + i * TPB, dur))
0169:                     for (i in 0 until 4) out.add(MidiNoteEvent(9, CHAT, 75, t0 + i * TPB + TPB / 2, dur))
0170:                     out.add(MidiNoteEvent(9, CLAP, 100, t0 + TPB, dur))
0171:                     out.add(MidiNoteEvent(9, CLAP, 100, t0 + 3 * TPB, dur))
0172:                 }
0173:                 "halftime" -> {
0174:                     out.add(MidiNoteEvent(9, KICK, 105, t0, dur))
0175:                     out.add(MidiNoteEvent(9, SNARE, 100, t0 + 2 * TPB, dur))
0176:                     for (i in 0 until 8) out.add(MidiNoteEvent(9, CHAT, 70, t0 + i * TPB / 2, dur))
0177:                 }
0178:                 "trap" -> {
0179:                     out.add(MidiNoteEvent(9, KICK, 105, t0, dur))
0180:                     out.add(MidiNoteEvent(9, KICK, 100, t0 + (1.5f * TPB).toInt(), dur))
0181:                     out.add(MidiNoteEvent(9, SNARE, 100, t0 + 2 * TPB, dur))
0182:                     for (i in 0 until 16) {
0183:                         val v = if (i % 2 == 0) 65 else 80
0184:                         if (rng.nextFloat() < 0.12f) {
0185:                             for (k in 0 until 3) {
0186:                                 out.add(MidiNoteEvent(9, CHAT, v, t0 + i * TPB / 4 + k * TPB / 16, dur))
0187:                             }
0188:                         } else {
0189:                             out.add(MidiNoteEvent(9, CHAT, v, t0 + i * TPB / 4, dur))
0190:                         }
0191:                     }
0192:                 }
0193:                 "dnb" -> {
0194:                     out.add(MidiNoteEvent(9, KICK, 105, t0, dur))
0195:                     out.add(MidiNoteEvent(9, KICK, 100, t0 + (2.5f * TPB).toInt(), dur))
0196:                     out.add(MidiNoteEvent(9, SNARE, 100, t0 + TPB, dur))
0197:                     out.add(MidiNoteEvent(9, SNARE, 100, t0 + 3 * TPB, dur))
0198:                     for (i in 0 until 8) out.add(MidiNoteEvent(9, CHAT, 70, t0 + i * TPB / 2, dur))
0199:                 }
0200:                 "minimal" -> {
0201:                     for (i in 0 until 4) out.add(MidiNoteEvent(9, KICK, 90, t0 + i * TPB, dur))
0202:                     out.add(MidiNoteEvent(9, RIM, 80, t0 + 2 * TPB, dur))
0203:                     for (i in 0 until 16 step 2) out.add(MidiNoteEvent(9, SHAKER, 60, t0 + i * TPB / 4, dur))
0204:                 }
0205:             }
0206:         }
0207:         return out
0208:     }
0209: 
0210:     private fun buildMelodyEvents(
0211:         root: String,
0212:         mode: String,
0213:         bars: Int,
0214:         density: Float,
0215:         seed: Int
0216:     ): List<MidiNoteEvent> {
0217:         val rng = Random(seed + 17)
0218:         val iv = if (mode == "maj") MAJOR_INTERVALS else MINOR_INTERVALS
0219:         val r = NOTE_NAMES.indexOf(root).coerceAtLeast(0)
0220:         val pool = mutableListOf<Int>()
0221:         for (oct in 4..5) {
0222:             for (semi in iv) pool.add(r + semi + (oct + 1) * 12)
0223:         }
0224:         val out = mutableListOf<MidiNoteEvent>()
0225:         var tick = 0
0226:         var idx = pool.size / 2
0227:         val steps = intArrayOf(-2, -1, -1, 1, 1, 2)
0228:         for (step in 0 until bars * 8) {
0229:             if (rng.nextFloat() < density) {
0230:                 idx = (idx + steps[rng.nextInt(steps.size)]).coerceIn(0, pool.size - 1)
0231:                 val note = pool[idx]
0232:                 val dur = (TPB / 2) * (if (rng.nextInt(3) == 0) 2 else 1)
0233:                 out.add(MidiNoteEvent(2, note, 85, tick, dur))
0234:             }
0235:             tick += TPB / 2
0236:         }
0237:         return out
0238:     }
0239: 
0240:     private fun encodeSingleTrackMidi(events: List<MidiNoteEvent>, bpm: Int): ByteArray {
0241:         data class RawMsg(val tick: Int, val status: Int, val d1: Int, val d2: Int)
0242: 
0243:         val raw = mutableListOf<RawMsg>()
0244:         for (ev in events) {
0245:             raw.add(RawMsg(ev.startTick, 0x90 or (ev.channel and 0x0F), ev.note.coerceIn(0, 127), ev.velocity.coerceIn(1, 127)))
0246:             raw.add(RawMsg(ev.startTick + ev.durationTicks, 0x80 or (ev.channel and 0x0F), ev.note.coerceIn(0, 127), 0))
0247:         }
0248:         raw.sortBy { it.tick }
0249: 
0250:         val trackBytes = ByteArrayOutputStream()
0251:         // Tempo meta event (delta 0, FF 51 03 <us_per_quarter>)
0252:         val usPerQuarter = (60_000_000L / bpm.coerceIn(40, 240)).toInt()
0253:         writeVarLen(trackBytes, 0)
0254:         trackBytes.write(0xFF)
0255:         trackBytes.write(0x51)
0256:         trackBytes.write(0x03)
0257:         trackBytes.write((usPerQuarter shr 16) and 0xFF)
0258:         trackBytes.write((usPerQuarter shr 8) and 0xFF)
0259:         trackBytes.write(usPerQuarter and 0xFF)
0260: 
0261:         var lastTick = 0
0262:         for (msg in raw) {
0263:             val delta = (msg.tick - lastTick).coerceAtLeast(0)
0264:             lastTick = msg.tick
0265:             writeVarLen(trackBytes, delta)
0266:             trackBytes.write(msg.status)
0267:             trackBytes.write(msg.d1)
0268:             trackBytes.write(msg.d2)
0269:         }
0270:         // End of Track meta event
0271:         writeVarLen(trackBytes, 0)
0272:         trackBytes.write(0xFF)
0273:         trackBytes.write(0x2F)
0274:         trackBytes.write(0x00)
0275: 
0276:         val trk = trackBytes.toByteArray()
0277:         val out = ByteArrayOutputStream()
0278:         // MThd header (format 0, 1 track, 480 TPB)
0279:         out.write("MThd".toByteArray(Charsets.US_ASCII))
0280:         writeInt32(out, 6)
0281:         writeInt16(out, 0)
0282:         writeInt16(out, 1)
0283:         writeInt16(out, TPB)
0284:         // MTrk chunk
0285:         out.write("MTrk".toByteArray(Charsets.US_ASCII))
0286:         writeInt32(out, trk.size)
0287:         out.write(trk)
0288:         return out.toByteArray()
0289:     }
0290: 
0291:     private fun writeVarLen(out: ByteArrayOutputStream, value: Int) {
0292:         var v = value
0293:         var buffer = v and 0x7F
0294:         while (true) {
0295:             v = v ushr 7
0296:             if (v == 0) break
0297:             buffer = (buffer shl 8) or ((v and 0x7F) or 0x80)
0298:         }
0299:         while (true) {
0300:             out.write(buffer and 0xFF)
0301:             if ((buffer and 0x80) != 0) buffer = buffer ushr 8 else break
0302:         }
0303:     }
0304: 
0305:     private fun writeInt32(out: ByteArrayOutputStream, v: Int) {
0306:         out.write((v shr 24) and 0xFF)
0307:         out.write((v shr 16) and 0xFF)
0308:         out.write((v shr 8) and 0xFF)
0309:         out.write(v and 0xFF)
0310:     }
0311: 
0312:     private fun writeInt16(out: ByteArrayOutputStream, v: Int) {
0313:         out.write((v shr 8) and 0xFF)
0314:         out.write(v and 0xFF)
0315:     }
0316: 
0317:     private fun parseLengthSeconds(lengthStr: String): Int {
0318:         val parts = lengthStr.trim().split(":")
0319:         return if (parts.size == 2) {
0320:             val m = parts[0].toIntOrNull() ?: 4
0321:             val s = parts[1].toIntOrNull() ?: 0
0322:             (m * 60 + s).coerceIn(30, 900)
0323:         } else {
0324:             (lengthStr.toIntOrNull() ?: 240).coerceIn(30, 900)
0325:         }
0326:     }
0327: 
0328:     private fun parseKey(keyStr: String): Pair<String, String> {
0329:         val parts = keyStr.trim().split(Regex("\\s+"))
0330:         val rawRoot = parts.getOrNull(0)?.uppercase()?.replace("EB", "D#")?.replace("BB", "A#")
0331:             ?.replace("AB", "G#")?.replace("DB", "C#")?.replace("GB", "F#") ?: "D"
0332:         val root = if (rawRoot in NOTE_NAMES) rawRoot else "D"
0333:         val modeRaw = parts.getOrNull(1)?.lowercase() ?: "min"
0334:         val mode = if (modeRaw.startsWith("maj")) "maj" else "min"
0335:         return root to mode
0336:     }
0337: 
0338:     private fun fmtTime(s: Int): String = "${s / 60}:${"%02d".format(s % 60)}"
0339: 
0340:     private fun buildArrangementSketch(
0341:         tpl: StyleTemplateInfo,
0342:         totalSec: Int,
0343:         bpm: Int,
0344:         key: String,
0345:         prog: List<Pair<String, String>>,
0346:         drumPattern: String,
0347:         seed: Int
0348:     ): String = buildString {
0349:         appendLine("ARRANGEMENT — '${tpl.name}' (${fmtTime(totalSec)}, $bpm BPM, $key)")
0350:         if (tpl.description.isNotBlank()) appendLine(tpl.description)
0351:         appendLine("Chords: ${prog.joinToString(" -> ") { "${it.first}${it.second}" }} | Drums: $drumPattern")
0352:         appendLine()
0353:         tpl.sections.forEach { sec ->
0354:             val tStart = (sec.startFrac * totalSec).toInt()
0355:             val tEnd = (sec.endFrac * totalSec).toInt()
0356:             appendLine("[${fmtTime(tStart)}–${fmtTime(tEnd)}] ${sec.name} — ${sec.role}")
0357:             appendLine("    energy ${"%.1f".format(sec.energy)} | density ${"%.1f".format(sec.density)} | brightness ${"%.1f".format(sec.brightness)}")
0358:             if (sec.notes.isNotBlank()) appendLine("    -> ${sec.notes}")
0359:         }
0360:         appendLine()
0361:         appendLine("SOUND DESIGN DIRECTION (from '${tpl.name}'):")
0362:         appendLine("- Arcs over loops: build across minutes, not bars. Resist the early drop.")
0363:         appendLine("- Seed: $seed (reuse seed $seed to regenerate identically)")
0364:     }
0365: }
```

### `app/src/main/java/com/example/audio/StyleProfileRepository.kt` (75 lines)

```kotlin
0001: package com.example.audio
0002: 
0003: import android.content.Context
0004: import com.example.data.model.StyleSection
0005: import com.example.data.model.StyleTemplateInfo
0006: import org.json.JSONObject
0007: 
0008: class StyleProfileRepository(private val context: Context) {
0009: 
0010:     fun loadAllTemplates(): List<StyleTemplateInfo> {
0011:         val files = context.assets.list("style_profiles")?.toList().orEmpty()
0012:         val templateFiles = files.filter { it.endsWith("_template.json") }.sorted()
0013: 
0014:         return templateFiles.mapNotNull { fileName ->
0015:             runCatching {
0016:                 val id = fileName.removeSuffix("_template.json")
0017:                 val tplRaw = context.assets.open("style_profiles/$fileName").bufferedReader().use { it.readText() }
0018:                 val tplJson = JSONObject(tplRaw)
0019: 
0020:                 val profJson = if ("$id.json" in files) {
0021:                     val pRaw = context.assets.open("style_profiles/$id.json").bufferedReader().use { it.readText() }
0022:                     JSONObject(pRaw)
0023:                 } else null
0024: 
0025:                 val hints = profJson?.optJSONObject("generator_hints")
0026:                 val arc = profJson?.optJSONObject("arc")
0027: 
0028:                 val progArray = hints?.optJSONArray("progression")
0029:                 val progression = mutableListOf<Pair<String, String>>()
0030:                 if (progArray != null) {
0031:                     for (i in 0 until progArray.length()) {
0032:                         val pair = progArray.optJSONArray(i)
0033:                         if (pair != null && pair.length() >= 2) {
0034:                             progression.add(pair.getString(0) to pair.getString(1))
0035:                         }
0036:                     }
0037:                 }
0038: 
0039:                 val sectionsArr = tplJson.optJSONArray("sections")
0040:                 val sections = mutableListOf<StyleSection>()
0041:                 if (sectionsArr != null) {
0042:                     for (i in 0 until sectionsArr.length()) {
0043:                         val s = sectionsArr.getJSONObject(i)
0044:                         sections.add(
0045:                             StyleSection(
0046:                                 name = s.optString("name", "Section ${i + 1}"),
0047:                                 startFrac = s.optDouble("start_frac", 0.0).toFloat(),
0048:                                 endFrac = s.optDouble("end_frac", 1.0).toFloat(),
0049:                                 energy = s.optDouble("energy", 0.5).toFloat(),
0050:                                 density = s.optDouble("density", 0.5).toFloat(),
0051:                                 brightness = s.optDouble("brightness", 0.5).toFloat(),
0052:                                 role = s.optString("role", "body"),
0053:                                 notes = s.optString("notes", "")
0054:                             )
0055:                         )
0056:                     }
0057:                 }
0058: 
0059:                 StyleTemplateInfo(
0060:                     id = id,
0061:                     name = tplJson.optString("name", id),
0062:                     description = tplJson.optString("description", ""),
0063:                     sourceTrack = tplJson.optString("source_track", id.uppercase()),
0064:                     defaultBpm = hints?.optInt("bpm", 140) ?: 140,
0065:                     defaultMood = hints?.optString("mood", "dark") ?: "dark",
0066:                     defaultBass = hints?.optString("bass", "sub") ?: "sub",
0067:                     defaultDrums = hints?.optString("drums", "four") ?: "four",
0068:                     progressionTokens = progression,
0069:                     arcNotes = arc?.optString("energy_shape_notes", "") ?: "",
0070:                     sections = sections
0071:                 )
0072:             }.getOrNull()
0073:         }
0074:     }
0075: }
```

### `app/src/main/assets/style_profiles/anger_management.json` (64 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "One unbroken ramp, one snap, one re-keyed return. First half: 30s RMS means rise monotonically -15.4dB (0-30s) to -8.2dB (210-240s) with no valley or false drop. At 5:00 the entire 14.0dB dynamic range discharges in a single 5s step (-7.4dB at 295-300s -> -21.4dB at 300-305s), simultaneous with spectral collapse (centroid 638Hz) and a G# minor -> G# major flip. Second half averages the same loudness as the first (-11.1dB vs -11.0dB) but oscillates between limiter-pinned peaks (21 windows at exactly 0.0dBFS) and sudden 5s holes (-15.5 to -16.8dB). Ends dark and cut off: centroid 2742 -> 942Hz over the final ~25s, a -16.8dB hole at 605-610s, then one loud dark hit (-8.4dB RMS) and a hard stop at 616.1s. No fade."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "not established from features (no band-energy data in this analysis; do not assume sub-bass coda - brightness stays high into the second peak)",
0007:     "bpm": 144,
0008:     "drums": "not established - no onset/drum-pattern data in features; only a locked bar grid (370 bars, mean interval 1.647s, SD 0.049s). Do not invent kick/hat pattern from this profile.",
0009:     "mood": "dark",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "min"
0014:       ],
0015:       [
0016:         "{iv}",
0017:         "min"
0018:       ]
0019:     ],
0020:     "progression_alt_parallel_major": [
0021:       [
0022:         "{root}",
0023:         "maj"
0024:       ],
0025:       [
0026:         "{IV}",
0027:         "maj"
0028:       ]
0029:     ]
0030:   },
0031:   "harmony": {
0032:     "home_scale": "G# natural minor (G# A# B C# D# E F#) for 0:00-5:00; parallel G# major from 5:00 to end. One-way flip, held - not an oscillating vamp.",
0033:     "progression_degrees": [
0034:       "i",
0035:       "iv"
0036:     ],
0037:     "progression_degrees_after_flip": [
0038:       "I",
0039:       "IV"
0040:     ],
0041:     "signature_devices": [
0042:       "One-way parallel-major flip at the structural hinge (here 5:00): static root G#, minor 3rd B -> major 3rd C, hold major to the end. Chroma corroboration: B mean 0.36-0.43 pre-flip -> 0.17-0.24 post; C 0.19-0.29 -> 0.31-0.40. Trap: naive key detector reads the second half as alternating G# maj / C# maj - it is the same roots in parallel major, not modulation.",
0043:       "No functional harmony anywhere: no leading tone, no V-i cadences. The flip is a mode switch, not a cadence; the track ends on tonic major.",
0044:       "Early key confidence is high (G# min 0.86-0.94 in first 90s; flip window G# maj 0.93); late major reads weaken (0.331 at 540s) - trust the flip, soften the late I-IV alternation."
0045:     ]
0046:   },
0047:   "rhythm": {
0048:     "drum_pattern": "unknown - no drum data in features",
0049:     "signature_devices": [
0050:       "Locked bar grid: 370 bar downbeats, mean interval 1.647s, SD 0.049s. NOTE: beat_times_s are bar starts, not beats (370x4=1480 ~= n_beats 1479).",
0051:       "Tempo arch following the pressure curve: 143.6 -> ~152 at 120-300s (bar intervals imply ~151 at 180-240s) -> sag ~140-142 at 300-420s -> ~144 to the end. The 136 BPM per-minute read at 600s is a partial-minute artifact (bar intervals imply ~142); do not build an ending slowdown.",
0052:       "Unrelieved ramp: 30s RMS means rise monotonically for 5 minutes with no valley or false drop - the climb must not let off pressure anywhere.",
0053:       "Single-window holes as punctuation in the second half: 5s dropouts to -15.5...-16.8dB at 315, 370, 475-485, 605s inside otherwise loud material."
0054:     ]
0055:   },
0056:   "tempo": {
0057:     "feel": "Steady grid-locked pulse with a tempo arch: pushes ~144 -> ~152 into the first peak, sags to ~140-142 after the 5:00 cliff, recovers to ~144. No swing/backbeat/polyrhythm evidence in this data - do not invent groove detail.",
0058:     "global_bpm": 143.6
0059:   },
0060:   "timbre": {
0061:     "palette_notes": "Bright and noisy by default: centroid mostly 2900-3500Hz, bandwidth ~2900-3100Hz, rolloff ~6500-7500Hz, ZCR 0.08-0.17; brightest window 4056Hz/8766Hz at 20s. Two dark collapses: at the cliff (285-300s: centroid 1380->638Hz, rolloff ->1132Hz, bandwidth 1319Hz, ZCR 0.0177, MFCC0 -201.5) and the outro (600-616s: centroid 2127->942Hz, rolloff 4951->1483Hz, MFCC0 -175.6) - the track gets darker, not quieter, as it ends. First peak (210-240s) is the least noisy passage (ZCR 0.072-0.093 vs 0.13 average). No stereo/flatness/band-energy data in features, so no width, noise-burst, or sub-bass claims."
0062:   },
0063:   "track": "YOLO SNIPES - ANGER MANAGEMENT (INTERNALISM track 10)"
0064: }
```

### `app/src/main/assets/style_profiles/anger_management_template.json` (98 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "Pressure with one snap: a five-minute unrelieved ramp to the loudest passage, then a single 5-second cliff (14.0dB) at the midpoint that simultaneously collapses the spectrum and flips the harmony from minor to parallel major. The second half is the same pressure re-keyed - limiter-pinned peaks punched with sudden holes - ending on tonic major delivered as a dark, lowpassed hit and a hard stop, not a cadence.",
0003:   "name": "anger_management",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.45,
0007:       "density": 0.3,
0008:       "end_frac": 0.0487,
0009:       "energy": 0.25,
0010:       "name": "Intro",
0011:       "notes": "Quietest block (-15.4dB RMS mean). Spectrum brightens fast: centroid 1630Hz at 0:00 to ~3069Hz by 0:10. Patient, no groove statement yet.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.65,
0017:       "density": 0.6,
0018:       "end_frac": 0.3409,
0019:       "energy": 0.55,
0020:       "name": "Slow climb",
0021:       "notes": "RMS rises monotonically by 30s blocks (-12.4 to -10.1dB) with no valley and no false drop. Tempo pushes 143.6 to ~152. Pressure accumulates - never let it off.",
0022:       "role": "tension",
0023:       "start_frac": 0.0487
0024:     },
0025:     {
0026:       "brightness": 0.65,
0027:       "density": 0.85,
0028:       "end_frac": 0.4626,
0029:       "energy": 0.95,
0030:       "name": "First peak",
0031:       "notes": "Loudest sustained block (210-240s, -8.2dB mean). Peaks pinned at exactly 0.0dBFS at 225/235/240/245s. Least noisy passage in the track (ZCR 0.072-0.093). Tempo ~151.",
0032:       "role": "climax",
0033:       "start_frac": 0.3409
0034:     },
0035:     {
0036:       "brightness": 0.5,
0037:       "density": 0.7,
0038:       "end_frac": 0.487,
0039:       "energy": 0.9,
0040:       "name": "Last slam before the cliff",
0041:       "notes": "A -15.7dB hole at 285-290s, then the two loudest windows in the track (-8.1dB, -7.4dB at 290-300s) while the spectrum is already collapsing (centroid to 638Hz). The peak and the abyss share one breath.",
0042:       "role": "tension",
0043:       "start_frac": 0.4626
0044:     },
0045:     {
0046:       "brightness": 0.1,
0047:       "density": 0.15,
0048:       "end_frac": 0.5356,
0049:       "energy": 0.1,
0050:       "name": "The cliff / abyss",
0051:       "notes": "-21.4dB at 300-305s (quietest window), -17.7dB at 305-310s; block mean -15.8dB. Key flips G# min -> G# maj at confidence 0.93 in the same window. Chroma thins to near nothing. The hinge of the whole track - dynamic, timbral, and harmonic breaks must land together.",
0052:       "role": "fracture",
0053:       "start_frac": 0.487
0054:     },
0055:     {
0056:       "brightness": 0.5,
0057:       "density": 0.55,
0058:       "end_frac": 0.633,
0059:       "energy": 0.45,
0060:       "name": "Rebuild",
0061:       "notes": "RMS recovers to -11.1dB; brightness climbs back over ~40s (centroid 1596Hz at 300s to 3022Hz at 340s). Key alternates G# maj / C# maj. Do not rush the rebuild - the brightness recovery is the section.",
0062:       "role": "tension",
0063:       "start_frac": 0.5356
0064:     },
0065:     {
0066:       "brightness": 0.6,
0067:       "density": 0.65,
0068:       "end_frac": 0.7896,
0069:       "energy": 0.6,
0070:       "name": "Second statement",
0071:       "notes": "Sub-peak at 390-420s (-9.5dB block), then dips, ending in back-to-back holes -15.5dB (475-480s) and -16.5dB (480-485s) at the boundary. Same material, less stable than the first half.",
0072:       "role": "grind",
0073:       "start_frac": 0.633
0074:     },
0075:     {
0076:       "brightness": 0.6,
0077:       "density": 0.85,
0078:       "end_frac": 0.9251,
0079:       "energy": 0.9,
0080:       "name": "Second peak",
0081:       "notes": "RMS -10.0 to -8.8dB across the section; peaks hit 0.0dBFS in 11 windows between 490 and 565s, the densest limiter-pinning in the track. Loud, but hole-punched - never as clean as the first peak.",
0082:       "role": "climax",
0083:       "start_frac": 0.7896
0084:     },
0085:     {
0086:       "brightness": 0.25,
0087:       "density": 0.5,
0088:       "end_frac": 1.0,
0089:       "energy": 0.55,
0090:       "name": "Outro (darkening close)",
0091:       "notes": "Spectrum darkens hard over the final ~25s (centroid 2742 to 942Hz, rolloff 5982 to 1483Hz) while level stays loud. A -16.8dB hole at 605-610s, then one loud dark final hit (-8.4dB RMS) and a hard stop at 616.1s. No fade. Ends on tonic major, muffled - resolution as a stomp.",
0092:       "role": "finale",
0093:       "start_frac": 0.9251
0094:     }
0095:   ],
0096:   "source_track": "YOLO SNIPES - ANGER MANAGEMENT (INTERNALISM track 10, 616.1s)",
0097:   "status": "analyzed - synthesis from features + transcript JSONs (dynamics/key/spectral reads; coarse segmentation: 5 suggested boundaries), 2026-11-06"
0098: }
```

### `app/src/main/assets/style_profiles/artificial_instruments.json` (74 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "Two rise->peak->annihilation arches, second bigger. Loudest apex at ~56% runtime (8:00, -4.6dB RMS) is NOT the emotional climax: 17.6dB cliff to -22.2dB within 15s follows it. Emotional climax is the finale: 95s of sustained sub-bass darkness (-7.8dB), then three-stage lowpass execution and a hard stop at 14:21.4 with no fade. Climaxes escalate in darkness: loudest / longest (3.6min stutter-groove, ~17 dips) / darkest."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "sub",
0007:     "bpm": 144,
0008:     "drums": "four",
0009:     "mood": "dark",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "min"
0014:       ],
0015:       [
0016:         "{bIII}",
0017:         "maj"
0018:       ],
0019:       [
0020:         "{bVI}",
0021:         "maj"
0022:       ],
0023:       [
0024:         "{bVII}",
0025:         "maj"
0026:       ]
0027:     ],
0028:     "progression_alt_third_toggle": [
0029:       [
0030:         "{bVI}",
0031:         "maj"
0032:       ],
0033:       [
0034:         "{bVI}",
0035:         "min"
0036:       ]
0037:     ]
0038:   },
0039:   "harmony": {
0040:     "home_scale": "F Aeolian (F G Ab Bb C Db Eb); tonic F abandoned after ~5:30 and never returns; piece ends on VII refusing resolution",
0041:     "progression_degrees": [
0042:       "i",
0043:       "III",
0044:       "VI",
0045:       "VII"
0046:     ],
0047:     "signature_devices": [
0048:       "Third-toggle vamp: static root, alternate major/minor 3rd on ~13s cycle (here Db with E<->F). Tension via third-ambiguity, not functional motion.",
0049:       "bVI tonicization: drift from i to bVI (Db) until the borrowed VI becomes the new home.",
0050:       "Pedal stasis: Db-minor ostinato over Ab pedal, 3rd often absent (root+5th power sonority).",
0051:       "No raised leading tone, no V-i cadences, no secondary dominants - never resolve."
0052:     ]
0053:   },
0054:   "rhythm": {
0055:     "drum_pattern": "four",
0056:     "signature_devices": [
0057:       "Four-on-the-floor kick at 143.6 with hardgroove feel; no backbeat on 2-and-4 ever.",
0058:       "Straight offbeat-16th hats, no swing, grid-locked, dry (no reverb tails).",
0059:       "3:2 polyrhythm only in peaks: triplet-8th layer at 1.5x kick rate over the four-floor.",
0060:       "Rolling sub-bass pickups swell into downbeats - bass acts as percussion pushing toward the 1.",
0061:       "Arrhythmic breakdown: pulse dissolves (not half-time); grid returns violently.",
0062:       "Self-eating drop: full slam then immediate collapse into a valley within bars (not a breakdown - a failed drop).",
0063:       "12+ hard cuts 0.2-0.5s; deepest silences placed immediately after loudest sections."
0064:     ]
0065:   },
0066:   "tempo": {
0067:     "feel": "hardgroove four-on-the-floor, grid-locked, no swing; zero backbeat anywhere (no 2-and-4). 3:2 polyrhythm in peak sections: triplet-8th layer at ~215/min against the 143.6 kick. Breakdown drops the grid entirely (arrhythmic, not half-time). Finale runs a real ~8 BPM accelerando to ~152 with the low end doubling to an 8th-note pump.",
0068:     "global_bpm": 143.6
0069:   },
0070:   "timbre": {
0071:     "palette_notes": "Two 'artificial instruments': (a) near-white digital noise bursts (flatness 0.25-0.38, ZCR up to 0.505, centroid 5300-5700Hz) - 'digital shrapnel', ~1 burst/0.5s in breakdowns; (b) near-sine sub oscillators 29-117Hz carrying the last 3 minutes (finale: 99.6% energy <200Hz, 0% >4kHz). Sub GLIDES like an 808 line (A#0-A#2), not a drone. Subtractive + noise only, no FM, no reverb. Near-mono mix (L/R corr 0.85-0.99); only noise gets stereo width. Limiter pinned at 0dBFS ~47% of time as an instrument; master never clips - loudness managed, not crushed."
0072:   },
0073:   "track": "YOLO SNIPES - ARTIFICIAL INSTRUMENTS (2026-10-31)"
0074: }
```

### `app/src/main/assets/style_profiles/artificial_instruments_template.json` (128 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "Deconstruction-as-form: state a drop, spend the middle taking the idea of a drop apart (silence, false drops, self-eating slams), permit one true climax past the midpoint, then close with a dark sub-bass coda that refuses resolution. Three climaxes, each darker: loudest / longest / darkest.",
0003:   "name": "artificial_instruments",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.55,
0007:       "density": 0.35,
0008:       "end_frac": 0.069,
0009:       "energy": 0.35,
0010:       "name": "Intro",
0011:       "notes": "Ambient/textural statement of tonic. Sparse, patient. A short pullback and riser right before the drop.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.5,
0017:       "density": 0.85,
0018:       "end_frac": 0.153,
0019:       "energy": 0.85,
0020:       "name": "Drop A (exposition)",
0021:       "notes": "First main groove, four-on-the-floor, no backbeat. Let it ride but interrupt it — micro-breaks keep it from settling.",
0022:       "role": "statement",
0023:       "start_frac": 0.069
0024:     },
0025:     {
0026:       "brightness": 0.5,
0027:       "density": 0.4,
0028:       "end_frac": 0.198,
0029:       "energy": 0.45,
0030:       "name": "Deconstruction I",
0031:       "notes": "Dismantle the drop: cut-outs, stuttering fragments. One moment of near-total silence — the boldest gesture in the track. Then slam back.",
0032:       "role": "fracture",
0033:       "start_frac": 0.153
0034:     },
0035:     {
0036:       "brightness": 0.85,
0037:       "density": 0.15,
0038:       "end_frac": 0.236,
0039:       "energy": 0.2,
0040:       "name": "Breakdown valley",
0041:       "notes": "Near-silence valley. Brightest timbre in the piece — fragile, exposed. Let the emptiness be the section.",
0042:       "role": "contrast",
0043:       "start_frac": 0.198
0044:     },
0045:     {
0046:       "brightness": 0.6,
0047:       "density": 0.4,
0048:       "end_frac": 0.298,
0049:       "energy": 0.4,
0050:       "name": "False drops",
0051:       "notes": "Stage drops that collapse back into the valley. The drop failing IS the section — frustration as composition.",
0052:       "role": "withhold",
0053:       "start_frac": 0.236
0054:     },
0055:     {
0056:       "brightness": 0.6,
0057:       "density": 0.65,
0058:       "end_frac": 0.358,
0059:       "energy": 0.65,
0060:       "name": "Rebuild",
0061:       "notes": "Rolling groove returns, darker harmony. Two phrase waves with mini-valleys between — don't let it run straight.",
0062:       "role": "tension",
0063:       "start_frac": 0.298
0064:     },
0065:     {
0066:       "brightness": 0.6,
0067:       "density": 0.55,
0068:       "end_frac": 0.433,
0069:       "energy": 0.5,
0070:       "name": "Valley + self-eating drop",
0071:       "notes": "A valley, a re-entry, then a hard slam that immediately collapses back into valley. The drop eats itself.",
0072:       "role": "withhold",
0073:       "start_frac": 0.358
0074:     },
0075:     {
0076:       "brightness": 0.55,
0077:       "density": 0.7,
0078:       "end_frac": 0.493,
0079:       "energy": 0.75,
0080:       "name": "Climb",
0081:       "notes": "The ONLY true linear build. 50+ seconds, uninterrupted, no dips. Deny relief the whole way — this is what makes the climax land.",
0082:       "role": "tension",
0083:       "start_frac": 0.433
0084:     },
0085:     {
0086:       "brightness": 0.5,
0087:       "density": 0.95,
0088:       "end_frac": 0.562,
0089:       "energy": 1.0,
0090:       "name": "Climax",
0091:       "notes": "Loudest sustained passage. Harmonic lift at the peak (relative major). Then cut it dead — the peak gets no dwell time.",
0092:       "role": "climax",
0093:       "start_frac": 0.493
0094:     },
0095:     {
0096:       "brightness": 0.55,
0097:       "density": 0.3,
0098:       "end_frac": 0.609,
0099:       "energy": 0.3,
0100:       "name": "Breakdown valley 2",
0101:       "notes": "Hard cut out of the peak. Shorter than valley 1 — stutter fragments, no rest.",
0102:       "role": "aftermath",
0103:       "start_frac": 0.562
0104:     },
0105:     {
0106:       "brightness": 0.6,
0107:       "density": 0.7,
0108:       "end_frac": 0.862,
0109:       "energy": 0.7,
0110:       "name": "Second peak (stutter-groove)",
0111:       "notes": "Long deconstructed peak: loud groove chopped by irregular deep dips. Never settles. 3:2 polyrhythm layer over the kick in the peaks.",
0112:       "role": "grind",
0113:       "start_frac": 0.609
0114:     },
0115:     {
0116:       "brightness": 0.15,
0117:       "density": 0.5,
0118:       "end_frac": 1.0,
0119:       "energy": 0.9,
0120:       "name": "Finale (dark coda)",
0121:       "notes": "Hard cut to near-silence, then the dark material fades in. Three-stage lowpass execution: sub+percussion drop, one breathing filter sweep, final slam. End on weight — sub-bass as the last word, no fade, no resolution. Close on VII, not the tonic.",
0122:       "role": "finale",
0123:       "start_frac": 0.862
0124:     }
0125:   ],
0126:   "source_track": "YOLO SNIPES - ARTIFICIAL INSTRUMENTS (2026-10-31)",
0127:   "status": "analyzed — 12 sections from full multi-agent analysis (structure/rhythm/harmony/timbre/dynamics/transcription), 2026-11-05"
0128: }
```

### `app/src/main/assets/style_profiles/deceptive_perceptions.json` (65 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "No single climax: one long first arc (0:07-4:20), a 29s abyss containing the loudest window of the track (-3.8dB at 4:40, a sub-bass slam, not a drop), a long wandering middle, two short dark interludes, and a final stretch that ends loud AND dark (-6.3dB mean in the last 10s, centroid 485Hz) with a hard stop at 850.5s on F#, a semitone off home. 14 windows at or below -20dB are scattered across the whole runtime, so the floor can disappear anywhere. Track gets louder as it goes and ends at its loudest - the opposite of a fade-out arc."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "sub",
0007:     "bpm": 136,
0008:     "drums": "four",
0009:     "mood": "dark",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "min"
0014:       ],
0015:       [
0016:         "{root}",
0017:         "maj"
0018:       ]
0019:     ],
0020:     "progression_alt_relative_oscillation": [
0021:       [
0022:         "{vi}",
0023:         "min"
0024:       ],
0025:       [
0026:         "{I}",
0027:         "maj"
0028:       ]
0029:     ]
0030:   },
0031:   "harmony": {
0032:     "home_scale": "F minor (F G Ab Bb C Db Eb) for the first 2:00, confidence 0.55-0.73; then unstable. F flips to F major at 2:00 (parallel-mode toggle on the same root). D major 4:00-5:00. Clean E minor <-> G major relative major/minor oscillation 6:00-8:30, one side per ~30s, confidence up to 0.825. F minor returns 8:30-10:00 (weaker). Last 4 minutes low-confidence wandering (0.27-0.64) ending on F# - a semitone above home, displaced not resolved.",
0033:     "progression_degrees": [
0034:       "i",
0035:       "I",
0036:       "III",
0037:       "vi"
0038:     ],
0039:     "signature_devices": [
0040:       "Relative major/minor oscillation: two-chord vamp between relative major and minor (here E min <-> G maj), one side per ~30s, sustained 2.5 min. Tension via mode ambiguity over a shared key signature; do not fix it into one key.",
0041:       "Parallel-mode toggle: F min flips to F maj at 2:00 on the same root - same device family as the third-toggle vamp, here a single flip.",
0042:       "Pedal tones in sparse windows: single pitch class dominates (D 0.84 at 4:10, F 0.86 at 10:30, C# 0.88 at 10:40, F# 1.0 in the final window).",
0043:       "No V-i cadences, no leading-tone motion, no stable modulation visible in the 30s key reads. Apparent modulation is mode-flipping on a static or relative root."
0044:     ]
0045:   },
0046:   "rhythm": {
0047:     "drum_pattern": "four",
0048:     "signature_devices": [
0049:       "Four-on-the-floor implied at 136 BPM global; beat_times_s are downbeats (475 bar starts, 15.91-843.33s, spacing ~1.64-1.77s; 475x4=1900=n_beats).",
0050:       "Tempo arch: 143.6 (0:00-2:00) -> 136 -> 129.2 (3:00-5:00) -> 136 -> 143.6 (9:00-end). Sag coincides with pullback/abyss; recovery coincides with second stretch. Per-minute values are quantized estimates - trust the shape, not the exact BPM.",
0051:       "Abyss-then-sub-slam: floor drops to -22/-26dB for ~10s, then the loudest hit in the track as near-pure sub-bass (centroid <600Hz, rolloff <1100Hz, ZCR <0.03). 22.1dB swing in 15s at 4:25-4:40.",
0052:       "Scattered floor drops: 14 windows at or below -20dB spread across the whole runtime, not placed after peaks. No section ever feels safe.",
0053:       "Sub-surface punctuation at structural boundaries: top end leaves entirely for 1-2 windows (4:40, 8:30, 10:35-10:40, 14:05).",
0054:       "No smooth build anywhere: per-minute means wobble instead of ramping. The track climbs in steps and keeps getting interrupted."
0055:     ]
0056:   },
0057:   "tempo": {
0058:     "feel": "Four-on-the-floor at 136 BPM global with a real tempo arch: 143.6 for the first two minutes, sagging to 129.2 across 3:00-5:00, back to 136, then 143.6 from 9:00 to the end. No backbeat or polyrhythm claims are supported by the data. Beat tracker finds no downbeat until 15.91s - the opening has no detectable pulse.",
0059:     "global_bpm": 136.0
0060:   },
0061:   "timbre": {
0062:     "palette_notes": "Brighter than ARTIFICIAL INSTRUMENTS: overall centroid mean 2692Hz, brightest windows 4168Hz (3:00), 4067Hz (2:05), 4060Hz (1:00). Brightness is tonal (hats/high synth), not noise-shrapnel: ZCR mean 0.099, max 0.23 (vs 0.505 for AI's noise bursts). Four near-pure sub moments punctuate the track (centroid <600Hz, rolloff <1100Hz, ZCR <0.03): 4:40 (444Hz/725Hz/0.007), 8:30 (594Hz/1107Hz/0.011), 10:35-10:40 (585/511Hz), 14:05 (485Hz/680Hz/0.025) - the sub surfaces alone at every structural boundary. Peak 0.0dB in 24/170 windows (~14% limiter-pinned); loudness managed, not crushed."
0063:   },
0064:   "track": "YOLO SNIPES - DECEPTIVE PERCEPTIONS"
0065: }
```

### `app/src/main/assets/style_profiles/deceptive_perceptions_template.json` (98 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "Deception-as-form: every signal lies about itself. The loudest hit hides inside the quietest section, the key changes its mind every thirty seconds, the tempo sags and recovers, the floor drops out anywhere instead of after peaks, and the track ends loud and dark on a pitch a semitone off home. No climax, no fade, no resolution - and the lyrics may be the transcriber hallucinating.",
0003:   "name": "deceptive_perceptions",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.3,
0007:       "density": 0.1,
0008:       "end_frac": 0.008,
0009:       "energy": 0.05,
0010:       "name": "Threshold",
0011:       "notes": "Near-silence opening (-28.7dB). No detectable pulse until ~0:16. Let the listener doubt whether the track has started.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.6,
0017:       "density": 0.7,
0018:       "end_frac": 0.306,
0019:       "energy": 0.6,
0020:       "name": "First arc",
0021:       "notes": "Long first statement, F minor. Build to a peak at 1:40, pullback with dips to -20.9dB, rebuild to -4.9dB at 3:25. Flip the mode F min -> F maj at 2:00 on the same root. Climb in steps, never a smooth ramp.",
0022:       "role": "statement",
0023:       "start_frac": 0.008
0024:     },
0025:     {
0026:       "brightness": 0.25,
0027:       "density": 0.4,
0028:       "end_frac": 0.34,
0029:       "energy": 0.55,
0030:       "name": "Abyss + slam",
0031:       "notes": "The floor falls out (-25.9dB), then the loudest hit in the track arrives as near-pure sub-bass (centroid 444Hz) - a detonation under the silence, not a drop. 22.1dB swing in 15 seconds. This is the track's single most violent gesture; place it inside the quiet, not at a climax.",
0032:       "role": "fracture",
0033:       "start_frac": 0.306
0034:     },
0035:     {
0036:       "brightness": 0.55,
0037:       "density": 0.65,
0038:       "end_frac": 0.595,
0039:       "energy": 0.6,
0040:       "name": "Middle (relative oscillation)",
0041:       "notes": "Opens with a second dip cluster (-22.2dB), then the sustained E minor <-> G major relative major/minor oscillation, one side per ~30s for 2.5 minutes. The mode ambiguity IS the section - do not resolve it into one key.",
0042:       "role": "tension",
0043:       "start_frac": 0.34
0044:     },
0045:     {
0046:       "brightness": 0.2,
0047:       "density": 0.3,
0048:       "end_frac": 0.608,
0049:       "energy": 0.5,
0050:       "name": "Interlude (sub drop)",
0051:       "notes": "10.6 seconds. The top end leaves entirely - sub alone (centroid 594Hz, rolloff 1107Hz, ZCR 0.011). A breath of pure low end before the second stretch.",
0052:       "role": "contrast",
0053:       "start_frac": 0.595
0054:     },
0055:     {
0056:       "brightness": 0.6,
0057:       "density": 0.65,
0058:       "end_frac": 0.743,
0059:       "energy": 0.6,
0060:       "name": "Second stretch",
0061:       "notes": "Brightest ZCR in the track (0.222 at 8:50), but the floor still drops out (-20.7dB at 9:15). Peaks at -5.4dB around 10:20. Never let it feel safe.",
0062:       "role": "grind",
0063:       "start_frac": 0.608
0064:     },
0065:     {
0066:       "brightness": 0.2,
0067:       "density": 0.35,
0068:       "end_frac": 0.771,
0069:       "energy": 0.35,
0070:       "name": "Dark interlude",
0071:       "notes": "Second sub-surface passage: centroid 511-942Hz, rolloff 832-1785Hz, RMS down to -18.9dB. Short, dark, and quieter than the interlude before it.",
0072:       "role": "contrast",
0073:       "start_frac": 0.743
0074:     },
0075:     {
0076:       "brightness": 0.5,
0077:       "density": 0.7,
0078:       "end_frac": 0.992,
0079:       "energy": 0.65,
0080:       "name": "Final stretch",
0081:       "notes": "Key wanders at low confidence - let the harmony stay unresolved and unplaceable. Loudest sustained passage so far (mean -8.8dB in the last minute, peak -5.2dB at 13:35). The track gets louder as it goes; do not wind down.",
0082:       "role": "tension",
0083:       "start_frac": 0.771
0084:     },
0085:     {
0086:       "brightness": 0.15,
0087:       "density": 0.6,
0088:       "end_frac": 1.0,
0089:       "energy": 0.75,
0090:       "name": "Ending (loud dark stop)",
0091:       "notes": "Final 10 seconds hold -6.3dB mean while the spectrum collapses below 700Hz rolloff - loud AND dark at once. Hard stop at 850.5s on F#, a semitone off the F-minor home. No fade, no tail, no resolution. End loud, end dark, end wrong.",
0092:       "role": "finale",
0093:       "start_frac": 0.992
0094:     }
0095:   ],
0096:   "source_track": "YOLO SNIPES - DECEPTIVE PERCEPTIONS",
0097:   "status": "analyzed — 9 sections from features + transcript JSONs (single-pass synthesis, no audio heard), 2026-11-06; vocals UNCONFIRMED, probable Whisper hallucination - VAD-gated re-transcription needed before treating as vocal"
0098: }
```

### `app/src/main/assets/style_profiles/diagnostic_overload.json` (61 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "Two valleys, then one six-minute rising shelf. Intro quiet (-20.4dB mean), first statement -14.9dB, Valley I floor -26.0dB at 2:55, rebuild -15.4dB, Valley II sub-hole (centroid 281Hz at 5:20), then a long plateau 6:05-10:14 (mean -12.9dB) rising to peak 10:14-11:18 (mean -11.5dB, RMS max -10.2dB at 10:25). Outro holds peak level and closes with the track's loudest single peak (-0.9dB at 11:55), hard stop, no fade. No return to the opening key; the climax is the exit."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "sub",
0007:     "bpm": 129,
0008:     "drums": "four",
0009:     "mood": "dark",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "min"
0014:       ],
0015:       [
0016:         "{root+2}",
0017:         "min"
0018:       ]
0019:     ],
0020:     "progression_alt_third_toggle": [
0021:       [
0022:         "{root}",
0023:         "maj"
0024:       ],
0025:       [
0026:         "{root}",
0027:         "min"
0028:       ]
0029:     ],
0030:     "vocals": "present; refrain-driven, repetition ratio 0.711; same questions return three times over static harmony; voice enters 5.5s"
0031:   },
0032:   "harmony": {
0033:     "home_scale": "Eb natural minor opening (Eb F Gb Ab Bb Cb Db) with ambiguous third; whole-step lift to F natural minor (F G Ab Bb C Db Eb) at ~2:30, locked for 9.5 minutes, 19 consecutive key windows at 0.71-0.84 confidence; ends in F minor at full volume",
0034:     "progression_degrees": [
0035:       "i (Eb min, third ambiguous)",
0036:       "ii (F min, new home, permanent)"
0037:     ],
0038:     "signature_devices": [
0039:       "Third-ambiguity opening: both minor and major third of Eb present across the first 2 minutes; key detector flips maj/min at low confidence (0.45-0.53). Resolved by modulation, not by settling the third.",
0040:       "Whole-step key lift Eb minor -> F minor at ~2:30, inside the quietest valley (-26.0dB), then no further modulation for 9.5 minutes.",
0041:       "Two different valleys: Valley I is quiet (-26.0dB floor); Valley II is low (centroid 281Hz sub-hole at -23.5dB). Same job, different spectral means.",
0042:       "No leading tone, no dominant-function motion in key/chroma data; stasis after a single decision."
0043:     ]
0044:   },
0045:   "rhythm": {
0046:     "drum_pattern": "four",
0047:     "signature_devices": [
0048:       "129.2 BPM rock-stable the whole track; one 123.0 per-minute reading at 10:00-11:00 treated as estimator wobble (uncorroborated by downbeat grid).",
0049:       "Downbeat grid: 378 downbeats, mean interval 1.892s (126.9 BPM for 4-beat bars, within tracker tolerance of 129.2). Grid never drops out, never shifts - no half-time, no accelerando.",
0050:       "Drum pattern inside the bar (kick/snare/hats/swing) NOT established by feature data - see report Honest Limits; 'four' is a generative prescription, not a measured claim."
0051:     ]
0052:   },
0053:   "tempo": {
0054:     "feel": "Locked grid at 129.2 BPM; the grid holds still so harmony and dynamics can be measured against it. No tempo change, no grid dropout, no accelerando. The rhythmic statement is steadiness itself.",
0055:     "global_bpm": 129.2
0056:   },
0057:   "timbre": {
0058:     "palette_notes": "Sub-only opening (centroid 309Hz, rolloff 402Hz at 0:00) filling to 1700-2850Hz in loud sections; track mean centroid 1937Hz (darker than track 02's 2433Hz). Spectral floor is Valley II: centroid 281Hz, bandwidth 521Hz, rolloff 418Hz, ZCR 0.0132 at 5:20 - near-sub-only. Close is the noisiest moment: final window centroid 3496Hz, rolloff 7497Hz, ZCR 0.201 - ends on a bright noise burst, not warmth. MFCC palette stable across the plateau (MFCC2 ~85-105 from 4:00 onward)."
0059:   },
0060:   "track": "YOLO SNIPES - DIAGNOSTIC OVERLOAD (INTERNALISM track 01, 12:02.9)"
0061: }
```

### `app/src/main/assets/style_profiles/diagnostic_overload_template.json` (88 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "Lock-in as form: open with the tonic's third in doubt, lift the whole track a step into a new minor key inside the quietest valley, then refuse to modulate again for nine minutes. Two different valleys (one quiet, one low), then a six-minute rising plateau that never comes back down, closing with the loudest peak in the track as the exit.",
0003:   "name": "diagnostic_overload",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.2,
0007:       "density": 0.3,
0008:       "end_frac": 0.067,
0009:       "energy": 0.25,
0010:       "name": "Intro",
0011:       "notes": "Sub-only opening (centroid ~309 Hz, rolloff ~402 Hz). Sparse, low. Vocals enter at 5.5 s. Let the spectrum fill in fast once the voice arrives.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.55,
0017:       "density": 0.7,
0018:       "end_frac": 0.194,
0019:       "energy": 0.6,
0020:       "name": "First statement",
0021:       "notes": "Eb minor with ambiguous third — both minor and major third present, key detector flipping at low confidence. Energy rises sharply around 0:35 (-21.4 to -16.0 dB) and holds.",
0022:       "role": "statement",
0023:       "start_frac": 0.067
0024:     },
0025:     {
0026:       "brightness": 0.35,
0027:       "density": 0.3,
0028:       "end_frac": 0.258,
0029:       "energy": 0.2,
0030:       "name": "Valley I",
0031:       "notes": "The dynamic floor: -26.0 dB at 2:55. The whole-step lift to F minor happens inside this valley, almost unnoticed. Quiet emptiness.",
0032:       "role": "contrast",
0033:       "start_frac": 0.194
0034:     },
0035:     {
0036:       "brightness": 0.55,
0037:       "density": 0.65,
0038:       "end_frac": 0.44,
0039:       "energy": 0.55,
0040:       "name": "Rebuild",
0041:       "notes": "F minor consolidates; chroma top C/F/Ab. Steady climb back to -13 to -15 dB. The new key is now home — do not modulate again.",
0042:       "role": "tension",
0043:       "start_frac": 0.258
0044:     },
0045:     {
0046:       "brightness": 0.15,
0047:       "density": 0.25,
0048:       "end_frac": 0.505,
0049:       "energy": 0.3,
0050:       "name": "Valley II (sub-hole)",
0051:       "notes": "Low emptiness, not quiet emptiness: centroid collapses to 281 Hz at 5:20, near-sub-only. The spectral bottom of the track.",
0052:       "role": "fracture",
0053:       "start_frac": 0.44
0054:     },
0055:     {
0056:       "brightness": 0.6,
0057:       "density": 0.8,
0058:       "end_frac": 0.85,
0059:       "energy": 0.75,
0060:       "name": "Long plateau",
0061:       "notes": "Six-minute rising shelf, mean -12.9 dB climbing toward -11 dB. No dips, no cliffs — tension is duration, not contrast. Do not break it up.",
0062:       "role": "grind",
0063:       "start_frac": 0.505
0064:     },
0065:     {
0066:       "brightness": 0.65,
0067:       "density": 0.9,
0068:       "end_frac": 0.938,
0069:       "energy": 0.95,
0070:       "name": "Peak",
0071:       "notes": "Loudest sustained passage: mean -11.5 dB, RMS max -10.2 dB at 10:25. Hold near the maximum — the peak is a shelf, not a spike.",
0072:       "role": "climax",
0073:       "start_frac": 0.85
0074:     },
0075:     {
0076:       "brightness": 0.7,
0077:       "density": 0.7,
0078:       "end_frac": 1.0,
0079:       "energy": 0.85,
0080:       "name": "Outro",
0081:       "notes": "Do not wind down. Loudest single peak (-0.9 dB) lands at 11:55, final window is the brightest/noisiest in the track, then a hard stop. Ends in F minor at full volume, mid-sentence.",
0082:       "role": "finale",
0083:       "start_frac": 0.938
0084:     }
0085:   ],
0086:   "source_track": "YOLO SNIPES - DIAGNOSTIC OVERLOAD (INTERNALISM track 01, 12:02.9)",
0087:   "status": "analyzed — 8 sections from segments_suggested + 5s RMS + chroma/key_30s + spectral_5s, 2026-11-06"
0088: }
```

### `app/src/main/assets/style_profiles/digital_house_of_cards.json` (71 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "Hold, fracture, collapse, rebuild louder. Near-silence intro (-49.1dB), entry -18.9dB, stable Eb-minor main body -14.2dB, fracture hole -22.0dB at 4:10, collapse valley -24.5dB at 5:05 (31s), then a 4+ minute rebuild climbing past the original level to the track maximum in the final 30s: RMS -8.7dB at 9:20, peak -1.4dB at 9:00. Crisis at 55% runtime; climax is the ending. Nominal dynamic range 40.4dB is set by the silent first window; working range excluding it is 15.8dB."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "sub",
0007:     "bpm": 136,
0008:     "drums": "four",
0009:     "mood": "dark",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "min"
0014:       ],
0015:       [
0016:         "{root-2}",
0017:         "min"
0018:       ],
0019:       [
0020:         "{root-2}",
0021:         "min"
0022:       ],
0023:       [
0024:         "{root+3}",
0025:         "min"
0026:       ]
0027:     ],
0028:     "progression_alt_third_toggle": [
0029:       [
0030:         "{root-2}",
0031:         "maj"
0032:       ],
0033:       [
0034:         "{root-2}",
0035:         "min"
0036:       ]
0037:     ],
0038:     "vocals": "present and central; repetition ratio 0.887 (highest on the album so far); refrains: 'Never had a voice / Until the voltage entered', 'A lost thing can be found' x3, 'I didn't get the breaks' x6 inside the collapse valley; voice enters 7.6s"
0039:   },
0040:   "harmony": {
0041:     "home_scale": "Eb natural minor (Eb F Gb Ab Bb Cb Db), stable 1:00-4:30 at 0.75-0.82 confidence; whole-step collapse to C# natural minor (C# D# E F# G# A B) at ~5:00; back half oscillates C# minor / G# minor with C# major flashes (0.846 at 6:30, 0.722 at 8:00); ends on C# minor, a whole step below the opening key",
0042:     "progression_degrees": [
0043:       "i (Eb min, stable arch)",
0044:       "vii (C# min, collapse)",
0045:       "i-v oscillation in C# min with major flashes"
0046:     ],
0047:     "signature_devices": [
0048:       "Opening third-ambiguity on Eb: D# maj (0.73-0.74) flips to D# min (0.816) at 1:00.",
0049:       "Collapse as key change: whole-step drop Eb minor -> C# minor inside the quietest valley (-24.5dB at 5:05); modulation and dynamic floor coincide.",
0050:       "Back-half ambiguity unresolved by correlation data: C#/G# oscillation reads as either i-v motion with relative-major lifts or a third-toggle vamp on C# (C# min <-> C# maj). Both readings fit; do not force one.",
0051:       "Opening key never returns; track ends a whole step below where it started."
0052:     ]
0053:   },
0054:   "rhythm": {
0055:     "drum_pattern": "four",
0056:     "signature_devices": [
0057:       "136.0 BPM verified by downbeat grid: 313 downbeats, mean interval 1.769s (135.6 BPM for 4-beat bars). Alternating 129.2 per-minute readings treated as estimator wobble.",
0058:       "First downbeat lands late at 11.19s, after a near-silent opening window - the grid is earned by withholding it.",
0059:       "Grid steady once established (intervals 1.67-1.90s); no half-time, no accelerando.",
0060:       "Drum pattern inside the bar (kick/snare/hats/swing) NOT established by feature data - see report Honest Limits; 'four' is a generative prescription, not a measured claim."
0061:     ]
0062:   },
0063:   "tempo": {
0064:     "feel": "136 BPM, steady grid with a late first downbeat. The tempo does not move; the structure moves around it. The collapse and rebuild are dynamic and harmonic events, not rhythmic ones.",
0065:     "global_bpm": 136.0
0066:   },
0067:   "timbre": {
0068:     "palette_notes": "Brightest track so far: mean centroid 2433Hz (vs 1937Hz for track 01); main body 2400-3200Hz, rolloff up to 7234Hz, ZCR up to 0.1776. Fracture darkens first (centroid ~1400-1800Hz at 4:00-4:25) before the level collapses. Ending signature: spectrum collapses into the low end (centroid 618Hz, rolloff 1162Hz, ZCR 0.0115 at 9:15) WHILE level peaks (-8.7dB RMS) - loud and low at once, the track sinks instead of fading. MFCC2 shifts per section (60-90 bright body, 120+ fracture, 140-160 low ending) - real palette change at each turn."
0069:   },
0070:   "track": "YOLO SNIPES - DIGITAL HOUSE OF CARDS (INTERNALISM track 02, 9:27.0)"
0071: }
```

### `app/src/main/assets/style_profiles/digital_house_of_cards_template.json` (68 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "Hold, fracture, collapse, rebuild louder: give the listener four and a half minutes of stability in one minor key, warn them with a hole a minute before the break, drop the whole track a step into a new minor key inside the quietest valley, repeat one line six times in the wreckage, then rebuild past the original level and end at the track maximum — low and loud, sinking instead of fading.",
0003:   "name": "digital_house_of_cards",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.1,
0007:       "density": 0.05,
0008:       "end_frac": 0.013,
0009:       "energy": 0.05,
0010:       "name": "Near-silence intro",
0011:       "notes": "A void, not a fade-in: one window at -49.1 dB, peak -31.1 dB. Withhold the grid — first downbeat doesn't land until 11.19 s.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.6,
0017:       "density": 0.5,
0018:       "end_frac": 0.168,
0019:       "energy": 0.4,
0020:       "name": "Entry",
0021:       "notes": "Vocals from 7.6 s. Centroid climbs to 2600-3178 Hz by 0:35-0:55. Eb minor, third ambiguous at first (maj flips to min at 1:00).",
0022:       "role": "statement",
0023:       "start_frac": 0.013
0024:     },
0025:     {
0026:       "brightness": 0.75,
0027:       "density": 0.75,
0028:       "end_frac": 0.425,
0029:       "energy": 0.65,
0030:       "name": "Main body I",
0031:       "notes": "The stable arch: mean -14.2 dB, centroid 2400-3100 Hz, Eb minor locked at 0.75-0.82 confidence. Hold it long — the stability is what makes the collapse read.",
0032:       "role": "statement",
0033:       "start_frac": 0.168
0034:     },
0035:     {
0036:       "brightness": 0.4,
0037:       "density": 0.6,
0038:       "end_frac": 0.501,
0039:       "energy": 0.55,
0040:       "name": "Fracture",
0041:       "notes": "The warning hole: RMS -22.0 dB at 4:10 with centroid down ~1000 Hz to ~1400 Hz. The structure weakens before the level proves it. Spectral darkening first, level second.",
0042:       "role": "tension",
0043:       "start_frac": 0.425
0044:     },
0045:     {
0046:       "brightness": 0.35,
0047:       "density": 0.3,
0048:       "end_frac": 0.557,
0049:       "energy": 0.15,
0050:       "name": "Collapse",
0051:       "notes": "31 seconds, mean -20.5 dB, floor -24.5 dB at 5:05. Key drops a whole step to C# minor inside the valley. One line repeated six times ('I didn't get the breaks', 5:01-5:18) — the voice stutters where the structure breaks.",
0052:       "role": "fracture",
0053:       "start_frac": 0.501
0054:     },
0055:     {
0056:       "brightness": 0.45,
0057:       "density": 0.85,
0058:       "end_frac": 1.0,
0059:       "energy": 0.9,
0060:       "name": "Rebuild to loudest ending",
0061:       "notes": "4+ minutes climbing past the pre-collapse level. C#/G# oscillation with major flashes. Track maximum in the final 30 s (RMS -8.7 dB, peak -1.4 dB) while the spectrum sinks into the low end (centroid 618 Hz at 9:15). Hard stop at 9:27 — heavy, not bright.",
0062:       "role": "climax",
0063:       "start_frac": 0.557
0064:     }
0065:   ],
0066:   "source_track": "YOLO SNIPES - DIGITAL HOUSE OF CARDS (INTERNALISM track 02, 9:27.0)",
0067:   "status": "analyzed — 6 sections from segments_suggested + 5s RMS + chroma/key_30s + spectral_5s, 2026-11-06"
0068: }
```

### `app/src/main/assets/style_profiles/geometry_of_belief.json` (59 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "One long plateau with potholes, loudest last. Db-major opening builds to Peak A at 3:00-5:00 (max 5s RMS -9.1dB at 4:50, peak -0.8dB at 3:15), then a long bright valley 5:00-8:40 (mean -16.1dB in its first minute, F minor), a rebuild 8:40-11:36, and a finale that inverts the album's other ending: deepest dip in the track (-19.8dB at 11:40) immediately before the loudest sustained passage in the piece (11:45-12:23, mean ~-10.0dB), then a hard stop at 12:23.0 at -9.3dB with no fade and no coda. Climax is the last thing that happens."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "sub",
0007:     "bpm": 108,
0008:     "drums": "four",
0009:     "mood": "dark",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "maj"
0014:       ],
0015:       [
0016:         "{iii}",
0017:         "min"
0018:       ],
0019:       [
0020:         "{V}",
0021:         "maj"
0022:       ]
0023:     ],
0024:     "progression_note": "One collection only (Db major / F natural minor). Tonicization drifts Db -> F minor -> Ab major across the track; no modulation, no chord leaves the collection."
0025:   },
0026:   "harmony": {
0027:     "home_scale": "Db major collection (Db Eb F Gb Ab Bb C); tonicized in turn as Db major (0:00-3:00), F natural minor (5:00-8:40), Ab major (9:00-12:23)",
0028:     "progression_degrees": [
0029:       "I",
0030:       "iii",
0031:       "V"
0032:     ],
0033:     "signature_devices": [
0034:       "One-collection tonicization drift: hold seven pitch classes for the whole track and move the tonic Db -> F min -> Ab maj. Tension from the tonic drifting, not functional motion. Naive key detectors report this as five modulations; it is one collection with three tonics.",
0035:       "F-minor stasis in the valley: nine consecutive 30s key windows read F min (5:00-8:30), F chroma 0.67-0.71, the strongest single pitch-class dominance in the track.",
0036:       "Ab-major close: G# chroma rises 0.66 -> 0.77 -> 0.79 across the rebuild and finale; final key window flips maj->min on a static Ab (detector relabeling, not an event).",
0037:       "No third-toggle vamp (unlike ARTIFICIAL INSTRUMENTS): F holds 0.67-0.71 through the middle while E never exceeds 0.44. Ambiguity is which note is home, not whether the third is major or minor.",
0038:       "No leading tones, no V-i cadences observable; ends ambiguously on the Ab major/minor shadow."
0039:     ]
0040:   },
0041:   "rhythm": {
0042:     "drum_pattern": "four",
0043:     "signature_devices": [
0044:       "Rock-stable bar grid: 333 onsets, mean spacing 2.236s (one 4-beat bar at 107.7 BPM), no drift, no tempo change anywhere. Per-minute estimator's 143.6 BPM reading for the first three minutes is a 4:3 artifact against constant bar spacing.",
0045:       "Hole before the slam: deepest dip in the track (-19.8dB at 11:40) immediately before the loudest sustained passage (-9.3dB at 11:45), a 10.5dB jump in one 5s step.",
0046:       "Pothole dynamics: 12 windows at -17dB or below scattered across the whole track; the floor never establishes itself. Dips cluster at structural turns (10:40 before the finale, 5:45-6:30 inside the valley).",
0047:       "No silence anywhere: quietest window is -19.8dB. Dips are holes, not voids.",
0048:       "Kick pattern, backbeat, and hats are NOT determinable from the available data (bar-resolution onsets only); do not invent them."
0049:     ]
0050:   },
0051:   "tempo": {
0052:     "feel": "Grid-locked at 107.7 BPM, no drift, no half-time switch, no accelerando. Bar spacing identical in the first and last minute (within 0.01s). Felt-pulse subdivision (107.7 vs half-time vs the detector's spurious 143.6) is not resolvable from bar onsets alone.",
0053:     "global_bpm": 107.7
0054:   },
0055:   "timbre": {
0056:     "palette_notes": "Bright throughout: centroid mean 3245Hz (range 1606-4054Hz), bandwidth mean 2860Hz, rolloff mean 6575Hz (max 8025Hz at 8:55), ZCR mean 0.12 (max 0.239 at 9:05). Valley is the brightest part (centroid 3449-3468Hz, ZCR 0.153-0.154 at 5:00-11:36) while sitting at -15 to -16dB: emptiness reads thin and noisy, not dark. Finale darkens in stages (centroid mean 2514Hz at 11:36-12:23) and collapses only in the final 5s window (centroid 1606Hz, rolloff 3855Hz, ZCR 0.033, anomalous MFCC frame MFCC1 -164.2). No sub-bass coda, no lowpass execution: the ending is a loudness event, not a timbral one. Loudest single window peaks at -0.8dB (3:15)."
0057:   },
0058:   "track": "YOLO SNIPES - GEOMETRY OF BELIEF (track 11, INTERNALISM)"
0059: }
```

### `app/src/main/assets/style_profiles/geometry_of_belief_template.json` (68 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "One collection, three corners, loudest last: hold the Db-major collection for the whole track and drift the tonic Db -> F minor -> Ab major, put the loudest stretch early (3:00-5:00) as the first corner, spend the middle in a long bright valley, then punch the deepest hole in the track five seconds before the loudest sustained passage and stop at full volume with no coda. The climax is the last thing that happens.",
0003:   "name": "geometry_of_belief",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.5,
0007:       "density": 0.4,
0008:       "end_frac": 0.044,
0009:       "energy": 0.45,
0010:       "name": "Intro",
0011:       "notes": "Sparse statement of the collection. One early dip to -19.6dB at 0:15 — the hole device, previewed small. Centroid ~2933Hz.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.5,
0017:       "density": 0.7,
0018:       "end_frac": 0.242,
0019:       "energy": 0.7,
0020:       "name": "Opening statement (Db major)",
0021:       "notes": "Db major, the most confident key stretch in the track (C# maj 0.80-0.93). Steady build; the second minute is the loudest of the opening (-11.2dB). Grid-locked, no tempo drift.",
0022:       "role": "statement",
0023:       "start_frac": 0.044
0024:     },
0025:     {
0026:       "brightness": 0.6,
0027:       "density": 0.9,
0028:       "end_frac": 0.404,
0029:       "energy": 0.85,
0030:       "name": "Peak A",
0031:       "notes": "Loudest stretch before the finale: max 5s RMS -9.1dB at 4:50, peak -0.8dB at 3:15. Keys churn through the collection's labels at low confidence (0.64-0.72) — the least settled harmony, at the loudest level. This is a corner, not the climax.",
0032:       "role": "statement",
0033:       "start_frac": 0.242
0034:     },
0035:     {
0036:       "brightness": 0.7,
0037:       "density": 0.45,
0038:       "end_frac": 0.7,
0039:       "energy": 0.4,
0040:       "name": "Valley (F minor)",
0041:       "notes": "Quietest sustained stretch (first minute mean -16.1dB) and the brightest timbre in the track (centroid ~3449Hz, ZCR ~0.153). F minor held stable — nine straight key windows, F chroma 0.67-0.71. Deep dips cluster at 5:45-6:30 (-17.0 to -17.7dB). Emptiness reads thin and noisy, not dark.",
0042:       "role": "contrast",
0043:       "start_frac": 0.404
0044:     },
0045:     {
0046:       "brightness": 0.7,
0047:       "density": 0.6,
0048:       "end_frac": 0.937,
0049:       "energy": 0.55,
0050:       "name": "Rebuild (Ab major)",
0051:       "notes": "Tonicization completes toward Ab: G# chroma 0.66 rising to 0.77. Dips keep the floor unstable (-17.1, -17.9dB at 9:00-9:05; -19.0dB at 10:40 just before the finale). Never settles, but never collapses either.",
0052:       "role": "tension",
0053:       "start_frac": 0.7
0054:     },
0055:     {
0056:       "brightness": 0.35,
0057:       "density": 0.9,
0058:       "end_frac": 1.0,
0059:       "energy": 1.0,
0060:       "name": "Finale (hole + slam)",
0061:       "notes": "Deepest dip in the track (-19.8dB at 11:40), then the loudest sustained passage in the piece (11:45-12:23, -9.3 to -10.9dB, mean ~-10.0dB). Final 5s window darkens hard (centroid 1606Hz, rolloff 3855Hz, ZCR 0.033). Hard stop at 12:23.0 at -9.3dB — a stomp, not a fade, no coda, no comedown.",
0062:       "role": "finale",
0063:       "start_frac": 0.937
0064:     }
0065:   ],
0066:   "source_track": "YOLO SNIPES - GEOMETRY OF BELIEF (track 11, INTERNALISM)",
0067:   "status": "analyzed — 6 sections from features + transcript JSONs (dynamics, tempo, harmony/chroma, timbre, transcription reliability), 2026-11-06. Section boundaries interpretive: segment detector found only 32.9, 298.5, 300.9, 312.8, 696.4, 705.1s; remaining lines drawn where RMS, key_30s, and chroma_10s move together."
0068: }
```

### `app/src/main/assets/style_profiles/ghost_riots.json` (71 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "One long slow climb, not arches: intro floor (-22.7dB mean) -> mid-level body plateau (-17.2 to -17.6dB, pitted with drop-outs incl. -22.7dB at 3:30) -> loudest sustained climax plateau 6:00-7:20 (-13.3dB mean, -11.5dB RMS at 7:10) -> volatile 20s valley 7:20-7:41 (RMS whips -19.6/-11.7/-22.2/-20.8dB) -> loud final body 7:41-8:36 (-13.5dB mean) -> 10s dim-out to -15.8dB. Loudest sustained material sits at 68-98% of runtime. Sharpest gesture: track's loudest transient (-0.5dBFS peak at 7:25) lands INSIDE the darkest, quietest passage, not in the loud plateau."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "sub",
0007:     "bpm": 185,
0008:     "drums": "four",
0009:     "mood": "dark",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "min"
0014:       ],
0015:       [
0016:         "{bVI}",
0017:         "maj"
0018:       ],
0019:       [
0020:         "{bIII}",
0021:         "maj"
0022:       ]
0023:     ],
0024:     "progression_alt_modal_rotation": [
0025:       [
0026:         "{root}",
0027:         "min"
0028:       ],
0029:       [
0030:         "{bVI}",
0031:         "maj"
0032:       ],
0033:       [
0034:         "{rel_maj}",
0035:         "maj"
0036:       ]
0037:     ]
0038:   },
0039:   "harmony": {
0040:     "home_scale": "G# natural minor (G# A# B C# D# E F#); read as G# min in 14/18 key windows, confidence up to 0.865; tonic never abandoned, final window G# min 0.647",
0041:     "progression_degrees": [
0042:       "i",
0043:       "VI",
0044:       "III"
0045:     ],
0046:     "signature_devices": [
0047:       "Modal rotation inside one collection: detector flips G# min -> E maj (1:30, 0.683) -> B maj (2:30, 0.512) but all three are the same seven notes - the label rotates, the notes don't. No modulation in 8:46.",
0048:       "No third-toggle vamp (unlike ARTIFICIAL INSTRUMENTS): ambiguity is modal, not intervallic.",
0049:       "bVI lift: E major (bVI) surfaces at 1:30 with chroma E 0.55 > G# 0.46, then releases back to minor.",
0050:       "Ends at home: final key window G# min, no refusal of resolution - the refusal here is that nothing ever left."
0051:     ]
0052:   },
0053:   "rhythm": {
0054:     "drum_pattern": "four",
0055:     "signature_devices": [
0056:       "Fast bar grid: 397 downbeats, median bar 1.30s, x4 = 184.6 BPM global. Listed beat_times are bars, not beats (1588 = 397 x 4).",
0057:       "Tempo arch, not lock: ~179 BPM (first minute, bar 1.34s) -> ~192 BPM (5:00-7:20, bar 1.25s) -> ~173 BPM (final minute, bar 1.39s), ~+/-6%. Speed into the climax plateau, relax out of it.",
0058:       "Endurance as form: 7 minutes (0:19-7:20) with no detected structural boundary - one body, pitted with drop-outs, never breaking.",
0059:       "Drop-outs as punctuation: deepest mid-track dip -22.7dB at 3:30 (peak -7.7, a real cut-out); scattered -19dB windows through the body.",
0060:       "Stab inside the murk: loudest transient -0.5dBFS at 7:25 inside the darkest passage (centroid 1130Hz, RMS -22.2dB a window later) - peak and RMS tell opposite stories."
0061:     ]
0062:   },
0063:   "tempo": {
0064:     "feel": "Fast bar grid with a breathing tempo arch: ~179 BPM early, ~192 BPM into the climax plateau, ~173 BPM easing out. Per-minute estimator disagrees (117.5 early, 129.2 mid, 172.3 last minute), so absolute BPM is estimator-dependent; the arch shape from the downbeat grid is the trustworthy part. Drum pattern, backbeat and swing unobserved from features - do not invent.",
0065:     "global_bpm": 184.6
0066:   },
0067:   "timbre": {
0068:     "palette_notes": "One bright plateau held ~7 minutes: centroid ~2800-2900Hz, bandwidth ~2700-3000Hz, rolloff ~5900-6200Hz, ZCR 0.08-0.17 (max 0.1739 at 2:25) - bright, broad, moderately noisy, far from near-white shrapnel (ARTIFICIAL INSTRUMENTS ZCR 0.505). Two dark islands only: intro (centroid ~1666Hz, rolloff ~3346Hz, MFCC1 -281.42) and the 7:20-7:30 valley (centroid 1130-1153Hz, bandwidth 1315-1653Hz, rolloff 1948-2178Hz, ZCR 0.035-0.066, MFCC1 -245.01). Outro dims over 10s: centroid 2071 -> 1378Hz, rolloff 4395 -> 2835Hz. No band-energy or stereo data in this pass - no sub-bass or width claims."
0069:   },
0070:   "track": "YOLO SNIPES - GHOST RIOTS (INTERNALISM track 09)"
0071: }
```

### `app/src/main/assets/style_profiles/ghost_riots_template.json` (78 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "Accumulation-as-form: one continuous body that refuses to section itself, growing slowly louder and brighter over seven unbroken minutes, until the disturbance concentrates into twenty seconds of dark narrow murk at 7:20 — inside which lands the track's loudest transient. Then a loud return and a ten-second dim-out, ending at home in G# minor. The ghost doesn't arrive; it accumulates.",
0003:   "name": "ghost_riots",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.24,
0007:       "density": 0.3,
0008:       "end_frac": 0.0363,
0009:       "energy": 0.19,
0010:       "name": "Intro",
0011:       "notes": "Quietest and darkest in the track (RMS mean -22.7dB, floor -25.3dB at 0:00; centroid ~1666Hz; MFCC1 -281.42). Muffled opening; the brightness step at ~0:20 is the real start.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.76,
0017:       "density": 0.7,
0018:       "end_frac": 0.3799,
0019:       "energy": 0.59,
0020:       "name": "Body I (first statement)",
0021:       "notes": "Brightness steps up at ~0:20 (centroid ~2828Hz) and stays there. First statement of the groove on the long bright plateau. Tempo ~179 BPM.",
0022:       "role": "statement",
0023:       "start_frac": 0.0363
0024:     },
0025:     {
0026:       "brightness": 0.77,
0027:       "density": 0.65,
0028:       "end_frac": 0.6838,
0029:       "energy": 0.56,
0030:       "name": "Body II (pitted plateau)",
0031:       "notes": "Same plateau, pitted with drop-outs: deepest mid-track dip -22.7dB at 3:30 (peak -7.7, a real cut-out), -19.8/-20.2dB at 5:15-5:20. Never settles, never breaks. Modal rotation: E maj label at 1:30, B maj at 2:30, same seven notes throughout.",
0032:       "role": "grind",
0033:       "start_frac": 0.3799
0034:     },
0035:     {
0036:       "brightness": 0.6,
0037:       "density": 0.9,
0038:       "end_frac": 0.8363,
0039:       "energy": 0.87,
0040:       "name": "Climax plateau",
0041:       "notes": "Loudest sustained section (RMS mean -13.3dB, -11.5dB at 7:10). Tempo at its fastest here (~192 BPM). No second climax follows — this IS the peak, and the track stays loud after it.",
0042:       "role": "climax",
0043:       "start_frac": 0.6838
0044:     },
0045:     {
0046:       "brightness": 0.32,
0047:       "density": 0.4,
0048:       "end_frac": 0.8751,
0049:       "energy": 0.49,
0050:       "name": "The valley (ghost passage)",
0051:       "notes": "Twenty seconds of dark narrow murk (centroid 1130-1153Hz, bandwidth 1315-1653Hz) that still contains the track's loudest transient (-0.5dBFS peak at 7:25). RMS whips -19.6/-11.7/-22.2/-20.8dB across four windows — the most volatile passage in the track. Two-staged: dark first (7:20-7:30), then bright-but-quiet.",
0052:       "role": "fracture",
0053:       "start_frac": 0.8363
0054:     },
0055:     {
0056:       "brightness": 0.67,
0057:       "density": 0.85,
0058:       "end_frac": 0.9805,
0059:       "energy": 0.86,
0060:       "name": "Final body (loud return)",
0061:       "notes": "Loud return after the disturbance (RMS mean -13.5dB, -11.6dB at 8:25), brightness back to ~2641Hz. The track re-attains climax level and holds it for nearly a minute — the valley changed nothing.",
0062:       "role": "aftermath",
0063:       "start_frac": 0.8751
0064:     },
0065:     {
0066:       "brightness": 0.26,
0067:       "density": 0.35,
0068:       "end_frac": 1.0,
0069:       "energy": 0.69,
0070:       "name": "Outro (dim-out)",
0071:       "notes": "Ten-second spectral collapse: centroid 2071 -> 1378Hz, rolloff 4395 -> 2835Hz, ~4dB pullback to -15.8dB. No hard cut, no silence. Ends on the tonic (G# min, 0.647) — the track recedes, it doesn't stop.",
0072:       "role": "finale",
0073:       "start_frac": 0.9805
0074:     }
0075:   ],
0076:   "source_track": "YOLO SNIPES - GHOST RIOTS (INTERNALISM track 09)",
0077:   "status": "analyzed — 7 sections from features + transcript JSONs (dynamics, tempo, harmony, timbre, segments), 2026-11-06"
0078: }
```

### `app/src/main/assets/style_profiles/how_to_love.json` (66 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "One long plateau, then the turn: bright C# major verse for 4:30, an 8s dropout, a short peak burst, a 90s valley where the key turns to G# minor, a rebuild, and a finale climb that is the loudest passage in the track (-9.9dB RMS at 555s) and ends at full volume (-10.2dB) with no fade. No post-climax valley, no comedown. The voice asks the question for 7 minutes (ends 497.3s) and the last 87s answer it instrumentally, louder than the voice ever was."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "root-driven low end, darkens as the track gets louder (centroid falls to ~2520Hz in the finale)",
0007:     "bpm": 144,
0008:     "drums": "four",
0009:     "mood": "yearning, bright-to-dark",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "maj"
0014:       ],
0015:       [
0016:         "{IV}",
0017:         "maj"
0018:       ],
0019:       [
0020:         "{V}",
0021:         "maj"
0022:       ]
0023:     ],
0024:     "progression_alt_minor_turn": [
0025:       [
0026:         "{v}",
0027:         "min"
0028:       ],
0029:       [
0030:         "{VI}",
0031:         "maj"
0032:       ]
0033:     ]
0034:   },
0035:   "harmony": {
0036:     "home_scale": "C# major (C# D# F F# G# A# C) for 0-270s, I-IV-V; then G# natural minor (G# A# B C# D# E F#) with E-major VI alternation to the end; tonic C# demoted to IV of the new minor home and never returns",
0037:     "progression_degrees": [
0038:       "I",
0039:       "IV",
0040:       "V",
0041:       "i",
0042:       "VI"
0043:     ],
0044:     "signature_devices": [
0045:       "Major-to-minor turn at the valley: confident C# major (key conf. 0.73-0.95) flips to G# minor at exactly 270s, the moment the RMS valley begins. The key change IS the breakdown.",
0046:       "i-VI vamp in the second half: G# min <-> E maj alternation, detector flipping at low confidence (0.59-0.71) because the triads share two tones (E-G#-B vs G#-B-D#). Tension via ambiguity, not cadence.",
0047:       "No V-i cadence anywhere in the second half; ends in i-VI ambiguity, not on a tonic arrival."
0048:     ]
0049:   },
0050:   "rhythm": {
0051:     "drum_pattern": "four",
0052:     "signature_devices": [
0053:       "Four-on-the-floor grid at 143.6 BPM, verified by downbeat spacing ~1.65s; first downbeat at 21.55s, opening ~21s beatless.",
0054:       "One 8s dropout at 220-230s (-19.7dB at 225s), bracketed by segment boundaries 221.6/229.6s, placed at the end of the vocal verse as a full stop before the peak burst.",
0055:       "Per-minute 112.3 BPM misread at 300-360s is a tracker artifact in the sparse valley, not a tempo change; downbeat spacing holds."
0056:     ]
0057:   },
0058:   "tempo": {
0059:     "feel": "four-on-the-floor at 143.6 BPM, rock-stable; long steady verse plateau (~-15dB RMS for 2 minutes), then a clean monotonic finale ramp from 468s to the track maximum. No swing or tempo-change claims supported by the data.",
0060:     "global_bpm": 143.6
0061:   },
0062:   "timbre": {
0063:     "palette_notes": "Mid-bright: mean centroid 2802Hz, rolloff 5818Hz, ZCR 0.111. Darkest at the start (centroid 1151Hz, rolloff 2192Hz at 5s), brightest in the verse (3721Hz at 130s) and in the valley (per-minute means ~3250Hz at 300-360s) - the quietest section is among the brightest, i.e. exposed not muffled. Finale darkens to ~2520Hz while getting louder: low-end weight takes over once the voice leaves."
0064:   },
0065:   "track": "YOLO SNIPES - HOW TO LOVE (INTERNALISM track 03)"
0066: }
```

### `app/src/main/assets/style_profiles/how_to_love_template.json` (78 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "A love song that is not a ballad: a bright major-key verse with a plain-spoken voice for 4:30, then the key and the floor fall out together at 4:30 (C# major -> G# minor at the valley), a rebuild, and a finale that ends louder than it starts with the voice gone — the machine answering the question at full volume, without words.",
0003:   "name": "how_to_love",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.3,
0007:       "density": 0.25,
0008:       "end_frac": 0.0737,
0009:       "energy": 0.25,
0010:       "name": "Intro",
0011:       "notes": "Quietest window in the track (-23.8dB at 0s), dark and muffled (centroid 1151Hz at 5s), level climbs to -13.8dB by 20s. No downbeat until 21.55s, no vocals. Sparse, patient.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.65,
0017:       "density": 0.6,
0018:       "end_frac": 0.38,
0019:       "energy": 0.45,
0020:       "name": "Verse A (vocals)",
0021:       "notes": "Vocals enter at 43.2s. C# major I-IV-V, key confidence 0.73-0.95. RMS holds a ~-15dB plateau for three minutes — the steadiest stretch in the track. Brightest timbre at 130s (centroid 3721Hz). Let it sit; the steadiness is the point.",
0022:       "role": "statement",
0023:       "start_frac": 0.0737
0024:     },
0025:     {
0026:       "brightness": 0.5,
0027:       "density": 0.15,
0028:       "end_frac": 0.394,
0029:       "energy": 0.15,
0030:       "name": "Dropout",
0031:       "notes": "One 8s hole (-19.7dB at 225s) at the end of the vocal verse. A full stop, not a breakdown — it separates the song's two halves.",
0032:       "role": "fracture",
0033:       "start_frac": 0.38
0034:     },
0035:     {
0036:       "brightness": 0.55,
0037:       "density": 0.8,
0038:       "end_frac": 0.4623,
0039:       "energy": 0.8,
0040:       "name": "Peak burst",
0041:       "notes": "Slam back to -12.2dB at 235s, loudest pre-finale window -10.3dB at 260s. Short — 40 seconds — a burst, not a drop that settles.",
0042:       "role": "statement",
0043:       "start_frac": 0.394
0044:     },
0045:     {
0046:       "brightness": 0.7,
0047:       "density": 0.3,
0048:       "end_frac": 0.6166,
0049:       "energy": 0.3,
0050:       "name": "Valley + key turn",
0051:       "notes": "C# major -> G# minor at 270s, exactly as the level bottoms. Deepest sustained dip -20.5dB at 290-310s. Brightest timbre in the valley (~3250Hz) — exposed, not muffled. The key change IS the breakdown.",
0052:       "role": "contrast",
0053:       "start_frac": 0.4623
0054:     },
0055:     {
0056:       "brightness": 0.6,
0057:       "density": 0.6,
0058:       "end_frac": 0.8019,
0059:       "energy": 0.55,
0060:       "name": "Rebuild",
0061:       "notes": "G# minor, RMS climbing -14.5 to -13.1dB. E-major (VI) flashes at 420-450s. Steady climb, no dips — save the energy for the finale.",
0062:       "role": "tension",
0063:       "start_frac": 0.6166
0064:     },
0065:     {
0066:       "brightness": 0.5,
0067:       "density": 0.85,
0068:       "end_frac": 1.0,
0069:       "energy": 1.0,
0070:       "name": "Finale climb (voice out)",
0071:       "notes": "Loudest sustained passage (-9.9dB at 555s, peak -0.7dBFS at 460s). Vocals end at 497.3s; the last 87s are instrumental. Darkens as it gets louder (centroid ~2520Hz). End at full volume, no fade, no resolution — last key read G# min.",
0072:       "role": "finale",
0073:       "start_frac": 0.8019
0074:     }
0075:   ],
0076:   "source_track": "YOLO SNIPES - HOW TO LOVE (INTERNALISM track 03, 583.8s)",
0077:   "status": "analyzed — 7 sections from features + transcript JSONs (dynamics/key/chroma/spectral), 2026-11-06"
0078: }
```

### `app/src/main/assets/style_profiles/internalism_album.json` (240 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "album_arc_notes": "Opening triptych (01-03) is the only vocal stretch: voice asks questions, repeats refrains, then leaves at 8:17 of track 03 and never returns. Middle (04-08) is the laboratory: one signature device per track. Track 09 (GHOST RIOTS, 184.6 BPM) is the speed peak and the only soft ending. Tracks 10-11 are the slow turn (minor-to-major flip; slowest tempo 107.7). Closing pair (13-14) is a tempo handoff: ZERO DAY steps to 143.6 BPM, ARTIFICIAL INSTRUMENTS takes that tempo and closes on a 95 s sub-bass coda. Album ends on F where it began, but at maximum volume in the dark instead of at a diagnosis.",
0004:     "energy_shape_notes": "Every track ends louder than it opens (opening-to-closing deltas +5.2 to +40.4 dB). No fades anywhere; 13 of 14 tracks end with a hard stop at volume, GHOST RIOTS alone dims out. The valley-before-the-climax is the album's core form: deepest quiet passage immediately before the loudest arrival (GEOMETRY OF BELIEF, ZERO DAY, DECEPTIVE PERCEPTIONS, ANGER MANAGEMENT, TIMETABLE). Track forms: two rise-peak-annihilation arches (ARTIFICIAL INSTRUMENTS), staircases (TIMETABLE), plateaus with one climb (ZERO DAY, OFFLINE), single unbroken body (GHOST RIOTS). Sections per track: 5-12."
0005:   },
0006:   "generator_hints": {
0007:     "bass": "sub",
0008:     "bpm": 144,
0009:     "bpm_range": [
0010:       108,
0011:       185
0012:     ],
0013:     "bpm_secondary": 136,
0014:     "drums": "four-on-the-floor feel assumed from ARTIFICIAL INSTRUMENTS deep passes; UNVERIFIED for tracks 01-13 (no onset/drum data in their features) - treat as prescription, not measured fact",
0015:     "mood": "dark",
0016:     "progression": [
0017:       [
0018:         "{root}",
0019:         "min"
0020:       ],
0021:       [
0022:         "{bVI}",
0023:         "maj"
0024:       ],
0025:       [
0026:         "{bVII}",
0027:         "maj"
0028:       ]
0029:     ],
0030:     "progression_alt_third_toggle": [
0031:       [
0032:         "{root}",
0033:         "min"
0034:       ],
0035:       [
0036:         "{root}",
0037:         "maj"
0038:       ]
0039:     ],
0040:     "structure_rule": "Place the deepest quiet passage immediately before the loudest arrival. End louder than the track started, hard stop, no fade, no decrescendo.",
0041:     "tempo_rule": "Default 143.6 BPM; 136 BPM as second gear. Move tempo by STEPS at section boundaries, not ramps. Arches (faster-slower-faster) allowed.",
0042:     "timbre_rule": "Bright valleys, dark endings: centroid falls as level peaks. Darkness marks structural turns (valley entries, finales).",
0043:     "vocal_rule": "Vocals appear only in the opening sequence (tracks 01-03 of 14) and then leave. If a new track has vocals, place it early in a sequence or treat it as a distinct voice against an instrumental set. Never generate lyrics from transcripts of tracks 04-14 - they are hallucinated."
0044:   },
0045:   "harmony": {
0046:     "home_scale": "F natural minor (F G Ab Bb C Db Eb) is the album home; Eb minor opens the album (01, 02, 07); Db/C# is the second home (03, 04, 11, 14); G# minor carries the middle (08, 09, 10); D minor is the TIMETABLE outlier. Key-window counts across the album: F min 67, G# min 38, C# maj 35, D# min 28, C# min 26, D min 24. Flat-side minor only; no sharp-side keys except D min and an E-min stretch in DECEPTIVE PERCEPTIONS.",
0047:     "progression_degrees": [
0048:       "i",
0049:       "bVI",
0050:       "bVII",
0051:       "iv",
0052:       "v"
0053:     ],
0054:     "signature_devices": [
0055:       "Third-toggle vamp: static root, alternate major/minor 3rd (ARTIFICIAL INSTRUMENTS Db ~13 s cycle; MONASTERY C# every 30 s for 5 min; DIAGNOSTIC OVERLOAD Eb opening; ZERO DAY as simultaneous mixture). Tension via third-ambiguity, not functional motion.",
0056:       "Whole-step and semitone root moves: DIAGNOSTIC OVERLOAD Eb->F; DIGITAL HOUSE OF CARDS Eb->C#; LYRICAL DOOM F->Eb->F; USER & MACHINE semitone slip Eb->D across a valley.",
0057:       "Flat-side key migration by smuggled centers: ZERO DAY F->Bb->C, each new root already a top-3 chroma pitch before it becomes the center.",
0058:       "One-collection tonicization drift: GEOMETRY OF BELIEF holds Db major / F natural minor for 12:23 and moves the tonic Db->F min->Ab maj; GHOST RIOTS rotates G# min / E maj / B maj (same seven notes); DECEPTIVE PERCEPTIONS oscillates E min <-> G maj. Naive key detectors report these as modulations; they are relabelings of one collection.",
0059:       "Harmonic narrowing to a pedal: TIMETABLE strips a full D-minor set to chroma D = 1.00 by the end; ZERO DAY narrows the same way. The progression is a subtraction.",
0060:       "No cadences anywhere on the album: no V-i, no functioning leading tones, no secondary dominants in any of the 14 tracks. Never resolve."
0061:     ]
0062:   },
0063:   "rhythm": {
0064:     "drum_pattern": "four-on-the-floor feel (ARTIFICIAL INSTRUMENTS deep passes: hardgroove, no backbeat on 2-and-4, straight offbeat-16th hats, no swing, 3:2 polyrhythm in peaks only). UNVERIFIED for tracks 01-13 - no onset data in their features.",
0065:     "signature_devices": [
0066:       "Grid-locked throughout: downbeat spacing constant within each track (allowing for tempo steps). Pulse never dissolves except ARTIFICIAL INSTRUMENTS' breakdown (arrhythmic, not half-time).",
0067:       "Tempo steps at section boundaries: TIMETABLE 136->143.6 at 3:00; ZERO DAY 136->143.6 at 8:00 (143.6 is ARTIFICIAL INSTRUMENTS' tempo - the handoff is built into the number).",
0068:       "Tempo arches: DECEPTIVE PERCEPTIONS 143.6->129.2->143.6; ANGER MANAGEMENT ~144->~152->~140; GHOST RIOTS ~179->~192->~173; LYRICAL DOOM stepped accelerando 103->129->136.",
0069:       "Valley-then-louder: deepest sustained valley immediately precedes the final climb (ZERO DAY 7:25-8:00 -> loudest ending); hole before the slam (GEOMETRY OF BELIEF -19.8 dB at 11:40 -> -9.3 dB at 11:45); cliff inside the finale (TIMETABLE -2.4 dB at 7:20 -> -21.9 dB at 7:35 -> climb back).",
0070:       "12+ hard cuts 0.2-0.5 s in ARTIFICIAL INSTRUMENTS; deepest silences placed immediately after loudest sections."
0071:     ]
0072:   },
0073:   "tempo": {
0074:     "feel": "Grid-locked four-on-the-floor feel, no swing, no backbeat (ARTIFICIAL INSTRUMENTS). Tempo moves are steps and arches, never smooth ramps (except ARTIFICIAL INSTRUMENTS' finale accelerando ~8 BPM).",
0075:     "global_bpm": 143.6,
0076:     "tempo_by_track": {
0077:       "01_DIAGNOSTIC_OVERLOAD": 129.2,
0078:       "02_DIGITAL_HOUSE_OF_CARDS": 136.0,
0079:       "03_HOW_TO_LOVE": 143.6,
0080:       "04_MONASTERY": 143.6,
0081:       "05_OFFLINE": 136.0,
0082:       "06_LYRICAL_DOOM": 136.0,
0083:       "07_USER_and_MACHINE": 143.6,
0084:       "08_DECEPTIVE_PERCEPTIONS": 136.0,
0085:       "09_GHOST_RIOTS": 184.6,
0086:       "10_ANGER_MANAGEMENT": 143.6,
0087:       "11_GEOMETRY_OF_BELIEF": 107.7,
0088:       "12_TIMETABLE": 143.6,
0089:       "13_ZERO_DAY": 136.0,
0090:       "14_ARTIFICIAL_INSTRUMENTS": 143.6
0091:     }
0092:   },
0093:   "timbre": {
0094:     "palette_notes": "Bright valleys, dark endings: quiet sections run bright (MONASTERY valley ~3449 Hz centroid; GEOMETRY OF BELIEF valley brightest stretch), loud endings run dark (ZERO DAY finale centroid 2706->1287 Hz while RMS peaks; TIMETABLE final window 749 Hz; DIGITAL HOUSE OF CARDS close 618 Hz). Darkness marks structural turns. Brightest track MONASTERY (mean centroid 3412 Hz); darkest DIAGNOSTIC OVERLOAD (1937 Hz); album range 1937-3412 Hz. Sub-bass is the lead instrument (ARTIFICIAL INSTRUMENTS: bass carries melody, sub glides like an 808 line 29-117 Hz, finale 99.6% energy <200 Hz). Near-white digital noise bursts ('digital shrapnel', flatness 0.25-0.38, ZCR up to 0.505) in ARTIFICIAL INSTRUMENTS breakdowns. Limiter pinned at 0 dBFS as an instrument (ARTIFICIAL INSTRUMENTS ~47% of time, TIMETABLE ~half its windows, LYRICAL DOOM nearly every block) - loudness managed, never clips. Near-mono mix measured on ARTIFICIAL INSTRUMENTS (L/R corr 0.85-0.99); stereo width unmeasured on other tracks. Overall RMS range across album: TIMETABLE loudest -6.9 dB, USER & MACHINE quietest -21.6 dB. Dynamic range per track 10.7-28.1 dB (working range)."
0095:   },
0096:   "track": "YOLO SNIPES - INTERNALISM (album, 14 tracks, 145.3 min, released 2026-11-01)",
0097:   "tracks": {
0098:     "01_DIAGNOSTIC_OVERLOAD": {
0099:       "bpm": 129.2,
0100:       "duration_s": 722.9,
0101:       "dynamic_range_db": 15.7,
0102:       "home_key": "Eb min -> F min",
0103:       "overall_rms_db": -13.8,
0104:       "profile": "style_profiles/diagnostic_overload.json",
0105:       "report": "reports/DIAGNOSTIC_OVERLOAD.md",
0106:       "vocals": "yes, refrains"
0107:     },
0108:     "02_DIGITAL_HOUSE_OF_CARDS": {
0109:       "bpm": 136.0,
0110:       "duration_s": 567.0,
0111:       "dynamic_range_db": 15.8,
0112:       "dynamic_range_note": "working range; nominal 40.4 dB is set by a single -49.1 dB cold-open window",
0113:       "home_key": "Eb min -> C# min",
0114:       "overall_rms_db": -14.5,
0115:       "profile": "style_profiles/digital_house_of_cards.json",
0116:       "report": "reports/DIGITAL_HOUSE_OF_CARDS.md",
0117:       "vocals": "yes, 'I didn't get the breaks' x6"
0118:     },
0119:     "03_HOW_TO_LOVE": {
0120:       "bpm": 143.6,
0121:       "duration_s": 583.8,
0122:       "dynamic_range_db": 13.9,
0123:       "home_key": "C# maj -> G# min",
0124:       "overall_rms_db": -13.5,
0125:       "profile": "style_profiles/how_to_love.json",
0126:       "report": "reports/HOW_TO_LOVE.md",
0127:       "vocals": "yes, leaves at 8:17"
0128:     },
0129:     "04_MONASTERY": {
0130:       "bpm": 143.6,
0131:       "duration_s": 620.5,
0132:       "dynamic_range_db": 14.6,
0133:       "home_key": "C# maj -> C# third-toggle",
0134:       "overall_rms_db": -12.9,
0135:       "profile": "style_profiles/monastery.json",
0136:       "report": "reports/MONASTERY.md",
0137:       "vocals": "no"
0138:     },
0139:     "05_OFFLINE": {
0140:       "bpm": 136.0,
0141:       "duration_s": 333.7,
0142:       "dynamic_range_db": 15.4,
0143:       "home_key": "F min static",
0144:       "overall_rms_db": -13.8,
0145:       "profile": "style_profiles/offline.json",
0146:       "report": "reports/OFFLINE.md",
0147:       "vocals": "no"
0148:     },
0149:     "06_LYRICAL_DOOM": {
0150:       "bpm": 136.0,
0151:       "duration_s": 672.5,
0152:       "dynamic_range_db": 16.4,
0153:       "home_key": "F -> Eb min -> F",
0154:       "overall_rms_db": -10.0,
0155:       "profile": "style_profiles/lyrical_doom.json",
0156:       "report": "reports/LYRICAL_DOOM.md",
0157:       "vocals": "no"
0158:     },
0159:     "07_USER_and_MACHINE": {
0160:       "bpm": 143.6,
0161:       "duration_s": 452.4,
0162:       "dynamic_range_db": 12.9,
0163:       "home_key": "Eb min -> D min (semitone slip)",
0164:       "overall_rms_db": -21.6,
0165:       "profile": "style_profiles/user_and_machine.json",
0166:       "report": "reports/USER_and_MACHINE.md",
0167:       "vocals": "no"
0168:     },
0169:     "08_DECEPTIVE_PERCEPTIONS": {
0170:       "bpm": 136.0,
0171:       "duration_s": 850.6,
0172:       "dynamic_range_db": 24.9,
0173:       "home_key": "F min -> E min <-> G maj",
0174:       "overall_rms_db": -9.9,
0175:       "profile": "style_profiles/deceptive_perceptions.json",
0176:       "report": "reports/DECEPTIVE_PERCEPTIONS.md",
0177:       "vocals": "unconfirmed, likely hallucination"
0178:     },
0179:     "09_GHOST_RIOTS": {
0180:       "bpm": 184.6,
0181:       "duration_s": 526.0,
0182:       "dynamic_range_db": 13.8,
0183:       "home_key": "G# min (modal rotation)",
0184:       "overall_rms_db": -15.7,
0185:       "profile": "style_profiles/ghost_riots.json",
0186:       "report": "reports/GHOST_RIOTS.md",
0187:       "vocals": "no"
0188:     },
0189:     "10_ANGER_MANAGEMENT": {
0190:       "bpm": 143.6,
0191:       "duration_s": 616.0,
0192:       "dynamic_range_db": 14.0,
0193:       "home_key": "G# min -> G# maj flip",
0194:       "overall_rms_db": -10.4,
0195:       "profile": "style_profiles/anger_management.json",
0196:       "report": "reports/ANGER_MANAGEMENT.md",
0197:       "vocals": "unconfirmed, likely hallucination"
0198:     },
0199:     "11_GEOMETRY_OF_BELIEF": {
0200:       "bpm": 107.7,
0201:       "duration_s": 743.1,
0202:       "dynamic_range_db": 10.7,
0203:       "home_key": "Db maj -> F min -> Ab maj",
0204:       "overall_rms_db": -12.9,
0205:       "profile": "style_profiles/geometry_of_belief.json",
0206:       "report": "reports/GEOMETRY_OF_BELIEF.md",
0207:       "vocals": "no"
0208:     },
0209:     "12_TIMETABLE": {
0210:       "bpm": 143.6,
0211:       "duration_s": 494.8,
0212:       "dynamic_range_db": 28.1,
0213:       "home_key": "D min, narrows to D pedal",
0214:       "overall_rms_db": -6.9,
0215:       "profile": "style_profiles/timetable.json",
0216:       "report": "reports/TIMETABLE.md",
0217:       "vocals": "no"
0218:     },
0219:     "13_ZERO_DAY": {
0220:       "bpm": 136.0,
0221:       "duration_s": 674.4,
0222:       "dynamic_range_db": 18.9,
0223:       "home_key": "F min -> Bb -> C",
0224:       "overall_rms_db": -15.3,
0225:       "profile": "style_profiles/zero_day.json",
0226:       "report": "reports/ZERO_DAY.md",
0227:       "vocals": "no"
0228:     },
0229:     "ARTIFICIAL_INSTRUMENTS": {
0230:       "bpm": 143.6,
0231:       "duration_s": 861.9,
0232:       "dynamic_range_db": 17.6,
0233:       "home_key": "F Aeolian -> Db third-toggle",
0234:       "overall_rms_db": -9.6,
0235:       "profile": "style_profiles/artificial_instruments.json",
0236:       "report": "reports/ARTIFICIAL_INSTRUMENTS.md",
0237:       "vocals": "no"
0238:     }
0239:   }
0240: }
```

### `app/src/main/assets/style_profiles/internalism_album_template.json` (68 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "The whole-album form as a template: cold open on the last sound of the album, a level first statement, the third-toggle laboratory, the deepest valley placed immediately before the loudest arrival, a final climb that never returns to the valley, and a loud-dark hard-stop finale. Built from the INTERNALISM combined album profile (generator_hints: 143.6 BPM pulse, F natural minor home, i-bVI-bVII, sub bass, valley-then-louder structure rule).",
0003:   "name": "internalism_album",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.5,
0007:       "density": 0.2,
0008:       "end_frac": 0.05,
0009:       "energy": 0.2,
0010:       "name": "Cold open",
0011:       "notes": "The album's last sound first: the Eb sub pedal from ARTIFICIAL INSTRUMENTS' closing coda opens the new track. Sparse, near-silence; the sample slice carries it.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.6,
0017:       "density": 0.6,
0018:       "end_frac": 0.3,
0019:       "energy": 0.5,
0020:       "name": "First statement (F)",
0021:       "notes": "Long level plateau, F center. Hold the pressure flat — do not build yet.",
0022:       "role": "statement",
0023:       "start_frac": 0.05
0024:     },
0025:     {
0026:       "brightness": 0.5,
0027:       "density": 0.7,
0028:       "end_frac": 0.55,
0029:       "energy": 0.6,
0030:       "name": "Laboratory — third-toggle",
0031:       "notes": "The signature device: static F root, third flips F minor to F major on a ~13 s cycle. Tension via third-ambiguity, not functional motion. No cadences.",
0032:       "role": "device",
0033:       "start_frac": 0.3
0034:     },
0035:     {
0036:       "brightness": 0.8,
0037:       "density": 0.2,
0038:       "end_frac": 0.68,
0039:       "energy": 0.2,
0040:       "name": "Valley",
0041:       "notes": "Deepest quiet passage, bright and sparse (bright valleys, dark endings). The last quiet thing in the track — the loudest arrival comes straight after it.",
0042:       "role": "contrast",
0043:       "start_frac": 0.55
0044:     },
0045:     {
0046:       "brightness": 0.5,
0047:       "density": 0.8,
0048:       "end_frac": 0.9,
0049:       "energy": 0.8,
0050:       "name": "Final climb",
0051:       "notes": "No dips back to the valley — the track never returns to that level. Keep climbing.",
0052:       "role": "grind",
0053:       "start_frac": 0.68
0054:     },
0055:     {
0056:       "brightness": 0.3,
0057:       "density": 0.85,
0058:       "end_frac": 1.0,
0059:       "energy": 1.0,
0060:       "name": "Finale (loud-dark ending)",
0061:       "notes": "Loudest section while the timbre darkens. Loud AND dark at once. Hard stop at the maximum — a stomp, not a fade. F-min return lands as impact, not resolution.",
0062:       "role": "finale",
0063:       "start_frac": 0.9
0064:     }
0065:   ],
0066:   "source_track": "YOLO SNIPES - INTERNALISM (album, 14 tracks, 145.3 min, released 2026-11-01) — combined album profile",
0067:   "status": "built 2026-11-07 from style_profiles/internalism_album.json arc + generator_hints for the 'One new track from the data' goal (seed 15)"
0068: }
```

### `app/src/main/assets/style_profiles/lyrical_doom.json` (57 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "Three acts in a staircase, each peak louder than the last: Act I peaks -6.0dB at 3:20, Act II -5.9dB at 7:05, finale -4.5dB at 11:05 (99% of runtime). Two cliffs punish the peaks (-6.0 -> -17.1dB in 10s at 3:30; -5.9 -> -15.1dB by 7:25) with immediate rebuilds. Ends at maximum with no fade and no comedown - cut off mid-sentence at full volume."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "sub",
0007:     "bpm": 136,
0008:     "drums": "four",
0009:     "mood": "dark",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "min"
0014:       ],
0015:       [
0016:         "{bVII}",
0017:         "min"
0018:       ],
0019:       [
0020:         "{root}",
0021:         "min"
0022:       ]
0023:     ],
0024:     "progression_alt_third_ambiguity": [
0025:       "F maj/min ambiguity in Act I (0:30-1:00): both thirds present in chroma - possible third-toggle, unconfirmed, low confidence (0.56-0.64)"
0026:     ]
0027:   },
0028:   "harmony": {
0029:     "home_scale": "F natural minor (F G Ab Bb C Db Eb); middle act drops a whole step to Eb minor (D# min, 3:30-7:15), then F minor returns to the end",
0030:     "progression_degrees": [
0031:       "i",
0032:       "bVII"
0033:     ],
0034:     "signature_devices": [
0035:       "Whole-step modulation as the middle act: F -> Eb minor for a full third of the runtime (3:30-7:15) at the highest key confidence in the track (0.71-0.84, chroma up to 0.98), then back to F.",
0036:       "Third ambiguity on a static F root in Act I (F maj/min flip, both thirds in chroma) - flagged, not claimed as a toggle; needs a stem pass.",
0037:       "Ends on the tonic F (chroma 0.94 at 11:10) with no V-i anywhere and no leading tone - home in the literal sense, unresolved in the functional sense. Key estimator confidence collapses (0.44-0.56) in the final minute under the loudness; trust the chroma, not the label."
0038:     ]
0039:   },
0040:   "rhythm": {
0041:     "drum_pattern": "four",
0042:     "signature_devices": [
0043:       "Stepped accelerando: per-minute 103.4 (0:00-4:00) -> 129.2 (4:00-6:00) -> 136.0 (6:00-end), stepping at the act boundaries. Doom that gets faster instead of slower. Opening 103.4 unconfirmed (downbeat spacing implies ~138 throughout; 103.4 ~ 3/4 of 138 suggests an estimator misread) - the steps are the device, not the exact opening figure.",
0044:       "beat_times_s are downbeats (~33.9/min), not beats - same correction as ARTIFICIAL INSTRUMENTS.",
0045:       "Cliff after the peak, rebuild immediately: -6.0 -> -17.1dB in 10s at 3:30, -5.9 -> -15.1dB by 7:25; recovery starts in the next window - never dwell in the valley.",
0046:       "No onset analysis was run - drum pattern is an assumption from album context, not a measurement (see report Honest Limits)."
0047:     ]
0048:   },
0049:   "tempo": {
0050:     "feel": "Stepped accelerando: starts slow (per-minute 103.4, unconfirmed) and gathers speed at each act boundary to a 136 BPM finale. The tempo is the escalation.",
0051:     "global_bpm": 136.0
0052:   },
0053:   "timbre": {
0054:     "palette_notes": "Bright rebuilds, dark cliffs, ceiling-pinned master. Centroid mean ~2750Hz (range 1043-3719Hz), rolloff mean ~5550Hz, ZCR mean ~0.12 (max 0.196 at 5:40). Brightest window 3719Hz sits inside the Eb-minor act; darkest windows are the structural seams (1043Hz at the 7:15 hinge, 1181Hz at the 3:30 cliff). Finale darkens as it gets louder (2656 -> 2062Hz while RMS rises to -4.5dB). Peak hits 0.0dBFS in nearly every 30s block - the hottest master of the three tracks analyzed so far (vs OFFLINE peak max -1.1dBFS)."
0055:   },
0056:   "track": "YOLO SNIPES - LYRICAL DOOM (INTERNALISM track 06)"
0057: }
```

### `app/src/main/assets/style_profiles/lyrical_doom_template.json` (78 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "Escalation-as-form: a 'lyrical' track with no lyrics and a 'doom' track that accelerates. Three acts (F -> Eb minor -> F), tempo stepping 103.4 -> 129.2 -> 136 BPM at the act boundaries, each act peaking louder than the last, cliffs punishing each peak, and a finale that ends at maximum volume with no fade - cut off mid-sentence.",
0003:   "name": "lyrical_doom",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.4,
0007:       "density": 0.25,
0008:       "end_frac": 0.062,
0009:       "energy": 0.25,
0010:       "name": "Intro",
0011:       "notes": "Quietest window in the track (-20.9dB at 0:05). F root already dominant in the chroma. Short - 42 seconds - then the build starts.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.55,
0017:       "density": 0.6,
0018:       "end_frac": 0.281,
0019:       "energy": 0.55,
0020:       "name": "Act I (F, slow build)",
0021:       "notes": "Slow climb, RMS -13.1 to -9.5 per 30s. F major/minor ambiguity on a static root - both thirds in the chroma. Slowest tempo block (per-minute 103.4, unconfirmed).",
0022:       "role": "statement",
0023:       "start_frac": 0.062
0024:     },
0025:     {
0026:       "brightness": 0.3,
0027:       "density": 0.7,
0028:       "end_frac": 0.355,
0029:       "energy": 0.85,
0030:       "name": "Peak A + first cliff",
0031:       "notes": "Loudest so far (-6.0dB at 3:20), then an 11.1dB cliff in 10 seconds (-6.0 to -17.1dB by 3:30) with the centroid collapsing to 1181Hz. The cliff IS the section break.",
0032:       "role": "climax",
0033:       "start_frac": 0.281
0034:     },
0035:     {
0036:       "brightness": 0.5,
0037:       "density": 0.7,
0038:       "end_frac": 0.647,
0039:       "energy": 0.75,
0040:       "name": "Act II (Eb minor)",
0041:       "notes": "The long middle: whole-step modulation to Eb minor at the highest key confidence in the track (0.71-0.84). Rebuild -12.3 to -8.0 per 30s; tempo steps to 129.2 at 4:00 and 136 at 6:00. Second peak -5.9dB at 7:05.",
0042:       "role": "grind",
0043:       "start_frac": 0.355
0044:     },
0045:     {
0046:       "brightness": 0.1,
0047:       "density": 0.2,
0048:       "end_frac": 0.658,
0049:       "energy": 0.2,
0050:       "name": "Hinge",
0051:       "notes": "Seven seconds, the darkest window in the track (centroid 1043Hz, rolloff 1880Hz). The key flips D# maj -> F min across it. Darken first, then turn - a seam, not a transition.",
0052:       "role": "fracture",
0053:       "start_frac": 0.647
0054:     },
0055:     {
0056:       "brightness": 0.6,
0057:       "density": 0.65,
0058:       "end_frac": 0.911,
0059:       "energy": 0.65,
0060:       "name": "Act III (F returns)",
0061:       "notes": "F minor returns; rebuild from -13.4 to -9.2. Brightest sustained timbre in the track (centroid ~3000Hz). Steady 136 BPM. No new tricks - the return itself is the section.",
0062:       "role": "tension",
0063:       "start_frac": 0.658
0064:     },
0065:     {
0066:       "brightness": 0.45,
0067:       "density": 0.9,
0068:       "end_frac": 1.0,
0069:       "energy": 1.0,
0070:       "name": "Finale (at maximum)",
0071:       "notes": "One last dropout (-17.4dB at 10:00), then the loudest sustained run in the track: -7.8dB for 10:30-11:00, -5.0dB for 11:00-11:12, loudest window -4.5dB at 11:05, master at 0.0dBFS. No fade, no pullback, no resolution. Cut off at full volume.",
0072:       "role": "finale",
0073:       "start_frac": 0.911
0074:     }
0075:   ],
0076:   "source_track": "YOLO SNIPES - LYRICAL DOOM (INTERNALISM track 06)",
0077:   "status": "analyzed — 7 sections from features JSON (detector boundaries at 0:42/3:09/3:58/7:15/7:22/10:12, 5s RMS, 5s spectral, 30s key), 2026-11-06"
0078: }
```

### `app/src/main/assets/style_profiles/monastery.json` (66 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "Exposition, fracture, toggle. Bright C# major groove for ~5min, a fracture section of dropouts bracketing the track's loudest spike (-9.1dB at 265s), a short deep valley (-19.8dB at 280s, bare G#), then the C# third-toggle vamp from ~300s to the end played at volume, with a pre-finale dip (-17.1dB at 560s) launching the final climb to -9.7dB at 615s and a hard stop at full volume. No comedown; ends on the minor side of the toggle."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "root-driven low end; finale darkens to ~2760Hz centroid while level peaks",
0007:     "bpm": 144,
0008:     "drums": "four",
0009:     "mood": "enclosed, chant-like, bright-to-dark",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "maj"
0014:       ],
0015:       [
0016:         "{IV}",
0017:         "maj"
0018:       ],
0019:       [
0020:         "{V}",
0021:         "maj"
0022:       ]
0023:     ],
0024:     "progression_alt_third_toggle": [
0025:       [
0026:         "{root}",
0027:         "maj"
0028:       ],
0029:       [
0030:         "{root}",
0031:         "min"
0032:       ]
0033:     ]
0034:   },
0035:   "harmony": {
0036:     "home_scale": "C# major (C# D# F F# G# A# C), I-IV-V-ii, for 0-270s; then C# third-toggle vamp: static C# root, third alternates E (minor) <-> F (major) with both sounding at once; detector flips C# maj <-> C# min every 30s window from 420s on. Ends on the minor side.",
0037:     "progression_degrees": [
0038:       "I",
0039:       "IV",
0040:       "V",
0041:       "ii"
0042:     ],
0043:     "signature_devices": [
0044:       "Third-toggle vamp: static C# root, alternate major/minor 3rd (E<->F). Detector flips maj/min every 30s from 420s (7 flips, conf. 0.56-0.79); chroma keeps both thirds sounding (E mean 0.45, F mean 0.39). Tension via third-ambiguity, not functional motion. Same device family as ARTIFICIAL INSTRUMENTS' Db toggle, new root.",
0045:       "Bare-dominant valley moment: at 270s chroma collapses to G# alone (0.79, everything else <=0.40) in the deepest valley window.",
0046:       "No V-i cadence, no leading tone, no return to stable major after 300s - never resolve."
0047:     ]
0048:   },
0049:   "rhythm": {
0050:     "drum_pattern": "four",
0051:     "signature_devices": [
0052:       "Four-on-the-floor grid at 143.6 BPM, verified by downbeat spacing ~1.65s, present from the first second (first downbeat 0.98s).",
0053:       "Fracture section 210-270s: dropouts at 220-225s and 250s (-18.4dB) with full-level material slamming back between them, then the track's loudest spike (-9.1dB at 265s) right before the valley. Hole -> slam -> hole -> spike.",
0054:       "Pre-finale dip as launchpad: ~6dB drop in one window (-10.9dB at 555s -> -17.1dB at 560s) immediately before the final climb.",
0055:       "Per-minute 99.4 BPM misread at 180-240s is a tracker artifact in the sparse fracture texture, not a tempo change."
0056:     ]
0057:   },
0058:   "tempo": {
0059:     "feel": "four-on-the-floor at 143.6 BPM, rock-stable, grid present from 0.98s. Fracture section interrupts the groove with dropouts but the grid returns every time; second half holds volume through the toggle vamp with no further tempo deviation.",
0060:     "global_bpm": 143.6
0061:   },
0062:   "timbre": {
0063:     "palette_notes": "Brightest of the pair: mean centroid 3412Hz, rolloff 6877Hz, ZCR 0.142 (noisier than HOW TO LOVE at 0.111). Brightest at the start (3890Hz first minute), darkening to ~2760Hz by 600s as level peaks - light in, weight out. Valley is the noisiest moment (ZCR 0.302 at 280s) exactly where the level is lowest. Bandwidth mean 2928Hz, wider than HOW TO LOVE. Final 5s window (620s) is an edge artifact and is not used."
0064:   },
0065:   "track": "YOLO SNIPES - MONASTERY (INTERNALISM track 04)"
0066: }
```

### `app/src/main/assets/style_profiles/monastery_template.json` (88 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "Enclosure and repetition as form: an orderly C# major exposition in a bright room, one fracture that breaks the groove without breaking the grid, a short deep valley with a single pitch standing alone, then five minutes of third-toggle vamp — major and minor undecided on a static C# root — played at volume and ending on the minor side at full volume.",
0003:   "name": "monastery",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.8,
0007:       "density": 0.25,
0008:       "end_frac": 0.0538,
0009:       "energy": 0.2,
0010:       "name": "Intro",
0011:       "notes": "Quietest window (-23.7dB at 0s) but brightest timbre (centroid ~3890Hz). Grid present from 0.98s — the doors are open immediately. Opens G# min, settles C# maj. Light in.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.7,
0017:       "density": 0.65,
0018:       "end_frac": 0.2685,
0019:       "energy": 0.6,
0020:       "name": "Groove A (exposition)",
0021:       "notes": "C# major I-IV-V-ii, RMS -13.5 to -12.4dB. The long orderly statement — two minutes of the room being built. Let it ride.",
0022:       "role": "statement",
0023:       "start_frac": 0.0538
0024:     },
0025:     {
0026:       "brightness": 0.6,
0027:       "density": 0.8,
0028:       "end_frac": 0.3385,
0029:       "energy": 0.8,
0030:       "name": "Peak A",
0031:       "notes": "First loud plateau, RMS -11.4dB mean (180-210s). Full groove at volume, no tricks yet.",
0032:       "role": "statement",
0033:       "start_frac": 0.2685
0034:     },
0035:     {
0036:       "brightness": 0.6,
0037:       "density": 0.5,
0038:       "end_frac": 0.4352,
0039:       "energy": 0.65,
0040:       "name": "Fracture",
0041:       "notes": "Dropouts at 220-225s and 250s (-18.4dB) with full-level slams between them, then the track's loudest spike (-9.1dB at 265s) right before the valley. Hole -> slam -> hole -> spike. The grid returns every time; the groove is interrupted, not broken.",
0042:       "role": "fracture",
0043:       "start_frac": 0.3385
0044:     },
0045:     {
0046:       "brightness": 0.55,
0047:       "density": 0.15,
0048:       "end_frac": 0.4836,
0049:       "energy": 0.2,
0050:       "name": "Valley",
0051:       "notes": "Deepest sustained dip (-19.8dB at 280s), noisiest moment (ZCR 0.302). Bare G# alone in the chroma at 270s (0.79, everything else <=0.40) — one pitch standing in the empty room. Short: 30 seconds only.",
0052:       "role": "contrast",
0053:       "start_frac": 0.4352
0054:     },
0055:     {
0056:       "brightness": 0.55,
0057:       "density": 0.6,
0058:       "end_frac": 0.7253,
0059:       "energy": 0.5,
0060:       "name": "Toggle vamp begins",
0061:       "notes": "C# minor 300-390s (minor third E mean 0.61, peaking 0.81 at 320s), then the maj/min alternation starts at 420s. RMS ~-14 to -14.9dB plateau. The mode stops deciding — that indecision IS the section.",
0062:       "role": "tension",
0063:       "start_frac": 0.4836
0064:     },
0065:     {
0066:       "brightness": 0.55,
0067:       "density": 0.65,
0068:       "end_frac": 0.9187,
0069:       "energy": 0.65,
0070:       "name": "Plateau",
0071:       "notes": "RMS -12.3dB at 450-480s, ~-12.5dB through 570s. Toggle continues every 30s. Played at volume, not whispered — the vamp holds its level.",
0072:       "role": "grind",
0073:       "start_frac": 0.7253
0074:     },
0075:     {
0076:       "brightness": 0.45,
0077:       "density": 0.85,
0078:       "end_frac": 1.0,
0079:       "energy": 1.0,
0080:       "name": "Finale",
0081:       "notes": "Last dip -17.1dB at 560s as a launchpad, then the climb: -10.7/-10.5dB means, -9.7dB at 615s, peak -1.1dBFS. Darkest timbre by the end (centroid ~2760Hz). Hard stop at full volume, no fade. Last key read C# min — the toggle's last word is minor.",
0082:       "role": "finale",
0083:       "start_frac": 0.9187
0084:     }
0085:   ],
0086:   "source_track": "YOLO SNIPES - MONASTERY (INTERNALISM track 04, 620.5s)",
0087:   "status": "analyzed — 8 sections from features + transcript JSONs (dynamics/key/chroma/spectral), 2026-11-06"
0088: }
```

### `app/src/main/assets/style_profiles/offline.json` (53 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "One slow swell with four dropouts, peak at the very end. RMS rises -17.6 (0:00-0:30) -> -12.4 (2:00-2:30 first peak) -> valley -15.0 (3:00-3:30) -> rebuild -> loudest window -8.9dB at 5:15 (94% of runtime), then a dark step back to -12.2dB. No climax in the middle, no comedown after the peak. Dropouts at 2:20 (-16.3), 2:55 (-17.0), 3:35 (-17.0), 5:00 (-16.6) reset the climb each time."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "sub",
0007:     "bpm": 136,
0008:     "drums": "four",
0009:     "mood": "detached",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "min"
0014:       ],
0015:       [
0016:         "{iv}",
0017:         "min"
0018:       ]
0019:     ],
0020:     "progression_alt_static_tonic": [
0021:       "{root} min for the full runtime; iv (Bb min) colour only at ~0:30 and ~1:30"
0022:     ]
0023:   },
0024:   "harmony": {
0025:     "home_scale": "F natural minor (F G Ab Bb C Db Eb); tonic never leaves - no modulation in 5:33",
0026:     "progression_degrees": [
0027:       "i",
0028:       "iv"
0029:     ],
0030:     "signature_devices": [
0031:       "Static tonic: F minor for the full runtime; only harmonic colour is the iv chord (Bb minor) surfacing at 0:30 and 1:30 (key detector reads these as A# min - check chroma before believing a modulation).",
0032:       "No leading tone, no V-i, no functional motion - tension from dynamics alone, not harmony.",
0033:       "F root is the most consistent chroma presence in the track (pitch class 5 leads nearly every 10s window, 0.46-0.87, peaking 0.87 in the final window)."
0034:     ]
0035:   },
0036:   "rhythm": {
0037:     "drum_pattern": "four",
0038:     "signature_devices": [
0039:       "Steady 136 BPM grid; per-minute reads 143.6 for the first two minutes then 136.0, downbeat spacing (~1.72-1.76s) supports ~136-140 throughout - no accelerando, no half-time, no grid dropout.",
0040:       "beat_times_s are downbeats (~34.9/min), not beats - same correction as ARTIFICIAL INSTRUMENTS.",
0041:       "Dropout swell: the level is pulled out 3-5 times (-16 to -17dB) inside one slow rise; the grid holds while the signal cuts out.",
0042:       "No onset analysis was run - drum pattern is an assumption from album context, not a measurement (see report Honest Limits)."
0043:     ]
0044:   },
0045:   "tempo": {
0046:     "feel": "Steady 136 BPM, no tempo event. Slow and patient; the steadiness is the point, set against the level constantly cutting out.",
0047:     "global_bpm": 136.0
0048:   },
0049:   "timbre": {
0050:     "palette_notes": "Dark at the edges, bright in the middle. Centroid mean 2812Hz (range 900-3651Hz), rolloff mean 5807Hz, ZCR mean 0.10 (max 0.18) - low noise content, no digital-shrapnel layer. Opens at 900Hz centroid / 1296Hz rolloff (near-sine low wash) and closes at 1283Hz. Loud sections darken (centroid ~2100Hz at the 2:00 peak, ~1500Hz at the finale, ZCR 0.028); quiet valley brightens (up to 3651Hz at 2:55). Master never touches 0dBFS (peak max -1.1dBFS) - quieter master than LYRICAL DOOM."
0051:   },
0052:   "track": "YOLO SNIPES - OFFLINE (INTERNALISM track 05)"
0053: }
```

### `app/src/main/assets/style_profiles/offline_template.json` (68 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "Refusal-as-form: one static key (F minor), one slow swell, no drop, no mid-track climax. The level keeps getting pulled out from under the rise (dropouts at ~2:20, ~2:55, ~3:35, ~5:00), and the loudest moment comes at 94% of the runtime, then darkens and steps back. The signal is here, then it isn't.",
0003:   "name": "offline",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.35,
0007:       "density": 0.25,
0008:       "end_frac": 0.18,
0009:       "energy": 0.2,
0010:       "name": "Intro (fade-in)",
0011:       "notes": "Fade in from near-silence: first window -24.4dB RMS, centroid 900Hz. A low wash, not a statement. Let it take a full minute to arrive.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.55,
0017:       "density": 0.5,
0018:       "end_frac": 0.36,
0019:       "energy": 0.45,
0020:       "name": "Slow climb",
0021:       "notes": "Gradual rise, RMS -14.7 to -14.4 per 30s. Still brighter than the peaks will be. No sudden moves.",
0022:       "role": "tension",
0023:       "start_frac": 0.18
0024:     },
0025:     {
0026:       "brightness": 0.35,
0027:       "density": 0.75,
0028:       "end_frac": 0.464,
0029:       "energy": 0.75,
0030:       "name": "First peak",
0031:       "notes": "Loudest block until the finale (-10.5dB at 2:00, -10.4 at 2:30). Loud = dark: centroid drops to ~2100Hz. A dropout inside the peak (-16.3 at 2:20) - the signal cuts even here.",
0032:       "role": "statement",
0033:       "start_frac": 0.36
0034:     },
0035:     {
0036:       "brightness": 0.85,
0037:       "density": 0.3,
0038:       "end_frac": 0.629,
0039:       "energy": 0.35,
0040:       "name": "Valley",
0041:       "notes": "The brightest timbre in the track lives in the quietest part (centroid up to 3651Hz at 2:55, dips to -17.0dB). Let the emptiness be bright - do not fill it.",
0042:       "role": "contrast",
0043:       "start_frac": 0.464
0044:     },
0045:     {
0046:       "brightness": 0.5,
0047:       "density": 0.6,
0048:       "end_frac": 0.899,
0049:       "energy": 0.55,
0050:       "name": "Rebuild",
0051:       "notes": "Slow rise, -14.5 to -13.1 per 30s, no sudden moves. One more dropout (-17.0 at 3:35) early in the rebuild to reset the climb.",
0052:       "role": "tension",
0053:       "start_frac": 0.629
0054:     },
0055:     {
0056:       "brightness": 0.25,
0057:       "density": 0.8,
0058:       "end_frac": 1.0,
0059:       "energy": 0.9,
0060:       "name": "Finale surge",
0061:       "notes": "The track's actual peak, at the very end: loudest window -8.9dB at 5:15. Then darken hard (centroid 1283Hz at 5:25) and step back to -12.2dB. A door closing, not a fade - no comedown after the peak.",
0062:       "role": "finale",
0063:       "start_frac": 0.899
0064:     }
0065:   ],
0066:   "source_track": "YOLO SNIPES - OFFLINE (INTERNALISM track 05)",
0067:   "status": "analyzed — 6 sections from features JSON (5s RMS, 5s spectral, 30s key, sparse detector boundaries at 0:04/2:12/5:27), 2026-11-06"
0068: }
```

### `app/src/main/assets/style_profiles/timetable.json` (61 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "Staircase, not arches: quiet intro (mean -19.1dB) -> mid-level first half (-10.3dB) -> 28s dark valley at 3:35 -> louder, longer second half (-6.4dB, 3+ min) -> finale that opens on the loudest single window in the track (-2.4dB at 7:20, 89% of runtime), cuts to -21.9dB at 7:35, then closes loud-and-dark (-2.7dB at 8:00, -7.1dB final window, centroid 749Hz). Loudest 30s is 7:00-7:30 (-4.6dB); quietest 30s is the opening (-19.0dB). Dynamic range 28.1dB. The track peaks as it ends rather than before ending."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "D pedal (low)",
0007:     "bpm": 144,
0008:     "drums": "four-on-the-floor (assumed, not measured - regular 143.6 grid only; no onset data in features)",
0009:     "mood": "dark, narrowing",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "min"
0014:       ],
0015:       [
0016:         "{bVI}",
0017:         "maj"
0018:       ],
0019:       [
0020:         "{bVII}",
0021:         "maj"
0022:       ]
0023:     ],
0024:     "progression_alt_pedal": [
0025:       [
0026:         "{root}",
0027:         "min"
0028:       ]
0029:     ]
0030:   },
0031:   "harmony": {
0032:     "home_scale": "D natural minor (D E F G A Bb C); stable all 8:15 - 16/17 key windows D min (conf 0.44-0.74), single low-confidence Bb maj blip at 1:00-1:30 (0.534, the bVI read as tonic). Minor 3rd F beats F# in 40/50 chroma windows - settled minor, no third-toggle. After 4:03 harmony collapses to a near-pure D pedal (chroma D 0.96 at 4:00, 0.95 at 5:50, 1.00 at 7:20). Ends on D, in D minor.",
0033:     "progression_degrees": [
0034:       "i",
0035:       "VI",
0036:       "VII"
0037:     ],
0038:     "signature_devices": [
0039:       "Harmonic narrowing to a pedal: full natural-minor set early (D mean chroma 0.56-0.64, Bb and C present), strip to tonic alone in the second half (D 0.74 mean, up to 1.00). Progression as subtraction.",
0040:       "bVI tonicization (brief): Bb major read at 1:00-1:30, low confidence - the VI chord momentarily read as home, then D reasserts.",
0041:       "No raised leading tone, no V-i cadences, no secondary dominants - and unlike ARTIFICIAL INSTRUMENTS, no refusal either: the tonic was never left, so the ending on D is redundant rather than denied."
0042:     ]
0043:   },
0044:   "rhythm": {
0045:     "drum_pattern": "four (assumed, not measured)",
0046:     "signature_devices": [
0047:       "Tempo gear-change as section boundary: step ~136 -> 143.6 BPM at ~3:00 (downbeat spacing 1.72s -> 1.67s), not a gradual accelerando. The step IS the transition.",
0048:       "Regular grid throughout: downbeat intervals 1.57-1.81s, beats tracked continuously 6.22-492.54s, no arrhythmic passage - the pulse never dissolves.",
0049:       "Cut-outs as punctuation: 17 windows below -14dB RMS scattered through every section, deepest late cut -21.9dB at 7:35 inside the finale, 15s after the loudest window.",
0050:       "First downbeat not detected until 6.22s - the opening is too quiet/sparse for the tracker (opening window -30.5dB)."
0051:     ]
0052:   },
0053:   "tempo": {
0054:     "feel": "Regular grid with one gear-change: ~136 BPM for the first 3 minutes (per-minute estimator; downbeat spacing implies ~139), stepping to 143.6 BPM at ~3:00 and holding to the end. No accelerando, no slowdown, no grid dropout.",
0055:     "global_bpm": 143.6
0056:   },
0057:   "timbre": {
0058:     "palette_notes": "Bright surface, dark hinges. Centroid mostly 2000-3600Hz in the grooves (brightest 3760Hz at 4:45), section means: intro 1971Hz, groove 2607Hz, valley 1685Hz, pedal grind 2139Hz, finale 1714Hz. ZCR max 0.177 - no near-white noise bursts, unlike ARTIFICIAL INSTRUMENTS' shrapnel (0.505). The two darkest windows mark structural turns: 726Hz (rolloff 1201Hz) at 3:35 valley entry, 749Hz (rolloff 990Hz, track minimum) at 8:10 final window. Limiter pinned at 0dBFS ~half the track (50/98 windows peak >= -0.1dB, 22 at exactly 0.0dB) as a ceiling."
0059:   },
0060:   "track": "YOLO SNIPES - TIMETABLE"
0061: }
```

### `app/src/main/assets/style_profiles/timetable_template.json` (68 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "A clock that only runs forward: one key (D minor), one grid, one direction. State the minor mode, step the tempo up once at ~3:00, drop into a short dark valley, then spend the whole second half louder and harmonically narrower until only the D pedal is left. The finale peaks as it ends — loudest window, then a deep cut, then a loud dark close on the tonic. No modulation, no ambiguity, no fade.",
0003:   "name": "timetable",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.45,
0007:       "density": 0.25,
0008:       "end_frac": 0.07,
0009:       "energy": 0.15,
0010:       "name": "Intro",
0011:       "notes": "Quietest stretch in the track (mean -19.1dB, opens at -30.5dB). State D minor sparsely; first downbeat not until ~6s. Patient, empty.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.65,
0017:       "density": 0.7,
0018:       "end_frac": 0.364,
0019:       "energy": 0.55,
0020:       "name": "Groove A (~136 BPM)",
0021:       "notes": "First long statement at the slower tempo. Mid-level energy with waves: dips to -18.9dB at 1:05 and -18.5dB at 1:40, loud entries at 1:10 (-5.8dB). Full D-minor pitch set, Bb and C present. Brightest timbre in the track.",
0022:       "role": "statement",
0023:       "start_frac": 0.07
0024:     },
0025:     {
0026:       "brightness": 0.55,
0027:       "density": 0.7,
0028:       "end_frac": 0.436,
0029:       "energy": 0.6,
0030:       "name": "Groove B (gear-change to 143.6)",
0031:       "notes": "Tempo steps up at 3:00 — the step IS the transition, no riser needed. Louder sustained stretch (mean -8.0dB) heading into the valley.",
0032:       "role": "tension",
0033:       "start_frac": 0.364
0034:     },
0035:     {
0036:       "brightness": 0.2,
0037:       "density": 0.3,
0038:       "end_frac": 0.492,
0039:       "energy": 0.35,
0040:       "name": "Valley",
0041:       "notes": "28s dark interlude. Centroid collapses to 726Hz at 3:35 (darkest in the track), dip to -20.4dB at 3:45. The hinge between halves — let the darkness be the section.",
0042:       "role": "contrast",
0043:       "start_frac": 0.436
0044:     },
0045:     {
0046:       "brightness": 0.5,
0047:       "density": 0.85,
0048:       "end_frac": 0.887,
0049:       "energy": 0.9,
0050:       "name": "Pedal grind",
0051:       "notes": "The long peak: 3+ minutes, mean -6.4dB, loudest sustained stretch (loudest 30s -4.6dB at 7:00-7:30). Harmony strips to a near-pure D pedal (chroma D 0.96-1.00). Louder and narrower at once — that is the whole section.",
0052:       "role": "grind",
0053:       "start_frac": 0.492
0054:     },
0055:     {
0056:       "brightness": 0.25,
0057:       "density": 0.7,
0058:       "end_frac": 1.0,
0059:       "energy": 0.85,
0060:       "name": "Finale",
0061:       "notes": "Opens on the loudest single window in the track (-2.4dB at 7:20), then a -21.9dB cut at 7:35 — the finale interrupts itself — then climbs back to -2.7dB at 8:00 and ends loud-and-dark (-7.1dB, centroid 749Hz, rolloff 990Hz). No fade. End on D, at the ceiling.",
0062:       "role": "finale",
0063:       "start_frac": 0.887
0064:     }
0065:   ],
0066:   "source_track": "YOLO SNIPES - TIMETABLE",
0067:   "status": "analyzed — 6 sections from features + transcript JSONs (5 suggested boundaries + tempo-step boundary at 180s), 2026-11-06"
0068: }
```

### `app/src/main/assets/style_profiles/user_and_machine.json` (66 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "One groove, one valley, one restart. Quiet intro (mean -27.2dB) -> Eb-minor plateau (-21 to -23dB) -> 15s valley at 3:50 (-30.0dB) where the root slips Eb->D -> rebuild in D minor -> loudest close: final 30s mean -17.9dB, ends at peak (-17.6dB) with a hard stop at 7:32.4, no fade, no coda. Dynamic range 12.9dB. The valley is the hinge; the ending is the opposite of ARTIFICIAL INSTRUMENTS' dark coda - this one stops at its loudest."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "sub",
0007:     "bpm": 144,
0008:     "drums": "unknown (no drum/onset data in features JSON - pattern not established; do not assume four-on-the-floor)",
0009:     "mood": "dark",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "min"
0014:       ],
0015:       [
0016:         "{iv}",
0017:         "min"
0018:       ],
0019:       [
0020:         "{v}",
0021:         "min"
0022:       ]
0023:     ],
0024:     "progression_alt_semitone_slip": [
0025:       [
0026:         "{root}",
0027:         "min"
0028:       ],
0029:       [
0030:         "{root-1}",
0031:         "min"
0032:       ]
0033:     ]
0034:   },
0035:   "harmony": {
0036:     "home_scale": "Eb natural minor (Eb F Gb Ab Bb Cb Db) for 0:00-3:50; root slips a semitone to D natural minor (D E F G A Bb C) across the 3:50-4:05 valley and never returns; ends on the D-minor tonic at peak level, no resolution",
0037:     "progression_degrees": [
0038:       "i",
0039:       "iv",
0040:       "v"
0041:     ],
0042:     "signature_devices": [
0043:       "Semitone root slip across a valley: hold one minor root ~half the track, drop level 11+ dB for ~15s, restart on the root a semitone lower with level rebuilding behind it.",
0044:       "Blurred third, not toggled: minor and major thirds at comparable chroma strength over the D root (F 0.50/F# 0.46 at 320s; F 0.60/F# 0.51 at 340s) - both present at once, never alternating on a cycle.",
0045:       "Persistent bII color: Eb stays at 0.34-0.61 chroma through the whole D-minor half.",
0046:       "No raised leading tone, no V-i cadences, no secondary dominants - never resolve; ends on the second tonic at maximum level."
0047:     ]
0048:   },
0049:   "rhythm": {
0050:     "drum_pattern": "unknown (no drum/onset data in features JSON)",
0051:     "signature_devices": [
0052:       "Downbeat grid ~1.716s spacing (35.0 downbeats/min, 259 timestamps); beat_times_s are downbeats, not beats (n_beats 1035 = 259 bars x 4).",
0053:       "Tempo ~140-144, steady: global estimate 143.6 BPM; per-minute estimator claims 136.0 for 0-120s then 143.6, but downbeat spacing gives ~139.1 then ~140.1 - the step is unverified, no accelerando.",
0054:       "No drum/onset data: groove pattern, backbeat, swing and polyrhythm are undetermined from these features - do not import claims from other tracks.",
0055:       "The valley as hinge: the only break, 15s at 3:50 (51% runtime), -30.0dB with centroid halved - the single structural event in 7:32."
0056:     ]
0057:   },
0058:   "tempo": {
0059:     "feel": "Steady grid, no verified accelerando and no pulse dissolution. Global estimate 143.6 BPM; per-minute estimator 136.0 for 0-120s then 143.6, but downbeat spacing (~1.716s mean) implies ~139.9 BPM throughout, so treat tempo as ~140-144 and the 2:00 step as estimator output, not a verified fact. No drum/onset data, so groove feel (four-floor vs other) is undetermined.",
0060:     "global_bpm": 143.6
0061:   },
0062:   "timbre": {
0063:     "palette_notes": "Bright, steady top end as the default state: centroid ~3000-3600Hz through the body (max 3821Hz at 85s), rolloff 5600-7800Hz (max 7832Hz at 175s), bandwidth ~2600-3300Hz. ZCR mean 0.118, max 0.215 - moderate, no near-white-noise burst signature (no 'digital shrapnel' claim supportable). Darkness only visits structural joints: valley centroid 1610Hz at 230s (MFCC1 -269.2), and the final 2.4s stamp at 966Hz / rolloff 1843Hz / ZCR 0.0514 / MFCC1 -302.0 - loud (-17.6dB) AND dark at once. Opening window MFCC1 -337.8, sparsest sound in the track. No f0, stereo, flatness or limiter data in this features file - sub frequencies, width and limiter behavior are unreported, not absent."
0064:   },
0065:   "track": "YOLO SNIPES - USER & MACHINE"
0066: }
```

### `app/src/main/assets/style_profiles/user_and_machine_template.json` (78 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "Persistence-as-form: hold one minor groove for half the track, drop the floor out for fifteen seconds, restart a semitone lower, and grind louder until the machine is switched off at its peak. One valley, one semitone slip, no comedown, no coda — the opposite answer to ARTIFICIAL INSTRUMENTS' dark coda: this one stops at its loudest.",
0003:   "name": "user_and_machine",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.4,
0007:       "density": 0.3,
0008:       "end_frac": 0.0663,
0009:       "energy": 0.22,
0010:       "name": "Intro",
0011:       "notes": "Quietest passage (mean -27.2dB RMS). Sparsest sound in the track at 0:00 (MFCC1 -337.8); first layer enters ~7s. Centroid climbs 1373 to ~2800Hz as layers enter. Patient, low, dark start.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.75,
0017:       "density": 0.7,
0018:       "end_frac": 0.2653,
0019:       "energy": 0.55,
0020:       "name": "Groove A (Eb minor)",
0021:       "notes": "First plateau, Eb natural minor, i-iv-v color. Per-minute tempo 136.0. Steady bright top end (centroid ~3000-3600Hz). Let the groove run unbroken — no cuts, no false drops.",
0022:       "role": "statement",
0023:       "start_frac": 0.0663
0024:     },
0025:     {
0026:       "brightness": 0.8,
0027:       "density": 0.75,
0028:       "end_frac": 0.5084,
0029:       "energy": 0.68,
0030:       "name": "Groove A' (Eb minor, louder)",
0031:       "notes": "Same Eb-minor material, slightly louder (means -20.9 to -21.2dB), per-minute tempo 143.6 (step unverified by downbeat grid). Local peaks -18.2dB at 3:40, -18.5dB at 3:45 — the climb right before the floor drops out.",
0032:       "role": "statement",
0033:       "start_frac": 0.2653
0034:     },
0035:     {
0036:       "brightness": 0.3,
0037:       "density": 0.15,
0038:       "end_frac": 0.5416,
0039:       "energy": 0.1,
0040:       "name": "The valley (hinge)",
0041:       "notes": "The track's only break, 15s at 51% runtime. RMS -30.0dB at 4:00 (11.5dB fall in 15s), centroid halved to 1610Hz, MFCC1 -269.2. The root slips Eb->D inside the valley. Deep but not silence — the machine idles, it doesn't stop.",
0042:       "role": "fracture",
0043:       "start_frac": 0.5084
0044:     },
0045:     {
0046:       "brightness": 0.6,
0047:       "density": 0.55,
0048:       "end_frac": 0.6631,
0049:       "energy": 0.45,
0050:       "name": "Rebuild (D minor)",
0051:       "notes": "Restart a semitone lower. Level climbs from -28.1dB back to -21.5dB; centroid recovers to ~3000Hz. The rebuild IS the section — the machine coming back online on a lower gear.",
0052:       "role": "tension",
0053:       "start_frac": 0.5416
0054:     },
0055:     {
0056:       "brightness": 0.7,
0057:       "density": 0.7,
0058:       "end_frac": 0.8621,
0059:       "energy": 0.6,
0060:       "name": "Plateau (D minor)",
0061:       "notes": "Steady grind in D minor with a blurred third (F and F# at comparable strength — never resolve the color). Two brief pullbacks (6:10-6:15 to -27.9dB; 6:30 to -26.0dB with the track's loudest peak, -6.5dB) that rebound within one window.",
0062:       "role": "grind",
0063:       "start_frac": 0.6631
0064:     },
0065:     {
0066:       "brightness": 0.65,
0067:       "density": 0.9,
0068:       "end_frac": 1.0,
0069:       "energy": 0.9,
0070:       "name": "Final push (end at peak)",
0071:       "notes": "Loudest sustained passage (mean -17.9dB for 7:00-7:30, max window -17.2dB at 7:10). Final window loud (-17.6dB) AND spectrally collapsed (centroid 966Hz, rolloff 1843Hz) — a dark stamp at full volume. Hard stop at 7:32.4, no fade, no coda. Reserve the dynamic maximum for the ending.",
0072:       "role": "finale",
0073:       "start_frac": 0.8621
0074:     }
0075:   ],
0076:   "source_track": "YOLO SNIPES - USER & MACHINE",
0077:   "status": "analyzed — 7 sections from features + transcript JSONs (dynamics, chroma/key, spectral), 2026-11-06; no drum/onset, f0, stereo or limiter data in features — groove pattern undetermined"
0078: }
```

### `app/src/main/assets/style_profiles/zero_day.json` (68 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "arc": {
0003:     "energy_shape_notes": "Long flat plateau (~-16 to -17dB RMS for 5+ min) -> 85s climb (6:00-7:25, peak -0.5dB at 7:10) -> deepest valley (7:25-8:00, mean -21.0dB, min -23.7dB at 7:40) -> final climb that never comes back down. Finale (10:33-11:14) is the loudest sustained section (mean -12.1dB, track-max -9.1dB RMS at 11:05) and the track hard-stops at that maximum, no fade. Dynamic range 18.9dB spent in one direction: upward. The quietest passage buys the loudest ending."
0004:   },
0005:   "generator_hints": {
0006:     "bass": "sub",
0007:     "bpm": 136,
0008:     "drums": "unverified - no onset/drum data in features JSON; tempo grid only, do not assume four-on-the-floor",
0009:     "mood": "dark",
0010:     "progression": [
0011:       [
0012:         "{root}",
0013:         "min"
0014:       ],
0015:       [
0016:         "{iv}",
0017:         "min"
0018:       ],
0019:       [
0020:         "{v}",
0021:         "min"
0022:       ]
0023:     ],
0024:     "progression_alt_third_toggle": [
0025:       [
0026:         "{root}",
0027:         "min"
0028:       ],
0029:       [
0030:         "{root}",
0031:         "maj"
0032:       ]
0033:     ],
0034:     "tempo_step_at_s": 480.4,
0035:     "tempo_step_bpm": 143.6
0036:   },
0037:   "harmony": {
0038:     "home_scale": "F natural minor (F G Ab Bb C Db Eb); center migrates F -> Bb (3:30) -> C (7:25); tentative return to F min in final 30s window (confidence 0.745, chroma nearly tied C 0.49 / F 0.47)",
0039:     "progression_degrees": [
0040:       "i",
0041:       "iv",
0042:       "v"
0043:     ],
0044:     "signature_devices": [
0045:       "Third-ambiguous static-root vamp: major and minor thirds coexist on a static root (F: Ab 0.39 vs A 0.33 with E 0.44 vs Eb 0.33 in the same windows). Mixture, NOT a clean toggle cycle - 10s chroma cannot resolve an alternation here.",
0046:       "Flat-side key migration by smuggled centers: each new root (Bb, then C) is already a top-3 chroma pitch in the previous region before it becomes the center.",
0047:       "Eb-min readings inside the Bb region (4:30, 6:30) are iv-chord moments, not key changes.",
0048:       "No leading tones, no V-i cadences anywhere. Final F-min return (if real) lands at maximum volume in the darkest timbre - arrival-by-impact, not resolution."
0049:     ]
0050:   },
0051:   "rhythm": {
0052:     "drum_pattern": "unverified - no onset/drum data; beat_times_s are bar-length downbeats (mean spacing 1.759s -> 136.4 BPM before 8:00, 1.695s -> 141.6 BPM after; n_beats 1549 vs 388 beat-times = 4.0, one beat-time per bar)",
0053:     "signature_devices": [
0054:       "Tempo STEP (not ramp) 136.0 -> 143.6 BPM at 8:00, coinciding with the valley exit and the start of the final climb; per-minute readout flat 136.0 for 8 min then flat 143.6.",
0055:       "143.6 BPM is exactly ARTIFICIAL INSTRUMENTS' global tempo - the penultimate track ends at the closing track's tempo.",
0056:       "Valley-then-louder: deepest sustained valley (7:25-8:00, -23.7dB min) immediately precedes the final climb; nothing after it returns to that level.",
0057:       "No drum-pattern claims are supportable from this data: no four-on-the-floor, backbeat, hat, swing, or polyrhythm statement."
0058:     ]
0059:   },
0060:   "tempo": {
0061:     "feel": "Flat 136.0 BPM grid for 8:00, then a single step to 143.6 BPM for the final 3:14. No accelerando, no rubato observable in per-minute data. The step is the structural marker.",
0062:     "global_bpm": 136.0
0063:   },
0064:   "timbre": {
0065:     "palette_notes": "Bright overall: centroid mean 2788Hz, typically 2500-3500Hz, rolloff mean 5812Hz, ZCR mean 0.1135. Brightest window 3544Hz at 4:40 (ZCR max 0.2004). Two dark pockets mark the hinges: 3:10 centroid 1178Hz / rolloff 2373Hz / ZCR 0.0397 (narrowest, darkest window), and the 7:25-8:00 valley (centroid 1454-2295Hz). Ending inverts loud/bright: centroid falls 2706 -> 1287Hz across 10:40-11:10 while RMS peaks at -9.1dB, ZCR floor 0.0243 at 11:05. MFCC1 spans -256.97 (3:10 hinge) to -27.31 (6:30 climb). No stereo/flatness/synthesis data in features - no width or synthesis-method claims."
0066:   },
0067:   "track": "YOLO SNIPES - ZERO DAY (track 13 of INTERNALISM)"
0068: }
```

### `app/src/main/assets/style_profiles/zero_day_template.json` (98 lines)
*Formatted cleanly from single-line minified JSON on disk.*


```json
0001: {
0002:   "description": "A countdown that detonates at zero instead of resolving: a long flat plateau, one climb, the deepest valley placed right before the point of no return, then a final climb that never comes back down — ending at the track's loudest moment, loud and dark at once, with a tentative return to the home key landing as impact rather than resolution.",
0003:   "name": "zero_day",
0004:   "sections": [
0005:     {
0006:       "brightness": 0.5,
0007:       "density": 0.2,
0008:       "end_frac": 0.0445,
0009:       "energy": 0.2,
0010:       "name": "Intro",
0011:       "notes": "Cold open at -27.9dB, the quietest window in the track. Sparse, near-silence; build to ~-17dB by 0:30.",
0012:       "role": "establish",
0013:       "start_frac": 0.0
0014:     },
0015:     {
0016:       "brightness": 0.55,
0017:       "density": 0.6,
0018:       "end_frac": 0.2795,
0019:       "energy": 0.45,
0020:       "name": "First statement (F)",
0021:       "notes": "Long level plateau, mean -17.0dB. F center with third ambiguity (F min -> F maj key flip at 2:00 is mixture on a static root, not modulation). Hold the pressure flat — do not build yet.",
0022:       "role": "statement",
0023:       "start_frac": 0.0445
0024:     },
0025:     {
0026:       "brightness": 0.2,
0027:       "density": 0.25,
0028:       "end_frac": 0.2984,
0029:       "energy": 0.25,
0030:       "name": "Hinge pocket",
0031:       "notes": "13s dip. Darkest, narrowest timbre in the track (centroid 1178Hz at 3:10, ZCR 0.0397), RMS to -23.0dB. Darkness marks the direction change.",
0032:       "role": "fracture",
0033:       "start_frac": 0.2795
0034:     },
0035:     {
0036:       "brightness": 0.6,
0037:       "density": 0.65,
0038:       "end_frac": 0.5338,
0039:       "energy": 0.5,
0040:       "name": "Bb statement",
0041:       "notes": "Center moves to Bb (smuggled in: already a top-3 chroma pitch in the F sections). Plateau continues; brightest timbre in the track (centroid 3544Hz at 4:40). Let it ride.",
0042:       "role": "statement",
0043:       "start_frac": 0.2984
0044:     },
0045:     {
0046:       "brightness": 0.6,
0047:       "density": 0.75,
0048:       "end_frac": 0.6607,
0049:       "energy": 0.75,
0050:       "name": "Climb",
0051:       "notes": "The only sustained rise in the first half: 30s means -14.6 -> -13.3 -> -13.2dB. Peak -0.5dB at 7:10, the loudest peak in the track — then cut it off, do not dwell.",
0052:       "role": "tension",
0053:       "start_frac": 0.5338
0054:     },
0055:     {
0056:       "brightness": 0.35,
0057:       "density": 0.2,
0058:       "end_frac": 0.7124,
0059:       "energy": 0.2,
0060:       "name": "Valley",
0061:       "notes": "Deepest sustained passage (mean -21.0dB, min -23.7dB at 7:40), dark timbre (centroid 1454-2295Hz). The last quiet thing in the track. The tempo step lands at its end.",
0062:       "role": "contrast",
0063:       "start_frac": 0.6607
0064:     },
0065:     {
0066:       "brightness": 0.55,
0067:       "density": 0.7,
0068:       "end_frac": 0.8452,
0069:       "energy": 0.6,
0070:       "name": "Rebuild at 143.6",
0071:       "notes": "Tempo STEPS 136.0 -> 143.6 BPM at 8:00 (no ramp) as the valley ends; center moves to C minor. RMS mean -15.2dB and climbing. 143.6 is the closing track's tempo — the handoff is in the number.",
0072:       "role": "tension",
0073:       "start_frac": 0.7124
0074:     },
0075:     {
0076:       "brightness": 0.55,
0077:       "density": 0.8,
0078:       "end_frac": 0.9386,
0079:       "energy": 0.75,
0080:       "name": "Final climb",
0081:       "notes": "30s means -14.2 -> -13.6dB. No dips back to the valley — the track never returns to that level. Keep climbing.",
0082:       "role": "grind",
0083:       "start_frac": 0.8452
0084:     },
0085:     {
0086:       "brightness": 0.3,
0087:       "density": 0.85,
0088:       "end_frac": 1.0,
0089:       "energy": 1.0,
0090:       "name": "Finale (loud-dark ending)",
0091:       "notes": "Loudest section (mean -12.1dB, track-max -9.1dB RMS at 11:05) while the timbre darkens (centroid 2706 -> 1287Hz, ZCR floor 0.0243). Loud AND dark at once. Hard stop at the maximum — a stomp, not a fade. Tentative F-min return in the final window lands as impact, not resolution.",
0092:       "role": "finale",
0093:       "start_frac": 0.9386
0094:     }
0095:   ],
0096:   "source_track": "YOLO SNIPES - ZERO DAY (track 13 of INTERNALISM)",
0097:   "status": "analyzed — 9 sections from features + transcript JSONs (dynamics 5s RMS, chroma/key 10s/30s, spectral 5s, tempo grid), 2026-11-06; internal breaks at 0:30/6:00/9:30 inferred from RMS/key, not detector boundaries"
0098: }
```

