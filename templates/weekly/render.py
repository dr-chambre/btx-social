import asyncio, json, sys, pathlib
from playwright.async_api import async_playwright

HERE = pathlib.Path(__file__).parent
FONT = HERE / "node_modules/@fontsource/jetbrains-mono/files"
D = json.loads((HERE / sys.argv[1]).read_text())
N = len(D["slides_order"])

import base64
def b64(f): return base64.b64encode((FONT/f).read_bytes()).decode()
F500=b64("jetbrains-mono-latin-500-normal.woff2"); F700=b64("jetbrains-mono-latin-700-normal.woff2")
CSS = f"""
@font-face {{ font-family:'JBM'; src:url(data:font/woff2;base64,{F500}) format('woff2'); font-weight:500; }}
@font-face {{ font-family:'JBM'; src:url(data:font/woff2;base64,{F700}) format('woff2'); font-weight:700; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1350px; background:#070b14; color:#e7edf5; font-family:'Inter',sans-serif; position:relative; overflow:hidden; }}
.grid {{ position:absolute; inset:0; opacity:.06; background-image:linear-gradient(#5ff 1px,transparent 1px),linear-gradient(90deg,#5ff 1px,transparent 1px); background-size:54px 54px; }}
.glow {{ position:absolute; width:900px; height:900px; border-radius:50%; background:radial-gradient(circle,rgba(46,230,210,.16),transparent 65%); right:-330px; top:-330px; }}
.wrap {{ position:absolute; inset:84px 80px 76px; display:flex; flex-direction:column; }}
.mono {{ font-family:'JBM',monospace; }}
.kick {{ font-family:'JBM'; font-weight:700; font-size:26px; letter-spacing:.22em; color:#2ee6d2; text-transform:uppercase; }}
.kick.or {{ color:#f5a623; }}
h1 {{ font-family:'Inter Display','Inter'; font-weight:800; font-size:112px; line-height:.98; letter-spacing:-.025em; margin-top:26px; }}
h2 {{ font-family:'Inter Display','Inter'; font-weight:800; font-size:68px; line-height:1.04; letter-spacing:-.015em; margin-top:22px; }}
.teal {{ color:#2ee6d2; }} .or {{ color:#f5a623; }}
.sub {{ font-size:34px; line-height:1.4; color:#a9b4c6; margin-top:28px; }}
.foot {{ margin-top:auto; display:flex; justify-content:space-between; align-items:center; font-family:'JBM'; font-size:24px; color:#6f7c92; }}
.issue {{ display:inline-block; border:2px solid #2ee6d2; color:#2ee6d2; border-radius:999px; padding:10px 24px; font-family:'JBM'; font-weight:700; font-size:24px; letter-spacing:.12em; }}
.teaser {{ display:grid; grid-template-columns:1fr; gap:20px; margin-top:auto; margin-bottom:40px; }}
.t {{ border:1px solid rgba(46,230,210,.35); border-radius:24px; padding:26px 34px; background:rgba(14,24,38,.75); display:flex; align-items:baseline; gap:30px; }}
.t .v {{ font-family:'Inter Display'; font-weight:800; font-size:96px; line-height:1; min-width:250px; }}
.t .l {{ font-family:'JBM'; font-size:28px; color:#a9b4c6; letter-spacing:.06em; text-transform:uppercase; }}
.stats {{ display:grid; grid-template-columns:1fr 1fr; gap:24px; margin-top:48px; }}
.s {{ border-radius:24px; padding:44px 34px; background:#0d1626; border:1px solid #1c2a40; }}
.s .v {{ font-family:'Inter Display'; font-weight:800; font-size:84px; line-height:1; color:#fff; }}
.s .v small {{ font-size:36px; color:#8b97ab; font-weight:700; }}
.s .l {{ font-family:'JBM'; font-size:21px; color:#2ee6d2; margin-top:14px; letter-spacing:.08em; text-transform:uppercase; }}
.s .n {{ font-size:24px; color:#8b97ab; margin-top:8px; line-height:1.3; }}
.bar {{ margin-top:auto; margin-bottom:40px; }} .bar .big {{ font-family:'Inter Display'; font-weight:800; font-size:44px; margin-bottom:18px; }}
.bar .track {{ height:34px; border-radius:17px; background:#16233a; overflow:hidden; }}
.bar .fill {{ height:100%; background:linear-gradient(90deg,#2ee6d2,#7cf5e8); }}
.bar .cap {{ display:flex; justify-content:space-between; font-family:'JBM'; font-size:21px; color:#8b97ab; margin-top:12px; }}
.items {{ margin-top:48px; display:flex; flex-direction:column; gap:22px; }}
.it {{ display:flex; gap:26px; align-items:flex-start; padding:36px 34px; border-radius:22px; background:#0d1626; border:1px solid #1c2a40; }}
.it .tag {{ flex:none; font-family:'JBM'; font-weight:700; font-size:20px; letter-spacing:.1em; padding:8px 14px; border-radius:10px; background:rgba(46,230,210,.12); color:#2ee6d2; margin-top:4px; }}
.it .tag.or {{ background:rgba(245,166,35,.12); color:#f5a623; }}
.it .h {{ font-size:40px; font-weight:700; line-height:1.22; color:#fff; }}
.it .d {{ font-size:28px; color:#97a3b6; margin-top:10px; line-height:1.38; }}
.it .src {{ font-family:'JBM'; font-size:24px; color:#f5a623; margin-top:12px; }}
.cta {{ margin-top:auto; display:flex; flex-direction:column; gap:22px; }}
.btn {{ display:flex; justify-content:space-between; align-items:center; padding:48px 44px; border-radius:28px; font-size:50px; font-weight:800; }}
.btn.p {{ background:#2ee6d2; color:#06121a; }}
.btn.s2 {{ border:2px solid #2ee6d2; color:#2ee6d2; }}
.btn span {{ font-family:'JBM'; font-size:24px; font-weight:700; opacity:.8; }}
.why {{ margin-top:auto; margin-bottom:40px; border-left:6px solid #2ee6d2; padding:8px 0 8px 30px; }} .why p {{ font-size:38px; font-weight:700; line-height:1.3; margin-top:14px; }}
.disc {{ font-size:24px; color:#6f7c92; margin-top:34px; margin-bottom:40px; }}
"""

