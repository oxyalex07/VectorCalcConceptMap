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
OUT_NOTES = VAULT / "notes.html"
ORDER_FILE = Path(__file__).parent / "order.txt"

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


def slugify(name, used):
    """URL-safe anchor for a note, e.g. 'Path Independence' -> 'path-independence'."""
    base = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "note"
    slug, i = base, 2
    while slug in used:
        slug, i = f"{base}-{i}", i + 1
    used.add(slug)
    return slug


def course_order(paths):
    """Note names in the order they were covered.

    Names listed in scripts/order.txt come first, in that order; any other notes
    follow by creation date, so new notes show up without editing the list.
    """
    listed = []
    if ORDER_FILE.exists():
        listed = [l.strip() for l in ORDER_FILE.read_text(encoding="utf-8").splitlines()
                  if l.strip() and not l.lstrip().startswith("#")]
    rank = {name: i for i, name in enumerate(listed)}

    def created(p):
        st = p.stat()
        return getattr(st, "st_birthtime", st.st_mtime)

    return [p.stem for p in sorted(paths, key=lambda p: (0, rank[p.stem], 0) if p.stem in rank else (1, 0, created(p)))]


def build_data():
    nodes, edges, paths, used = {}, [], [], set()
    for p in note_files():
        paths.append(p)
        fm, body = split_note(p)
        folder = "" if p.parent == VAULT else p.parent.relative_to(VAULT).as_posix()
        nodes[p.stem] = {"id": p.stem, "label": p.stem, "folder": folder, "body": body_html(body),
                         "slug": slugify(p.stem, used),
                         "hub": bool(folder) and p.stem == Path(folder).name}   # topic folder note
        for prop, targets in connections(fm).items():
            for t in targets:
                edges.append({"from": p.stem, "to": t, "type": prop})
    for i, name in enumerate(course_order(paths)):
        nodes[name]["order"] = i
    for e in edges:  # links to notes that don't exist yet
        if e["to"] not in nodes:
            nodes[e["to"]] = {"id": e["to"], "label": e["to"], "folder": "", "body": "", "missing": True,
                              "slug": slugify(e["to"], used), "order": 10_000}
    return {"nodes": list(nodes.values()), "edges": edges}


PAGES = [("index.html", "2D Graph"), ("3d.html", "3D Graph"), ("notes.html", "Notes")]


def nav(active):
    """Tab bar shared by all pages."""
    active_attr = ' class="active"'
    tabs = "".join(f'<a href="{href}"{active_attr if href == active else ""}>{name}</a>'
                   for href, name in PAGES)
    return f"""<style>
  nav.tabs {{ height:46px; display:flex; align-items:center; gap:4px; padding:0 16px; background:#18181d;
             border-bottom:1px solid #33333d; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; flex-shrink:0; }}
  nav.tabs .brand {{ font-weight:600; font-size:14px; color:#dcddde; margin-right:18px; white-space:nowrap; }}
  nav.tabs a {{ color:#8a8f98; text-decoration:none; font-size:13.5px; padding:6px 12px; border-radius:6px; }}
  nav.tabs a:hover {{ background:#26262e; color:#dcddde; }}
  nav.tabs a.active {{ background:#2f2f3a; color:#fff; }}
  @media (max-width: 600px) {{
    nav.tabs {{ padding:0 10px; gap:2px; overflow-x:auto; }}
    nav.tabs .brand {{ margin-right:8px; font-size:17px; }}
    nav.tabs .brand .full {{ display:none; }}
    nav.tabs a {{ padding:7px 11px; font-size:14px; white-space:nowrap; }}
  }}
</style>
<nav class="tabs"><span class="brand">∇<span class="full"> Vector Calculus Concept Map</span></span>{tabs}</nav>"""




def main():
    data = build_data()
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    here = Path(__file__).parent
    controls_js = (here / "controls.js").read_text(encoding="utf-8")
    for template, out in (("template_2d.html", OUT), ("template_3d.html", OUT_3D),
                          ("template_notes.html", OUT_NOTES)):
        page = (here / template).read_text(encoding="utf-8")
        page = (page.replace("__NAV__", nav(out.name))
                    .replace("__CONTROLS_JS__", controls_js)
                    .replace("__DATA__", payload))
        out.write_text(page, encoding="utf-8")
    print(f"Wrote {OUT.name}, {OUT_3D.name}, {OUT_NOTES.name}: "
          f"{len(data['nodes'])} notes, {len(data['edges'])} connections")

if __name__ == "__main__":
    main()
