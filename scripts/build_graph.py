#!/usr/bin/env python3
"""Build index.html: an interactive concept-map graph of the vault's typed connections.

Reads each note's properties (builds-on / implies / equivalent / analogous) and
writes a self-contained page (vis-network for the graph, KaTeX for the math).
Run from anywhere:  python3 scripts/build_graph.py
"""
import html
import json
import re
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
OUT = VAULT / "index.html"
OUT_3D = VAULT / "3d.html"

TYPES = ["builds-on", "implies", "equivalent", "analogous"]
SKIP_DIRS = {".obsidian", ".git", ".claudian", ".trash", "scripts"}
LINK = re.compile(r"\[\[([^\]|#]+)")


def note_files():
    for p in sorted(VAULT.rglob("*.md")):
        rel = p.relative_to(VAULT)
        if rel.parts[0] in SKIP_DIRS or rel == Path("README.md"):
            continue
        yield p


def split_note(path):
    """Return (properties text, body text)."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return "", text
    end = text.find("\n---", 4)
    return text[4:end], text[end + 4:].lstrip("\n")


def connections(fm):
    """{type: [target names]} from a properties block."""
    out, key = {}, None
    for line in fm.splitlines():
        m = re.match(r"^([\w-]+):\s*(.*)$", line)
        if m:
            key, vals = m.group(1), LINK.findall(m.group(2))
        elif key and line.lstrip().startswith("- "):
            vals = LINK.findall(line)
        else:
            continue
        if key in TYPES:
            out.setdefault(key, []).extend(v.strip() for v in vals)
    return out


def body_html(body):
    """Note body -> simple HTML (math left as $...$ for KaTeX)."""
    body = re.sub(r"%% Begin Waypoint %%.*?%% End Waypoint %%", "", body, flags=re.S)
    body = re.sub(r"%%.*?%%", "", body, flags=re.S)
    body = re.sub(r"^## In this topic\s*$", "", body, flags=re.M)
    # drop empty sections like "**Why:** " with nothing after them
    body = re.sub(r"^\*\*[^*]+:\*\*\s*$", "", body, flags=re.M)
    body = html.escape(body.strip(), quote=False)
    body = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", body)
    body = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", lambda m: m.group(2) or m.group(1), body)
    return re.sub(r"\n{2,}", "<br><br>", body).replace("\n", "<br>")


def build_data():
    nodes, edges = {}, []
    for p in note_files():
        fm, body = split_note(p)
        folder = "" if p.parent == VAULT else p.parent.relative_to(VAULT).as_posix()
        nodes[p.stem] = {"id": p.stem, "label": p.stem, "folder": folder, "body": body_html(body)}
        for prop, targets in connections(fm).items():
            for t in targets:
                edges.append({"from": p.stem, "to": t, "type": prop})
    for e in edges:  # links to notes that don't exist yet
        if e["to"] not in nodes:
            nodes[e["to"]] = {"id": e["to"], "label": e["to"], "folder": "", "body": "", "missing": True}
    return {"nodes": list(nodes.values()), "edges": edges}


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vector Calculus Concept Map</title>
<script src="https://unpkg.com/vis-network@9.1.9/standalone/umd/vis-network.min.js"></script>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<style>
  :root { --bg:#1e1e24; --panel:#26262e; --text:#dcddde; --muted:#8a8f98; }
  * { box-sizing:border-box; }
  body { margin:0; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; background:var(--bg); color:var(--text); display:flex; height:100vh; }
  #graph { flex:1; }
  aside { width:340px; background:var(--panel); padding:18px; overflow-y:auto; border-left:1px solid #33333d; }
  h1 { font-size:18px; margin:0 0 4px; }
  .sub { color:var(--muted); font-size:13px; margin-bottom:10px; }
  a.switch { display:inline-block; font-size:13px; color:#93c5fd; text-decoration:none; margin-bottom:14px; }
  .legend label { display:flex; align-items:center; gap:8px; font-size:14px; margin:6px 0; cursor:pointer; }
  .swatch { width:26px; height:0; border-top:3px solid; }
  .swatch.dash { border-top-style:dashed; }
  .hint { color:var(--muted); font-size:12px; margin-top:10px; }
  #note { margin-top:18px; border-top:1px solid #33333d; padding-top:14px; }
  #note h2 { font-size:16px; margin:0 0 10px; }
  #note .body { font-size:14px; line-height:1.55; }
  #note .conn { margin-top:12px; font-size:13px; color:var(--muted); }
  #note .conn b { color:var(--text); }
  .katex-display { overflow-x:auto; overflow-y:hidden; }
</style>
</head>
<body>
<div id="graph"></div>
<aside>
  <h1>Vector Calculus Concept Map</h1>
  <div class="sub">How the ideas build on each other</div>
  <a class="switch" href="3d.html">View in 3D →</a>
  <div class="legend" id="legend"></div>
  <div class="hint">Drag nodes · scroll to zoom · click a node to read it · toggle types above</div>
  <div id="note"><div class="body" style="color:var(--muted)">Click a node to see its note.</div></div>
</aside>
<script>
const DATA = __DATA__;
const TYPE = {
  "builds-on":  {color:"#3b82f6", label:"builds-on",  desc:"made from"},
  "implies":    {color:"#ef4444", label:"implies",    desc:"leads to"},
  "equivalent": {color:"#a855f7", label:"equivalent", desc:"same thing"},
  "analogous":  {color:"#22c55e", label:"analogous",  desc:"same pattern", dashes:true},
};
const FOLDER_COLORS = {"Line Integrals":"#f97316", "Conservative Vector Fields":"#06b6d4"};
const EXTRA = ["#eab308","#ec4899","#84cc16","#14b8a6","#f43f5e","#8b5cf6"];
let extraIdx = 0;
function folderColor(f) {
  if (!f) return "#9ca3af";
  if (!FOLDER_COLORS[f]) FOLDER_COLORS[f] = EXTRA[extraIdx++ % EXTRA.length];
  return FOLDER_COLORS[f];
}

const byId = Object.fromEntries(DATA.nodes.map(n => [n.id, n]));
const nodes = new vis.DataSet(DATA.nodes.map(n => ({
  id: n.id, label: n.label, shape: "dot", size: 14,
  color: {background: folderColor(n.folder), border: folderColor(n.folder),
          highlight: {background: "#ffffff", border: folderColor(n.folder)}},
  opacity: n.missing ? 0.4 : 1,
  font: {color: "#dcddde", size: 15, strokeWidth: 3, strokeColor: "#1e1e24"},
})));
const allEdges = DATA.edges.map((e, i) => {
  const t = TYPE[e.type];
  return {id: i, from: e.from, to: e.to, type: e.type, label: t.label, dashes: !!t.dashes,
    arrows: e.type === "equivalent" ? "to, from" : "to",
    color: {color: t.color, highlight: t.color, hover: t.color}, width: 2,
    font: {color: t.color, size: 11, strokeWidth: 3, strokeColor: "#1e1e24", align: "middle"},
    smooth: {type: "continuous"}};
});
const edges = new vis.DataSet(allEdges);

const network = new vis.Network(document.getElementById("graph"), {nodes, edges}, {
  physics: {solver: "forceAtlas2Based",
    forceAtlas2Based: {gravitationalConstant: -120, springLength: 170, springConstant: 0.05, avoidOverlap: 0.6},
    stabilization: {iterations: 300}},
  interaction: {hover: true, tooltipDelay: 150},
});

// Legend with on/off toggles per connection type
const hidden = new Set();
const legend = document.getElementById("legend");
for (const [key, t] of Object.entries(TYPE)) {
  const lab = document.createElement("label");
  lab.innerHTML = `<input type="checkbox" checked> <span class="swatch${t.dashes ? " dash" : ""}" style="border-color:${t.color}"></span>
    <span><b style="color:${t.color}">${t.label}</b> <span style="color:#8a8f98">(${t.desc})</span></span>`;
  lab.querySelector("input").addEventListener("change", ev => {
    ev.target.checked ? hidden.delete(key) : hidden.add(key);
    edges.update(allEdges.map(e => ({id: e.id, hidden: hidden.has(e.type)})));
  });
  legend.appendChild(lab);
}

// Click a node: show its note and its connections
function esc(s) { return s.replace(/[&<>]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;"}[c])); }
network.on("click", params => {
  const box = document.getElementById("note");
  if (!params.nodes.length) return;
  const n = byId[params.nodes[0]];
  const out = DATA.edges.filter(e => e.from === n.id), inc = DATA.edges.filter(e => e.to === n.id);
  const list = (arr, other) => arr.map(e =>
    `<div><b style="color:${TYPE[e.type].color}">${e.type}</b> ${esc(other(e))}</div>`).join("");
  box.innerHTML = `<h2>${esc(n.label)}</h2>
    <div class="body">${n.missing ? "<i>This note hasn't been written yet.</i>" : (n.body || "<i>(empty)</i>")}</div>
    ${out.length ? `<div class="conn"><b>This note →</b>${list(out, e => e.to)}</div>` : ""}
    ${inc.length ? `<div class="conn"><b>→ This note</b>${list(inc, e => e.from)}</div>` : ""}`;
  renderMathInElement(box, {delimiters: [
    {left: "$$", right: "$$", display: true}, {left: "$", right: "$", display: false}], throwOnError: false});
});
</script>
</body>
</html>
"""


def main():
    data = build_data()
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    OUT.write_text(TEMPLATE.replace("__DATA__", payload), encoding="utf-8")
    template_3d = (Path(__file__).parent / "template_3d.html").read_text(encoding="utf-8")
    OUT_3D.write_text(template_3d.replace("__DATA__", payload), encoding="utf-8")
    print(f"Wrote {OUT.name} and {OUT_3D.name}: {len(data['nodes'])} notes, {len(data['edges'])} connections")


if __name__ == "__main__":
    main()