SNOWCSS = """
.snow { position:absolute; inset:0; pointer-events:none; }
.snow svg { position:absolute; }
.lights { position:absolute; left:0; right:0; top:0; height:70px; }
.res { margin-top:44px; display:flex; flex-direction:column; gap:22px; }
.r { padding:30px 34px; border-radius:22px; background:#0d1626; border:1px solid #1c2a40; }
.r .top { display:flex; justify-content:space-between; align-items:baseline; }
.r .name { font-family:'JBM'; font-weight:700; font-size:26px; letter-spacing:.06em; color:#2ee6d2; }
.r .name.dim { color:#8b97ab; }
.r .note { font-family:'JBM'; font-size:20px; color:#8b97ab; letter-spacing:.04em; }
.r .row { display:flex; align-items:center; gap:22px; margin-top:18px; }
.r .lab { font-size:26px; color:#97a3b6; width:170px; flex:none; }
.r .trk { flex:1; height:22px; border-radius:11px; background:#16233a; overflow:hidden; }
.r .fl { height:100%; background:linear-gradient(90deg,#2ee6d2,#7cf5e8); }
.r .num { font-family:'Inter Display'; font-weight:800; font-size:36px; width:250px; text-align:right; flex:none; }
.r .num small { font-size:24px; color:#8b97ab; font-weight:700; }
.r .d { font-size:25px; color:#97a3b6; margin-top:16px; line-height:1.38; }
.xm h1 { font-size:104px; }
.xm .msg { font-size:40px; line-height:1.42; color:#dfe7f1; margin-top:40px; }
.xm .msg b { color:#fff; }
.xm .sig { font-family:'JBM'; font-size:28px; color:#2ee6d2; margin-top:44px; letter-spacing:.06em; }
.candles { display:flex; gap:26px; align-items:flex-end; margin-top:auto; margin-bottom:36px; }
.cd { position:relative; width:46px; border-radius:8px 8px 4px 4px; background:linear-gradient(180deg,#e9eef5,#b9c4d3); }
.cd:before { content:''; position:absolute; left:50%; top:-40px; width:22px; height:34px; margin-left:-11px; border-radius:50% 50% 50% 50% / 60% 60% 40% 40%; background:radial-gradient(circle at 50% 70%,#fff6c8,#ffc94a 45%,#f5a623 70%,transparent 72%); filter:drop-shadow(0 0 14px rgba(255,190,80,.9)); }
.cd:after { content:''; position:absolute; left:50%; top:-8px; width:3px; height:10px; margin-left:-1.5px; background:#333; }
.adv { font-family:'JBM'; font-weight:700; font-size:24px; letter-spacing:.14em; color:#f5c66a; margin-left:18px; padding-bottom:6px; }
"""

