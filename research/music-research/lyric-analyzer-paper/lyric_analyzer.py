#!/usr/bin/env python3
"""Lyric analyzer for YOLO SNIPES. Stdlib only, offline, no API calls.
Reads context, not just words: polysemy load, sense-shift by neighbours,
rhyme architecture, repetition/family recurrence, referent tracking
(it/we/that), semantic fields, flow variance, craft markers.
Usage: python3 lyric_analyzer.py <lyrics.md> [more files...] > report.json
"""
import re, sys, json, math
from collections import Counter, defaultdict

# Sense counts: common-English polysemes + the writer's load-bearing terms.
# Counts are conservative dictionary-sense estimates, labelled as such.
SENSES = {
 "frame":6,"line":9,"weight":7,"measure":8,"field":8,"current":6,"survey":5,
 "tenant":2,"room":5,"skin":5,"want":5,"mean":6,"meaning":4,"sign":7,
 "resonance":4,"frequency":4,"pressure":5,"trap":6,"game":7,"word":6,
 "definition":3,"language":5,"art":5,"make":9,"hold":8,"set":12,"run":11,
 "fall":9,"light":8,"dark":5,"deep":7,"surface":5,"edge":6,"core":5,
 "body":7,"machine":5,"code":6,"system":6,"signal":5,"noise":4,"tone":7,
 "beat":8,"bar":8,"verse":4,"hook":6,"drop":9,"bass":3,"mud":3,"water":5,
 "stone":5,"rock":6,"cave":3,"sky":4,"space":7,"city":3,"street":4,
 "door":5,"wall":5,"glass":5,"mirror":4,"ghost":5,"book":7,"page":5,
 "name":6,"truth":5,"lie":4,"right":8,"wrong":5,"free":8,"still":6,
 "back":9,"down":8,"up":8,"over":9,"through":6,"inside":4,"outside":4,
 "fire":7,"cold":6,"hard":8,"soft":7,"heavy":6,"thin":6,"thick":5,
 "blood":5,"bone":4,"heart":7,"head":9,"hand":7,"eye":6,"voice":6,
 "sound":6,"silence":4,"time":8,"night":4,"day":5,"hour":4,"second":5,
 "point":10,"level":7,"scale":8,"form":8,"shape":6,"structure":5,
 "pattern":6,"order":9,"law":6,"force":7,"power":8,"control":6,
 "god":4,"sin":4,"soul":5,"spirit":6,"faith":5,"prayer":4,"heaven":4,
 "hell":5,"death":5,"life":8,"born":4,"rise":8,"risen":3,"falling":4,
 "king":5,"crown":6,"throne":3,"chain":6,"cage":4,"prison":3,"cell":6,
 "wire":5,"charge":8,"engine":4,"drive":8,"road":5,"bridge":6,"tunnel":4,
 "river":4,"rain":4,"storm":5,"wind":6,"air":6,"breath":5,"mouth":6,
 "tongue":6,"teeth":3,"throat":3,"chest":4,"belly":3,"spine":3,"nerve":4,
 "sense":7,"feel":7,"know":6,"think":6,"see":8,"hear":5,"speak":5,
 "say":5,"tell":6,"call":9,"answer":6,"question":5,"ask":5,"wait":5,
 "stay":6,"leave":7,"come":8,"go":9,"take":10,"give":8,"keep":8,
 "break":10,"broken":5,"crack":7,"split":6,"cut":10,"tear":6,"burn":8,
 "drown":4,"sink":6,"float":6,"climb":5,"crawl":5,"walk":7,"stand":9,
 "sit":6,"sleep":6,"wake":6,"dream":6,"memory":5,"past":5,"future":4,
 "polynomial":2,"approximation":3,"equation":3,"math":2,"number":7,
 "zero":4,"one":6,"nothing":4,"something":3,"everything":3,"anything":3,
 "tenant":2,"rent":5,"own":5,"owner":3,"network":5,"server":3,"screen":6,
 "static":5,"channel":6,"band":7,"wave":7,"vibration":3,"echo":5,
 "shadow":6,"dust":5,"ash":4,"smoke":5,"fog":4,"muddy":3,"dirty":6,
 "clean":7,"pure":5,"raw":6,"real":6,"fake":4,"true":6,"false":5,
 "alone":4,"lonely":3,"together":3,"apart":3,"close":8,"far":5,"near":5,
 "love":6,"hate":4,"fear":5,"anger":4,"hunger":4,"thirst":4,"desire":4,
}
FIELDS = {
 "weight/pressure": "weight pressure heavy stone rock crush press burden load gravity sink drown deep",
 "frame/room": "frame room wall door cage cell trap box lid ceiling floor corner inside outside",
 "machine/signal": "machine code system signal noise static wire charge engine network server screen channel frequency tone",
 "body/skin": "body skin blood bone heart head hand eye voice breath mouth tongue teeth throat chest spine nerve belly",
 "faith/soul": "god sin soul spirit faith prayer heaven hell risen sacred holy angel demon church altar",
 "math/measure": "math polynomial approximation equation number zero measure scale level point pattern structure definition",
 "water/weather": "water river rain storm wind mud muddy flood tide current drown sink float",
 "sky/space": "sky space star moon sun orbit gravity planet cosmic void atmosphere horizon",
 "language/art": "word words language definition meaning sign art song music verse rhyme line speak voice silence",
 "want/need": "want need desire hunger thirst wish crave ache longing",
}
STOP = set("the a an and or but if then else of to in on at for with by from as is are was were be been being it its this that these those i you he she we they me him her us them my your his our their mine yours not no nor so too very can will just don should now".split())

