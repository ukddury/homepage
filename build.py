#!/usr/bin/env python3
"""content.json -> index.html 생성. 사용법: python3 build.py"""
import json, html, pathlib

root = pathlib.Path(__file__).parent
c = json.loads((root / "content.json").read_text(encoding="utf-8"))
e = lambda s: html.escape(str(s or ""))

def worship():
    return "".join(
        f'<div class="card"><h3>{e(w["name"])}</h3><p class="big">{e(w["time"])}</p>{('<p>'+e(w["place"])+'</p>') if w["place"] else ''}</div>'
        for w in c["worship"])

def features():
    return "".join(f'<div class="card"><h3>{e(f["title"])}</h3><p>{e(f["text"])}</p></div>' for f in c["features"])

def photos():
    if not c["photos"]:
        return '<p class="muted">활동 사진을 준비 중입니다.</p>'
    return '<div class="gallery">' + "".join(
        f'<figure><img src="images/{e(p["file"])}" alt="{e(p.get("caption",""))}" loading="lazy">'
        f'<figcaption>{e(p.get("caption",""))}</figcaption></figure>' for p in c["photos"]) + "</div>"

def sermons():
    if not c["sermons"]:
        return '<p class="muted">설교 영상을 준비 중입니다.</p>'
    rows = "".join(
        f'<li><span class="date">{e(s["date"])}</span><a href="{e(s["url"])}" target="_blank" rel="noopener">{e(s["title"])}</a>'
        f'<span class="muted"> {e(s.get("scripture",""))}</span></li>' for s in c["sermons"])
    return f"<ul class='list'>{rows}</ul>"

def news():
    if not c["news"]:
        return '<p class="muted">등록된 소식이 없습니다.</p>'
    return "<ul class='list'>" + "".join(
        f'<li><span class="date">{e(n["date"])}</span><strong>{e(n["title"])}</strong><p>{e(n.get("text",""))}</p></li>'
        for n in c["news"]) + "</ul>"

ct = c["contact"]
map_link = f'<a class="btn" href="{e(ct["map_url"])}" target="_blank" rel="noopener">지도 보기</a>' if ct.get("map_url") else ""
yt = f'<a class="btn" href="{e(ct["youtube_channel"])}" target="_blank" rel="noopener">유튜브 채널</a>' if ct.get("youtube_channel") else ""
pastor = f'<p>담임목사 전화: <a href="tel:{e(ct["pastor_phone"])}">{e(ct["pastor_phone"])}</a></p>' if ct.get("pastor_phone") else ""
mail = f'<p>이메일: {e(ct["email"])}</p>' if ct.get("email") else ""

page = f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(c["name"])}</title>
<meta name="description" content="{e(c["name"])} - {e(c["tagline"])}">
<style>
:root{{--bg:#fbfaf7;--fg:#2b2b2b;--accent:#3d5a80;--card:#fff;--line:#e6e2d9;--muted:#777}}
@media (prefers-color-scheme:dark){{:root{{--bg:#1c1d20;--fg:#ececec;--accent:#8fb0d9;--card:#26282c;--line:#3a3d42;--muted:#a0a0a0}}}}
*{{box-sizing:border-box}}body{{margin:0;font-family:-apple-system,"Noto Sans KR","Malgun Gothic",sans-serif;background:var(--bg);color:var(--fg);line-height:1.7}}
header.hero{{padding:72px 16px;text-align:center;background:var(--accent);color:#fff}}
header.hero h1{{margin:0;font-size:2.4rem}}header.hero p{{margin:8px 0 0;opacity:.9}}
nav{{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);text-align:center;padding:10px 8px;z-index:5}}
nav a{{margin:0 10px;color:var(--fg);text-decoration:none;font-weight:600;white-space:nowrap}}
main{{max-width:960px;margin:0 auto;padding:0 16px}}section{{padding:40px 0;border-bottom:1px solid var(--line)}}
h2{{color:var(--accent);margin:0 0 16px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px}}.card h3{{margin:0 0 6px}}.card p{{margin:4px 0}}
.big{{font-size:1.2rem;font-weight:700;color:var(--accent)}}.muted{{color:var(--muted)}}
.gallery{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}}
.gallery img{{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px}}.gallery figure{{margin:0}}figcaption{{font-size:.9rem;color:var(--muted)}}
.list{{list-style:none;padding:0;margin:0}}.list li{{padding:10px 0;border-bottom:1px solid var(--line)}}.date{{display:inline-block;min-width:92px;color:var(--muted)}}
a{{color:var(--accent)}}.btn{{display:inline-block;margin:8px 8px 0 0;padding:8px 16px;border-radius:8px;background:var(--accent);color:#fff;text-decoration:none}}
footer{{text-align:center;padding:28px 16px;color:var(--muted);font-size:.9rem}}
</style></head><body>
<header class="hero"><h1>{e(c["name"])}</h1><p>{e(c["denomination"])}</p><p>{e(c["tagline"])}</p></header>
<nav><a href="#worship">예배 안내</a><a href="#about">교회 소개</a><a href="#photos">활동 사진</a><a href="#sermons">설교</a><a href="#news">소식</a><a href="#visit">오시는 길</a></nav>
<main>
<section><p>{e(c["intro"])}</p></section>
<section id="worship"><h2>예배 안내</h2><div class="grid">{worship()}</div></section>
<section id="about"><h2>교회 소개</h2><div class="grid">{features()}</div></section>
<section id="photos"><h2>활동 사진</h2>{photos()}</section>
<section id="sermons"><h2>설교</h2>{sermons()}</section>
<section id="news"><h2>교회 소식</h2>{news()}</section>
<section id="visit"><h2>오시는 길</h2><p>주소: {e(ct["address"])}</p><p>교회 전화: <a href="tel:{e(ct["phone"])}">{e(ct["phone"])}</a></p>{pastor}{mail}{map_link}{yt}</section>
</main>
<footer>© {e(c["name"])} · {e(c["denomination"])}</footer>
</body></html>"""
(root / "index.html").write_text(page, encoding="utf-8")
print("index.html 생성 완료")