def flake(x, y, size, op, col="#cfefff"):
    arms = "".join(f"<g transform='rotate({a} 50 50)'><line x1='50' y1='50' x2='50' y2='8'/><line x1='50' y1='22' x2='40' y2='13'/><line x1='50' y1='22' x2='60' y2='13'/><line x1='50' y1='34' x2='42' y2='27'/><line x1='50' y1='34' x2='58' y2='27'/></g>" for a in range(0, 360, 60))
    return f"<svg viewBox='0 0 100 100' width='{size}' height='{size}' style='left:{x}px;top:{y}px;opacity:{op}'><g stroke='{col}' stroke-width='4' stroke-linecap='round' fill='none'>{arms}</g></svg>"

def snow():
    if not D.get("festive"): return ""
    pts = [(905,70,120,.22),(820,215,46,.18),(990,300,60,.14),(700,40,34,.16),(1000,770,40,.10),(60,1180,54,.08),(1000,980,70,.08),(770,120,26,.2)]
    bulbs = "".join(f"<circle cx='{40+i*80}' cy='{26+ (10 if i%2 else 0)}' r='7' fill='{c}' style='filter:drop-shadow(0 0 8px {c})'/>" for i, c in enumerate(["#2ee6d2","#f5a623","#ff5d6c","#2ee6d2","#f5c66a","#ff5d6c","#2ee6d2","#f5a623","#ff5d6c","#2ee6d2","#f5c66a","#ff5d6c","#2ee6d2","#f5a623"]))
    wire = "<path d='M0 20 Q40 40 80 26 T160 26 T240 26 T320 26 T400 26 T480 26 T560 26 T640 26 T720 26 T800 26 T880 26 T960 26 T1040 26 T1120 26' stroke='#2a3a52' stroke-width='2' fill='none'/>"
    return "<div class='snow'>" + "".join(flake(*p) for p in pts) + f"<svg class='lights' viewBox='0 0 1080 70' width='1080' height='70' style='left:0;top:0'>{wire}{bulbs}</svg></div>"

def page(inner, n):
    return f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}{SNOWCSS}</style></head><body>
<div class='grid'></div><div class='glow'></div>{snow()}<div class='wrap'>{inner}
<div class='foot'><span>@btx.community · {D['range']}</span><span>{n}/{N}</span></div></div></body></html>"""

def cover():
    t = "".join(f"<div class='t'><div class='v {c}'>{v}</div><div class='l'>{l}</div></div>" for v, l, c in D["teaser"])
    badge = f"<span class='issue' style='border-color:#f5c66a;color:#f5c66a;margin-left:14px'>{D['badge']}</span>" if D.get("badge") else ""
    return f"""<div><span class='issue'>BTX WEEKLY #{D['issue']}</span>{badge}</div>
