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

def page(inner, n):
    return f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
<div class='grid'></div><div class='glow'></div><div class='wrap'>{inner}
<div class='foot'><span>@btx.community · {D['range']}</span><span>{n}/{N}</span></div></div></body></html>"""

def cover():
    t = "".join(f"<div class='t'><div class='v {c}'>{v}</div><div class='l'>{l}</div></div>" for v, l, c in D["teaser"])
    return f"""<div><span class='issue'>BTX WEEKLY #{D['issue']}</span></div>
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
    return f"""<div class='kick or'>Crypto &amp; quantum watch</div><h2>Meanwhile, elsewhere.</h2><div class='items'>{it}</div>
<div class='why'><div class='kick'>Why it matters for BTX</div><p>{D['why']}</p></div>"""

def join():
    return f"""<div class='kick'>Get involved</div><h1 style='font-size:96px'>Run a node.<br>Mine. Test.<br><span class='teal'>Ask anything.</span></h1>
<div class='cta'><div class='btn p'>Join us on Telegram <span>LINK IN BIO</span></div>
<div class='btn s2'>btx-community.com <span>ALL INFO</span></div></div>
<p class='disc'>Not financial advice. Crypto assets carry high risks.</p>"""

SL = {"cover": cover, "network": network, "built": built, "watch": watch, "join": join}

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
