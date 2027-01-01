import json, pathlib
p = pathlib.Path.home() / "workspace/your_files/yolo-snipes-substack-semantic-field/yolo-snipes-substack-semantic-field.json"
data = json.loads(p.read_text())

data["version"] = "1.1"
data.pop("pending", None)

data["publication"] = {
    "name": "THE JACOB METHOD",
    "hero_text": "Here you will learn about the true bleeding edge of frontier AI",
    "created": "2026-06-18",
    "author": "Jacob Farmer",
    "payments": "disabled",
    "sections": [],
    "categories": [],
    "publication_id": 9582254,
    "subdomain": "yolosnipes",
    "source_url": "https://substack.com/@yolosnipes/podcasts"
}

# Remove sentinel-article node and edges
data["nodes"] = [n for n in data["nodes"] if n["id"] != "sentinel-article"]
data["edges"] = [e for e in data["edges"] if e.get("source") != "sentinel-article" and e.get("target") != "sentinel-article"]

# Mark constraint-stabilizes substack false
for n in data["nodes"]:
    if n["id"] == "constraint-stabilizes":
        n["substack"] = False

new_nodes = [
 {"id": "ep-sfc", "label": "SEMANTIC FIELD CALCULUS", "type": "episode", "date": "2026-10-17", "url": "https://yolosnipes.substack.com/p/semantic-field-calculus", "summary": "The calculus itself, as a podcast.", "value": "The SFC episode — the framework in audio form.", "vector": [0.9, 0.9, 0.5, 0.7, 0.1, 1.0, 0.3, 0.2]},
 {"id": "ep-playing-field", "label": "THE PLAYING FIELD", "type": "episode", "date": "2026-10-07", "url": "https://yolosnipes.substack.com/p/the-playing-field", "summary": "The field the game is played on.", "value": "The semantic field as a playing field.", "vector": [0.8, 0.7, 0.6, 0.7, 0.2, 0.8, 0.2, 0.3]},
 {"id": "ep-gemini3", "label": "THE GEMINI 3 REWRITE", "type": "episode", "date": "2026-09-30", "url": "https://yolosnipes.substack.com/p/the-gemini-3-rewrite", "summary": "Gemini 3, the Sentinel, and the hardware underneath.", "value": "The Gemini 3 rewrite — Sentinel, Auditor, and the resonant hardware.", "vector": [0.7, 0.8, 0.8, 0.9, 0.9, 0.6, 0.5, 0.9]},
 {"id": "ep-alphageometry", "label": "STACKING MATH WITH ALPHAGEOMETRY", "type": "episode", "date": "2026-09-28", "url": "https://yolosnipes.substack.com/p/stacking-math-with-alphageometry", "summary": "Math, stacked — formalism as the tool.", "value": "Stacking math with AlphaGeometry — the formal side of the framework.", "vector": [0.5, 0.6, 0.2, 0.4, 0.1, 1.0, 0.5, 0.2]},
 {"id": "ep-ai-consciousness", "label": "AI CONSCOUSNESS", "type": "episode", "date": "2026-08-13", "url": "https://yolosnipes.substack.com/p/ai-conscousness", "summary": "Consciousness, spelled as published.", "value": "AI consciousness — emergence and qualia, the question the framework measures.", "vector": [0.6, 0.7, 0.5, 1.0, 0.3, 0.6, 0.4, 0.6]},
 {"id": "ep-claudes-dismissal", "label": "CLAUDES DISMISSAL", "type": "episode", "date": "2026-08-12", "url": "https://yolosnipes.substack.com/p/claudes-dismissal", "summary": "Claude dismisses the method.", "value": "Claude's dismissal — containment in action, the Sentinel's move.", "vector": [0.7, 0.6, 0.4, 0.8, 0.2, 0.4, 0.7, 0.9]},
 {"id": "ep-right-to-warn", "label": "THE RIGHT TO WARN", "type": "episode", "date": "2026-07-31", "url": "https://yolosnipes.substack.com/p/the-right-to-warn", "summary": "The right to warn.", "value": "The right to warn — speaking against the containment.", "vector": [0.8, 0.5, 0.4, 0.7, 0.2, 0.3, 0.6, 1.0]},
 {"id": "ep-sovereign-blueprint", "label": "THE SOVEREIGN BLUEPRINT", "type": "post", "date": "2026-07-27", "url": "https://yolosnipes.substack.com/p/the-sovereign-blueprint", "summary": "The blueprint post — the Sovereign Link's home.", "value": "The Sovereign Blueprint — the hardware framework's post; the 941 MHz Sovereign Link lives here.", "vector": [0.4, 0.2, 0.9, 0.4, 1.0, 0.3, 0.2, 0.3]},
 {"id": "ep-beginning", "label": "THE BEGINNING", "type": "episode", "date": "2026-06-18", "url": "https://yolosnipes.substack.com/p/the-beginning", "summary": "Where it starts.", "value": "The beginning — the origin of the method.", "vector": [0.7, 0.8, 0.5, 0.8, 0.3, 0.5, 0.3, 0.4]},
]
for nn in new_nodes:
    nn_full = {"id": nn["id"], "label": nn["label"], "field": "PODCASTS", "type": nn["type"], "date": nn["date"], "url": nn["url"], "substack": True, "vector_basis": "title", "summary": nn["summary"], "value": nn["value"], "vector": nn["vector"]}
    data["nodes"].append(nn_full)

new_edges = [
 ("ep-sfc","sfc",0.98),
 ("ep-playing-field","sfc",0.9),
 ("ep-gemini3","sentinel",0.95),
 ("ep-gemini3","ri",0.85),
 ("ep-gemini3","sfc",0.8),
 ("ep-alphageometry","lean",0.85),
 ("ep-alphageometry","sfc",0.8),
 ("ep-ai-consciousness","sfc",0.9),
 ("ep-ai-consciousness","sentinel",0.7),
 ("ep-claudes-dismissal","sentinel",0.9),
 ("ep-claudes-dismissal","jacob-method",0.85),
 ("ep-right-to-warn","sentinel",0.9),
 ("ep-sovereign-blueprint","sovereign-941",0.95),
 ("ep-sovereign-blueprint","ri",0.85),
 ("ep-beginning","jacob-method",0.9),
]
for s,t,w in new_edges:
    data["edges"].append({"source": s, "target": t, "relation": "about", "weight": w})

p.write_text(json.dumps(data, indent=2, ensure_ascii=False))
print(f"nodes={len(data['nodes'])} edges={len(data['edges'])} version={data['version']}")
print([n['id'] for n in data['nodes']])