<h1>{D['headline']}</h1><p class='sub'>{D['subline']}</p>
<div class='teaser'>{t}</div><div class='mono' style='font-size:28px;color:#2ee6d2;margin-bottom:34px;letter-spacing:.1em'>SWIPE →</div>"""

def network():
    s = "".join(f"<div class='s'><div class='v'>{v}</div><div class='l'>{l}</div><div class='n'>{n}</div></div>" for v, l, n in D["stats"])
    p = D["supply_pct"]
    return f"""<div class='kick'>Network · this week</div><h2>The chain in numbers.</h2>
<div class='stats'>{s}</div>
<div class='bar'><div class='big'>{p}% <span style='color:#8b97ab;font-size:30px;font-weight:600'>of all BTX that will ever exist are mined</span></div><div class='track'><div class='fill' style='width:{p}%'></div></div>
<div class='cap'><span>{p}% of 21M issued</span><span>next halving · block 525,000</span></div></div>"""

def built():
    it = "".join(f"<div class='it'><div class='tag'>{t}</div><div><div class='h'>{h}</div><div class='d'>{d}</div></div></div>" for t, h, d in D["built"])
    return f"""<div class='kick'>Built this week</div><h2>{D['built_title']}</h2><div class='items'>{it}</div>"""

def watch():
    it = "".join(f"<div class='it'><div class='tag or'>{t}</div><div><div class='h'>{h}</div><div class='src'>Source: {s}</div></div></div>" for t, h, s in D["watch"])
    tight = "<style>.items{margin-top:36px;gap:18px}.it{padding:28px 34px}.why{margin-bottom:28px}</style>" if D.get("festive") else ""
    return f"""{tight}<div class='kick or'>Crypto &amp; quantum watch</div><h2>Meanwhile, elsewhere.</h2><div class='items'>{it}</div>
<div class='why'><div class='kick'>Why it matters for BTX</div><p>{D['why']}</p></div>"""

def join():
    return f"""<div class='kick'>Get involved</div><h1 style='font-size:96px'>Run a node.<br>Mine. Test.<br><span class='teal'>Ask anything.</span></h1>
<div class='cta'><div class='btn p'>Join us on Telegram <span>LINK IN BIO</span></div>
<div class='btn s2'>btx-community.com <span>ALL INFO</span></div></div>
<p class='disc'>Not financial advice. Crypto assets carry high risks.</p>"""

def tests():
    rows = ""
    for r in D["tests"]:
        bars = ""
        for lab, ok, tot, extra in r["rows"]:
            bars += f"<div class='row'><div class='lab'>{lab}</div><div class='trk'><div class='fl' style='width:{100*ok/tot:.2f}%'></div></div><div class='num'>{ok:,}<small> / {tot:,}</small></div></div>"
        d = f"<div class='d'>{r['d']}</div>" if r.get("d") else ""
        rows += f"<div class='r'><div class='top'><span class='name {r.get('cls','')}'>{r['name']}</span><span class='note'>{r['note']}</span></div>{bars}{d}</div>"
    return f"""<div class='kick'>Quality check</div><h2>{D['tests_title']}</h2><div class='res'>{rows}</div>
<p class='disc' style='margin-top:30px;margin-bottom:30px;font-size:23px;line-height:1.4'>{D['tests_foot']}</p>"""

def xmas():
    c = "".join(f"<div class='cd' style='height:{h}px'></div>" for h in (120, 150, 135, 165))
    return f"""<div class='xm'><div class='kick' style='color:#f5c66a'>{D['xmas_kick']}</div><h1>{D['xmas_title']}</h1>
<p class='msg'>{D['xmas_msg']}</p><p class='sig'>{D['xmas_sig']}</p></div>
<div class='candles'>{c}<span class='adv'>4TH ADVENT</span></div>"""

SL = {"tests": tests, "xmas": xmas, "cover": cover, "network": network, "built": built, "watch": watch, "join": join}

async def main():
    out = HERE / D["out"]; out.mkdir(exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for i, k in enumerate(D["slides_order"], 1):
            await pg.set_content(page(SL[k](), i), wait_until="load")
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(250)
            await pg.screenshot(path=str(out / f"btx-weekly-{D['issue']}-{i}.jpg"), type="jpeg", quality=92)
        await b.close()

asyncio.run(main())
