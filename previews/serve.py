#!/usr/bin/env python3
"""Local preview of draft notes, shown the way refueler.io will show them.

    python3 previews/serve.py            # then open http://localhost:4174/preview/n1/

/preview/<key>/ renders drafts/<key>-*.md into the built refueler.io note template, fresh on every
request (edit the draft, refresh the page). Every other path is served from refueler.io's built
site (../refueler.io/_site) so styles, fonts and the theme switch match the live site.
Nothing is written to disk. The site's analytics script is removed from previews.
"""
import html, http.server, os, re, socketserver, sys
from pathlib import Path

PORT = int(os.environ.get("PORT", 4174))
LEGEND = Path(__file__).resolve().parent.parent
SITE = LEGEND.parent / "refueler.io" / "_site"
TEMPLATE = SITE / "notes" / "what-a-subpoena-gets" / "index.html"


# ── Markdown, the small subset the drafts use ──────────────────────────────

def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")

def inline(text, notes):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"==(.+?)==", r'<span class="shimmer">\1</span>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    def ref(m):
        key = m.group(1)
        if key not in notes:
            notes.append(key)
        n = notes.index(key) + 1
        return f'<sup class="fn-ref" id="ref-{key}"><a href="#fn-{key}">{n}</a></sup>'
    return re.sub(r"\[\^([\w-]+)\]", ref, text)

