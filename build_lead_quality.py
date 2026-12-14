"""Build lead-quality.html from the round report in the Anne Karin repo."""
import re, markdown, pathlib

SRC = pathlib.Path.home() / "anne-karin-kunsten-a-overbevise/plans/reports/lead-quality-261207-webinar1-3dec.md"
md = SRC.read_text()
title = md.splitlines()[0].lstrip("# ").strip()
md = md.split("\n", 1)[1]
body = markdown.markdown(md, extensions=["tables"])

# Give each h2 an id and build the nav from them.
links = []
def add_id(m):
    text = m.group(1)
    slug = re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", text).lower()).strip("-")
    links.append((slug, re.sub(r"^\d+\.\s*", "", re.sub(r"<[^>]+>", "", text))))
    return f'<h2 id="{slug}">{text}</h2>'
body = re.sub(r"<h2>(.*?)</h2>", add_id, body)
nav = "".join(f'<a href="#{s}">{t}</a>' for s, t in links)

page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Round report 3 Dec</title>
<style>
:root{{--bg:#F8F6F1;--ink:#0F1A2B;--muted:#4A5568;--teal:#3F8F93;--card:#FFFFFF;--line:#D9D4C8;color-scheme:light}}
*{{box-sizing:border-box}}
body{{margin:0;overflow-wrap:anywhere;background:var(--bg);color:var(--ink);font:17px/1.6 -apple-system,'Helvetica Neue',Arial,sans-serif}}
header{{background:var(--ink);color:#fff;padding:40px 16px 28px}}
.wrap{{max-width:860px;margin:0 auto}}
header h1{{font-family:Georgia,serif;font-size:30px;line-height:1.25;margin:0 0 8px}}
header p{{margin:0;color:#C9D3E0}}
nav{{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}}
nav a{{color:#fff;text-decoration:none;border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:6px 14px;font-size:14px}}
main{{padding:8px 16px 64px}}
h2,h3{{font-family:Georgia,serif;line-height:1.25}}
h2{{font-size:26px;margin-top:48px;padding-top:12px;border-top:3px solid var(--teal)}}
h3{{font-size:20px;margin-top:32px}}
table{{border-collapse:collapse;font-size:14px;display:block;overflow-x:auto;max-width:100%;margin:12px 0 20px;background:var(--card)}}
td,th{{border:1px solid var(--line);padding:7px 10px;text-align:left;vertical-align:top}}
th{{background:#ECE7DC}}
code{{background:#ECE7DC;padding:1px 5px;border-radius:4px;font-size:14px}}
</style></head><body>
<header><div class="wrap"><h1>{title}</h1>
<p>Anne Karin Nordskag · Kunsten å overbevise. Aggregates only, no names or emails.</p>
<nav>{nav}</nav></div></header>
<main><div class="wrap">{body}</div></main></body></html>"""
pathlib.Path(__file__).with_name("lead-quality.html").write_text(page)
print("ok", len(links), "sections")
