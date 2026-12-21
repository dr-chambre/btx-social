"""Metro (U-Bahn) carousel template for @btx.community, from 21.12.2026.

Style after the btx-community.com draft /new/design01/: dark board, the four route
lines S (white), M (light blue), N (blue), B (pink), Overpass + Overpass Mono.
Each post is a "line", each slide a stop; the route bar at the bottom shows where you are.

Usage: python3 render.py posts.json [post-id ...]
Needs: npm i @fontsource/overpass @fontsource/overpass-mono  (node_modules next to this file)
"""
import asyncio, base64, json, pathlib, sys
from playwright.async_api import async_playwright

HERE = pathlib.Path(__file__).parent
FM = HERE / "node_modules/@fontsource"

def b64(p): return base64.b64encode(p.read_bytes()).decode()
def face(fam, pkg, w):
    return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b64(FM/pkg/'files'/f'{pkg}-latin-{w}-normal.woff2')}) format('woff2');}}"

FONTS = "".join([face("OP", "overpass", w) for w in (400, 600, 700, 800, 900)] +
                [face("OPM", "overpass-mono", w) for w in (400, 600, 700)])

LINES = {"S": ("#EDEDE8", "#0E0E10"), "M": ("#4FB3F6", "#0E0E10"),
         "N": ("#3D63DD", "#FFFFFF"), "B": ("#E4579A", "#0E0E10")}

CSS = FONTS + """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#0E0E10;color:#EDEDE8;font-family:'OP',sans-serif;position:relative;overflow:hidden}
.bgg{position:absolute;inset:0;background:radial-gradient(1200px 700px at 110% -10%,rgba(61,99,221,.22),transparent 60%),radial-gradient(900px 600px at -20% 120%,rgba(228,87,154,.14),transparent 60%)}
.stripes{position:absolute;left:80px;right:80px;top:56px;display:flex;flex-direction:column;gap:5px}
.stripes i{display:block;height:5px;border-radius:3px}
.wrap{position:absolute;left:80px;right:80px;top:100px;bottom:226px;display:flex;flex-direction:column;overflow:hidden}
.wrap.end{bottom:90px}
.bot{position:absolute;left:80px;right:80px;bottom:0;height:226px;display:flex;flex-direction:column;justify-content:flex-end}
.bot.end{height:90px}
.hd{display:flex;align-items:center;gap:20px;margin-top:22px}
.badge{flex:none;width:68px;height:68px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:38px;padding-top:4px}
.hd .l{font-family:'OPM';font-weight:600;font-size:23px;letter-spacing:.14em;color:#B4B4AE;text-transform:uppercase}
.hd .r{margin-left:auto;font-family:'OPM';font-weight:600;font-size:23px;letter-spacing:.12em;color:#8A8A84}
.kick{font-family:'OPM';font-weight:600;font-size:24px;letter-spacing:.16em;text-transform:uppercase;margin-top:52px}
h1{font-weight:900;font-size:104px;line-height:.98;letter-spacing:-.02em;margin-top:22px}
h2{font-weight:900;font-size:70px;line-height:1.02;letter-spacing:-.015em;margin-top:18px}
.lede{font-size:38px;line-height:1.36;color:#B4B4AE;margin-top:34px}
.lede b,.p b,.d b{color:#EDEDE8;font-weight:700}
.meta{display:flex;gap:14px;margin-top:40px;flex-wrap:wrap}
.chip{font-family:'OPM';font-weight:600;font-size:22px;letter-spacing:.1em;text-transform:uppercase;border:2px solid #34343a;border-radius:999px;padding:10px 22px 8px;color:#B4B4AE}
.paras{margin-top:44px;display:flex;flex-direction:column;gap:30px}
.p{display:flex;gap:26px;font-size:36px;line-height:1.38;color:#B4B4AE}
.p .dot{flex:none;width:26px;height:26px;border-radius:50%;border:6px solid;margin-top:9px;background:#0E0E10}
.route{position:relative;margin-top:44px;display:flex;flex-direction:column;gap:34px}
.route:before{content:'';position:absolute;left:23px;top:30px;bottom:30px;width:10px;border-radius:5px;background:var(--lc)}
.st{position:relative;display:flex;gap:34px;align-items:flex-start}
.st .c{flex:none;width:56px;height:56px;border-radius:50%;background:#0E0E10;border:8px solid #EDEDE8;display:flex;align-items:center;justify-content:center;font-family:'OPM';font-weight:700;font-size:22px;z-index:1}
.st .t{font-weight:800;font-size:40px;line-height:1.15;padding-top:4px}
.st .d{font-size:30px;line-height:1.38;color:#B4B4AE;margin-top:8px}
.cards{margin-top:44px;display:flex;flex-direction:column;gap:22px}
.card{background:#17171A;border-radius:22px;padding:30px 34px;border-left:12px solid var(--cc);display:flex;gap:28px;align-items:flex-start}
.card .cb{flex:none;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:32px;padding-top:4px}
.card .t{font-weight:800;font-size:42px;line-height:1.12}
.card .t small{font-family:'OPM';font-weight:600;font-size:21px;letter-spacing:.1em;color:#8A8A84;margin-left:14px;text-transform:uppercase}
.card .d{font-size:29px;line-height:1.38;color:#B4B4AE;margin-top:8px}
.code{margin-top:36px;background:#09090A;border:2px solid #26262b;border-radius:20px;padding:30px 34px;font-family:'OPM';font-size:27px;line-height:1.55;color:#EDEDE8;white-space:pre-wrap;word-break:break-all}
.code .cm{color:#8A8A84}
.note{margin-top:34px;border-left:8px solid var(--nc,#E4579A);padding:6px 0 6px 28px;font-size:30px;line-height:1.4;color:#B4B4AE}
.note b{color:#EDEDE8}
.note .k{font-family:'OPM';font-weight:700;font-size:21px;letter-spacing:.14em;color:var(--nc,#E4579A);display:block;margin-bottom:8px}
.cta{margin-top:auto;display:flex;flex-direction:column;gap:20px;margin-bottom:30px}
.btn{display:flex;justify-content:space-between;align-items:center;padding:40px 40px 36px;border-radius:24px;font-size:46px;font-weight:800}
.btn span{font-family:'OPM';font-size:22px;font-weight:700;letter-spacing:.1em}
.disc{font-size:24px;color:#8A8A84;margin-bottom:10px}
.bar{position:relative;height:150px}
.bar .ln{position:absolute;left:28px;right:28px;top:30px;height:12px;border-radius:6px}
.bar .stop{position:absolute;top:14px;width:44px;height:44px;margin-left:-22px;border-radius:50%;background:#0E0E10;border:8px solid #EDEDE8}
.bar .stop.on{width:60px;height:60px;top:6px;margin-left:-30px;border-width:10px}
.bar .lab{position:absolute;top:82px;width:200px;margin-left:-100px;text-align:center;font-family:'OPM';font-weight:600;font-size:18px;letter-spacing:.06em;color:#8A8A84;text-transform:uppercase;line-height:1.25}
.bar .lab.on{color:#EDEDE8}
.ft{display:flex;justify-content:space-between;font-family:'OPM';font-size:22px;color:#8A8A84;margin-bottom:46px;letter-spacing:.04em}
"""