def syllables(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    if len(w) <= 3: return 1
    w = re.sub(r'(?:[^laeiouy]e|ed|es)$', '', w)
    return max(1, len(re.findall(r'[aeiouy]+', w)))

def parse(path):
    text = open(path, encoding='utf-8', errors='ignore').read()
    songs, cur, buf = [], None, []
    for line in text.splitlines():
        m = re.match(r'^#{2,4}\s+(.*)', line)
        if m:
            if cur: songs.append((cur, buf))
            cur, buf = m.group(1).strip(), []
        elif cur is not None:
            buf.append(line)
    if cur: songs.append((cur, buf))
    out = []
    for title, lines in songs:
        if re.search(r'REJECTED|NOT RECOVERED|What is in here|Labels used|Missing|notes \(prose', title, re.I):
            continue
        clean = []
        for ln in lines:
            s = ln.strip()
            if not s or s.startswith(('**','>','- ','Members:','---')): continue
            if re.fullmatch(r'\[.*?\]', s): continue          # [verse] tags
            if re.fullmatch(r'\d{1,2}:\d{2}\s*(AM|PM)?', s, re.I): continue
            s = re.sub(r'\[.*?\]', '', s).strip()
            if len(s.split()) >= 2 and not s.endswith(':'):
                clean.append(s)
        if len(clean) >= 8:   # a real lyric body, not a note
            out.append((title, clean))
    return out

def tokens(lines):
    return re.findall(r"[a-z']+", " ".join(lines).lower())

def rhyme_key(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    m = re.search(r'([aeiouy][a-z]*)$', w)
    return m.group(1)[-3:] if m else w[-3:]

def analyze(songs):
    all_lines = [ln for _, ls in songs for ln in ls]
    toks = tokens(all_lines)
    vocab = Counter(toks)
    content = [t for t in toks if t not in STOP and len(t) > 2]
    # polysemy
    poly = [t for t in toks if SENSES.get(t, 1) >= 4]
    # neighbours for sense-shift: distinct content neighbours per key word
    neigh = defaultdict(set); occ = Counter()
    for ln in all_lines:
        ws = [w for w in tokens([ln]) if w not in STOP]
        for i, w in enumerate(ws):
            if w in SENSES:
                occ[w] += 1
                neigh[w].update(ws[max(0,i-3):i] + ws[i+1:i+4])
    shift = sorted(((w, occ[w], len(neigh[w]), SENSES[w]) for w in occ if occ[w] >= 8),
                   key=lambda x: -x[2])[:18]
    # rhyme: adjacent end words sharing rhyme key; internal rhyme within line
    ends = [tokens([ln])[-1] for ln in all_lines if tokens([ln])]
    adj = sum(1 for a, b in zip(ends, ends[1:]) if rhyme_key(a) == rhyme_key(b) and a != b)
    internal = 0
    for ln in all_lines:
        ws = [w for w in tokens([ln]) if len(w) > 3]
        keys = Counter(rhyme_key(w) for w in ws)
        if any(v >= 2 for v in keys.values()): internal += 1
    # repetition + cross-song 5-gram recurrence (family architecture)
    line_counts = Counter(re.sub(r'\W+', ' ', ln.lower()).strip() for ln in all_lines)
    repeated = [(l, c) for l, c in line_counts.most_common(12) if c >= 3 and len(l) > 12]
    gram_songs = defaultdict(set)
    for title, ls in songs:
        ws = tokens(ls)
        for i in range(len(ws) - 4):
            gram_songs[" ".join(ws[i:i+5])].add(title)
    shared = sorted(((g, len(s)) for g, s in gram_songs.items() if len(s) >= 3),
                    key=lambda x: -x[1])[:14]
    # flow / craft
    lens = [len(tokens([ln])) for ln in all_lines]
    syl = [syllables(t) for t in toks]
    mean_len = sum(lens) / len(lens)
    var = sum((x - mean_len) ** 2 for x in lens) / len(lens)
    enjamb = sum(1 for ln in all_lines if not re.search(r'[.!?…:;]\s*$', ln)) / len(all_lines)
    fields = {}
    for name, words in FIELDS.items():
        ws = set(words.split())
        fields[name] = round(1000 * sum(vocab[w] for w in ws) / len(toks), 1)
    pron = {p: round(1000 * vocab[p] / len(toks), 1)
            for p in ["i", "you", "we", "it", "that", "this", "they", "she", "he"]}
    per_song = []
    for title, ls in songs:
        st = tokens(ls); sv = Counter(st)
        per_song.append({
            "title": re.sub(r'\s*\(#\d+\).*', '', title)[:52],
            "lines": len(ls), "words": len(st),
            "ttr": round(len(sv) / max(1, len(st)), 3),
            "poly_pct": round(100 * sum(1 for t in st if SENSES.get(t, 1) >= 4) / max(1, len(st)), 1),
            "multi_pct": round(100 * sum(1 for t in st if syllables(t) >= 3) / max(1, len(st)), 1),
            "questions": sum(ln.count('?') for ln in ls),
            "neg_per_100": round(100 * sum(sv[w] for w in
                "not no never nothing nobody nowhere cannot can't don't won't isn't ain't".split()) / max(1, len(st)), 1),
        })
    return {
        "songs": len(songs), "lines": len(all_lines), "tokens": len(toks),
        "vocab": len(vocab), "ttr": round(len(vocab) / len(toks), 3),
        "hapax_pct": round(100 * sum(1 for v in vocab.values() if v == 1) / len(vocab), 1),
        "mean_line_words": round(mean_len, 1), "line_len_sd": round(math.sqrt(var), 1),
        "enjambment_proxy_pct": round(100 * enjamb, 1),
        "polysemy_token_pct": round(100 * len(poly) / len(toks), 1),
        "mean_senses_polysemous": round(sum(SENSES[t] for t in poly) / max(1, len(poly)), 2),
        "multisyllabic_pct": round(100 * sum(1 for s in syl if s >= 3) / len(syl), 1),
        "mean_syllables": round(sum(syl) / len(syl), 2),
        "adjacent_end_rhyme_pct": round(100 * adj / max(1, len(ends) - 1), 1),
        "internal_rhyme_line_pct": round(100 * internal / len(all_lines), 1),
        "question_lines_pct": round(100 * sum(1 for ln in all_lines if '?' in ln) / len(all_lines), 1),
        "negation_per_100": round(100 * sum(vocab[w] for w in
            "not no never nothing nobody nowhere cannot can't don't won't isn't ain't".split()) / len(toks), 1),
        "pronouns_per_1000": pron, "semantic_fields_per_1000": fields,
        "top_content_words": Counter(content).most_common(25),
        "sense_shift": [{"word": w, "uses": o, "distinct_neighbours": n, "senses": s}
                        for w, o, n, s in shift],
        "repeated_lines": repeated, "shared_5grams": shared,
        "per_song": sorted(per_song, key=lambda x: -x["words"]),
    }

if __name__ == "__main__":
    songs = []
    for p in sys.argv[1:]:
        songs += parse(p)
    print(json.dumps(analyze(songs), indent=1))