def render(md):
    meta = {}
    m = re.match(r"---\n(.*?)\n---\n", md, re.S)
    if m:
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
        md = md[m.end():]
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)

    defs = {}
    def take_def(m):
        defs[m.group(1)] = m.group(2).strip()
        return ""
    md = re.sub(r"^\[\^([\w-]+)\]:\s*(.+)$", take_def, md, flags=re.M)

    notes, out = [], []
    blocks = [b for b in re.split(r"\n\s*\n", md.strip()) if b.strip()]
    for b in blocks:
        lines = b.strip("\n").splitlines()
        first = lines[0]
        if first.startswith("## "):
            t = first[3:].strip()
            out.append(f'<h2 id="{slugify(t)}">{inline(t, notes)}</h2>')
        elif first.startswith("### "):
            t = first[4:].strip()
            out.append(f'<h3 id="{slugify(t)}">{inline(t, notes)}</h3>')
        elif first.startswith("|"):
            rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
            head, body = rows[0], [r for r in rows[2:]]
            t = ['<div class="table-group"><div class="table-wrap"><table class="data-table compare-table">']
            t.append("<thead><tr>" + "".join(f"<th>{inline(c, notes)}</th>" for c in head) + "</tr></thead><tbody>")
            for r in body:
                t.append("<tr>" + "".join(f"<td>{inline(c, notes)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div></div>")
            out.append("".join(t))
        elif first.startswith("> "):
            # A key point in a card, marked with "> " in the draft.
            text = " ".join(l.lstrip("> ").strip() for l in lines)
            out.append(f'<aside class="key-card"><p>{inline(text, notes)}</p></aside>')
        elif re.match(r"[-*] ", first):
            items, cur = [], []
            for l in lines:
                if re.match(r"[-*] ", l):
                    if cur: items.append(" ".join(cur))
                    cur = [l[2:].strip()]
                else:
                    cur.append(l.strip())
            items.append(" ".join(cur))
            out.append("<ul>" + "".join(f"<li>{inline(i, notes)}</li>" for i in items) + "</ul>")
        elif re.fullmatch(r"\*[^*].*[^*]\*", " ".join(l.strip() for l in lines)) and out and "table-group" in out[-1]:
            # An italic line straight after a table is its legend, as on the live site.
            text = " ".join(l.strip() for l in lines)[1:-1]
            out.append(f'<p class="table-legend">{inline(text, notes)}</p>')
        else:
            out.append(f"<p>{inline(' '.join(l.strip() for l in lines), notes)}</p>")

    if notes:
        li = "".join(
            f'<li id="fn-{k}">{inline(defs.get(k, "[missing source]"), [])} '
            f'<a href="#ref-{k}" aria-label="Back to text">↩</a></li>' for k in notes)
        out.append(f'<section class="fn-list"><h2 id="sources">Sources</h2><ol>{li}</ol></section>')
    return meta, "\n\n".join(out)


# ── Page ───────────────────────────────────────────────────────────────────

PREVIEW_CSS = """
<style>
  .draft-banner { font-family: var(--font-mono, monospace); font-size: 0.75rem; letter-spacing: .04em;
    text-transform: uppercase; padding: .5rem 1rem; text-align: center;
    background: rgba(200,169,110,.16); color: inherit; border-bottom: 1px solid rgba(200,169,110,.5); }
  .article-body sup.fn-ref { font-size: .7em; line-height: 0; margin-left: 1px; }
  .article-body sup.fn-ref a { text-decoration: none; }
  .article-body > ul { margin: 0 0 1.5rem; }  /* notes.css has no list spacing yet; port with the shimmer */
  .article-body .fn-list ol { font-size: .875rem; line-height: 1.55; padding-left: 1.25rem; }
  .article-body .fn-list li { margin-bottom: .5rem; }
  .article-body .compare-table td { text-align: left; vertical-align: top; white-space: normal; }
  .article-body .compare-table td:first-child { white-space: normal; }
  /* Key point in a card: the site's square box, with the gold left edge in Carbon. Port to notes.css. */
  .article-body .key-card { max-width: 68ch; margin: 2.25rem 0; padding: 1.5rem 1.75rem; background: var(--surface);
    border: var(--border-weight) solid var(--border); border-left: 2px solid var(--fg); }
  [data-theme="carbon"] .article-body .key-card { border-left-color: var(--accent); }
  .article-body .key-card p { margin: 0; color: var(--fg); }
  /* Shimmer: one low-key gold pass across a phrase, then a long rest. From NutPub's tagline shine.
     Mark it in a draft as ==phrase==. Port to notes.css before publishing. */
  .article-body .shimmer { color: transparent; -webkit-background-clip: text; background-clip: text;
    background: linear-gradient(100deg, var(--fg) 42%, var(--accent) 50%, var(--fg) 58%) 96% 0 / 300% 100%;
    -webkit-background-clip: text; background-clip: text; -webkit-box-decoration-break: clone; box-decoration-break: clone;
    animation: note-shine 6s linear infinite; }
  /* 6 s cycle: a 1.5 s pass, then 4.5 s at rest. */
  @keyframes note-shine { 0%, 75% { background-position: 96% 0; } 99.9% { background-position: 4% 0; } 100% { background-position: 96% 0; } }
  @media (prefers-reduced-motion: reduce) { .article-body .shimmer { animation: none; color: var(--fg); background: none; } }
</style>
"""

def page(draft_path):
    meta, body = render(draft_path.read_text())
    t = TEMPLATE.read_text()
    title = meta.get("title", draft_path.stem)
    eyebrow = [e.strip() for e in meta.get("eyebrow", "").split("·") if e.strip()]
    t = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)} · Refueler Notes (draft)</title>", t, flags=re.S)
    t = re.sub(r'<script src="/analytics.js"[^>]*></script>', "", t)
    t = t.replace("</head>", PREVIEW_CSS + "</head>", 1)
    t = t.replace("<body>", f'<body>\n<div class="draft-banner">Local preview · {html.escape(meta.get("draft", "draft"))} · not published</div>', 1)
    dots = '<span class="eyebrow-dot"></span>'.join(f"<span>{html.escape(e)}</span>" for e in eyebrow)
    header = f"""<p class="breadcrumb">
    <a href="/notes/">Notes</a><span class="breadcrumb-sep">/</span>{html.escape(' · '.join(eyebrow))}
  </p>
  <header class="article-header">
    <div class="article-eyebrow">{dots}</div>
    <h1 class="article-title">{html.escape(title)}</h1>
    <p class="article-standfirst">{html.escape(meta.get("standfirst", ""))}</p>
    <div class="article-meta"><span>{html.escape(meta.get("date", ""))}</span><span class="meta-dot"></span><span>{html.escape(meta.get("readTime", ""))} read</span></div>
  </header>
  <article class="article-body">
{body}
  </article>"""
    start = t.index('<p class="breadcrumb">')
    end = t.index("</article>") + len("</article>")
    t = t[:start] + header + t[end:]
    # Drop the template article's own modals (its full-screen table), kept between the article and the footer.
    a = t.index("</article>") + len("</article>")
    f = t.index('<footer class="site-footer"')
    return t[:a] + "\n</div><!-- /article-wrap -->\n\n" + t[f:]


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(SITE), **kw)

    def do_GET(self):
        m = re.match(r"^/preview/([\w-]+)/?$", self.path.split("?")[0])
        if m:
            found = sorted((LEGEND / "drafts").glob(f"{m.group(1)}-*.md"))
            if not found:
                self.send_error(404, f"No draft drafts/{m.group(1)}-*.md")
                return
            data = page(found[0]).encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        super().do_GET()

    def log_message(self, fmt, *args):
        sys.stderr.write("%s\n" % (fmt % args))


if __name__ == "__main__":
    if not TEMPLATE.exists():
        sys.exit(f"Template missing: {TEMPLATE}. Build refueler.io first (npx @11ty/eleventy).")
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("127.0.0.1", PORT), Handler) as s:
        print(f"Preview: http://localhost:{PORT}/preview/n1/", flush=True)
        s.serve_forever()