def tc(P):
    """Text colour of the line (blue N is lightened for small text on the dark board)."""
    return "#8DA6FF" if P["line"] == "N" else LINES[P["line"]][0]

def badge(line, size_cls="badge"):
    bg, fg = LINES[line]
    return f"<div class='{size_cls}' style='background:{bg};color:{fg}'>{line}</div>"

def route_bar(P, i):
    line = P["line"]; col = LINES[line][0]
    labels = P["stops"]; n = len(labels)
    xs = [28 + k * (920 - 56) / (n - 1) for k in range(n)]
    lc = "linear-gradient(90deg,#EDEDE8,#4FB3F6,#3D63DD,#E4579A)" if P.get("all_lines") else col
    out = f"<div class='bar'><div class='ln' style='background:{lc}'></div>"
    for k, (x, lab) in enumerate(zip(xs, labels)):
        on = " on" if k == i else ""
        sc = col if not P.get("all_lines") else ["#EDEDE8", "#4FB3F6", "#3D63DD", "#E4579A", "#EDEDE8", "#EDEDE8"][k % 6]
        fill = f"background:{sc};" if k == i else ""
        out += f"<div class='stop{on}' style='left:{x}px;border-color:{sc};{fill}'></div><div class='lab{on}' style='left:{x}px'>{lab}</div>"
    return out + "</div>"

def head(P, i):
    return (f"<div class='hd'>{badge(P['line'])}<div class='l'>{P['series']}</div>"
            f"<div class='r'>STOP {i+1}/{len(P['slides'])}</div></div>")

def metro_map(P):
    """Decorative line segment with 45-degree bends, like a transit map."""
    W, H = 920, 340
    pts = [(30, 290), (300, 290), (430, 165), (650, 165), (780, 50), (890, 50)]
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    if P.get("all_lines"):
        paths = "".join(f"<path d='{d}' transform='translate(0,{o})' stroke='{LINES[k][0]}' stroke-width='14' fill='none' stroke-linejoin='round' stroke-linecap='round'/>" for k, o in zip("SMNB", (-36, -12, 12, 36)))
    else:
        paths = f"<path d='{d}' stroke='{LINES[P['line']][0]}' stroke-width='22' fill='none' stroke-linejoin='round' stroke-linecap='round'/>"
    stations = [(30, 290), (300, 290), (540, 165), (780, 50), (890, 50)]
    lab = P["stops"]
    st = ""
    for k, (x, y) in enumerate(stations):
        r = 26 if k == 0 else 18
        st += f"<circle cx='{x}' cy='{y}' r='{r}' fill='#0E0E10' stroke='#EDEDE8' stroke-width='9'/>"
    return f"<svg viewBox='0 0 {W} {H}' width='{W}' height='{H}' style='margin-top:auto;margin-bottom:40px;overflow:visible'>{paths}{st}</svg>"

