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




def main():
    data = build_data()
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    here = Path(__file__).parent
    controls_js = (here / "controls.js").read_text(encoding="utf-8")
    for template, out in (("template_2d.html", OUT), ("template_3d.html", OUT_3D)):
        page = (here / template).read_text(encoding="utf-8")
        page = page.replace("__CONTROLS_JS__", controls_js).replace("__DATA__", payload)
        out.write_text(page, encoding="utf-8")
    print(f"Wrote {OUT.name} and {OUT_3D.name}: {len(data['nodes'])} notes, {len(data['edges'])} connections")

if __name__ == "__main__":
    main()