def s_cover(P, S, col):
    chips = "".join(f"<span class='chip'>{c}</span>" for c in S.get("chips", []))
    return f"<div class='kick' style='color:{tc(P)}'>{S['kick']}</div><h1>{S['title']}</h1><p class='lede'>{S['lede']}</p><div class='meta'>{chips}</div>{metro_map(P)}"

def s_text(P, S, col):
    ps = "".join(f"<div class='p'><span class='dot' style='border-color:{col}'></span><div>{p}</div></div>" for p in S["paras"])
    note = s_note(S)
    return f"<div class='kick' style='color:{tc(P)}'>{S['kick']}</div><h2>{S['h']}</h2><div class='paras'>{ps}</div>{note}"

def s_stops(P, S, col):
    st = "".join(f"<div class='st'><div class='c' style='border-color:{col}'>{k}</div><div><div class='t'>{t}</div><div class='d'>{d}</div></div></div>" for k, (t, d) in enumerate(S["stops"], 1))
    return f"<div class='kick' style='color:{tc(P)}'>{S['kick']}</div><h2>{S['h']}</h2><div class='route' style='--lc:{col}'>{st}</div>{s_note(S)}"

def s_cards(P, S, col):
    out = ""
    for c in S["cards"]:
        cl = c.get("line"); cc = LINES[cl][0] if cl else col
        b = badge(cl, "cb") if cl else ""
        sm = f"<small>{c['small']}</small>" if c.get("small") else ""
        out += f"<div class='card' style='--cc:{cc}'>{b}<div><div class='t'>{c['t']}{sm}</div><div class='d'>{c['d']}</div></div></div>"
    return f"<div class='kick' style='color:{tc(P)}'>{S['kick']}</div><h2>{S['h']}</h2><div class='cards'>{out}</div>{s_note(S)}"

def s_code(P, S, col):
    ps = "".join(f"<div class='p'><span class='dot' style='border-color:{col}'></span><div>{p}</div></div>" for p in S.get("paras", []))
    pre = f"<div class='paras' style='margin-top:34px;gap:22px'>{ps}</div>" if ps else ""
    return f"<div class='kick' style='color:{tc(P)}'>{S['kick']}</div><h2>{S['h']}</h2>{pre}<div class='code'>{S['code']}</div>{s_note(S)}"

def s_note(S):
    if not S.get("note"): return ""
    k, t = S["note"]; nc = S.get("note_color", "#E4579A")
    return f"<div class='note' style='--nc:{nc}'><span class='k'>{k}</span>{t}</div>"

def s_end(P, S, col):
    fg = LINES[P["line"]][1]
    return (f"<div class='kick' style='color:{tc(P)}'>{S.get('kick','End of the line')}</div><h1 style='font-size:96px'>{S['title']}</h1>"
            f"<p class='lede'>{S['lede']}</p>"
            f"<div class='cta'><div class='btn' style='background:{col};color:{fg}'>Join us on Telegram <span>LINK IN BIO</span></div>"
            f"<div class='btn' style='border:3px solid {col};color:#EDEDE8'>btx-community.com <span style='color:{col}'>ALL INFO</span></div></div>"
            f"<p class='disc'>Not financial advice. Crypto assets carry high risks.</p>")

TYPES = {"cover": s_cover, "text": s_text, "stops": s_stops, "cards": s_cards, "code": s_code, "end": s_end}

def page(P, i):
    S = P["slides"][i]; col = LINES[P["line"]][0]
    stripes = "".join(f"<i style='background:{LINES[k][0]}'></i>" for k in "SMNB")
    body = TYPES[S["type"]](P, S, col)
    bar = "" if S["type"] == "end" else route_bar(P, i)
    e = " end" if S["type"] == "end" else ""
    return (f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='bgg'></div>"
            f"<div class='stripes'>{stripes}</div><div class='wrap{e}'>{head(P, i)}{body}</div>"
            f"<div class='bot{e}'>{bar}<div class='ft'><span>@btx.community</span><span>{P['date']}</span></div></div></body></html>")

async def main():
    data = json.loads((HERE / sys.argv[1]).read_text())
    want = sys.argv[2:] or list(data)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for pid in want:
            P = data[pid]; out = HERE / "out" / pid; out.mkdir(parents=True, exist_ok=True)
            for i in range(len(P["slides"])):
                await pg.set_content(page(P, i), wait_until="load")
                await pg.evaluate("document.fonts.ready")
                await pg.wait_for_timeout(150)
                over = await pg.evaluate("(() => { const w=document.querySelector('.wrap'); return w.scrollHeight - w.clientHeight; })()")
                if over > 2: print(f"WARN {pid} slide {i+1}: overflow {over}px")
                await pg.screenshot(path=str(out / f"{pid}-{i+1}.jpg"), type="jpeg", quality=92)
        await b.close()

asyncio.run(main())
