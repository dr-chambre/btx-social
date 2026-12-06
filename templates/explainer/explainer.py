"""BTX 101 explainer carousels. Usage: python3 explainer.py posts.json [key ...]"""
import asyncio, json, sys, pathlib
from playwright.async_api import async_playwright

HERE = pathlib.Path(__file__).parent
FONT = HERE / "node_modules/@fontsource/jetbrains-mono/files"
exec((HERE / "style_block.txt").read_text())  # defines CSS (shared with BTX Weekly)

EXTRA = """
h2 { font-size:82px !important; }
.body { flex:1; display:flex; flex-direction:column; justify-content:center; padding-bottom:30px; }

.series { display:inline-block; border:2px solid #f5a623; color:#f5a623; border-radius:999px; padding:10px 24px; font-family:'JBM'; font-weight:700; font-size:24px; letter-spacing:.12em; }
.q { font-family:'Inter Display','Inter'; font-weight:800; font-size:124px; line-height:1.0; letter-spacing:-.025em; margin-top:40px; }
.lede { font-size:46px; line-height:1.4; color:#b4bfd0; margin-top:36px; }
.p { font-size:46px; line-height:1.4; color:#c9d2df; margin-top:30px; }
.p b { color:#fff; }
.cmp { display:grid; grid-template-columns:1fr 1fr; gap:24px; margin-top:44px; }
.col { border-radius:24px; padding:34px 30px; }
.col.a { background:#1a1208; border:1.5px solid #f5a623; }
.col.b { background:#0b1a1f; border:1.5px solid #2ee6d2; }
.col .k { font-family:'JBM'; font-weight:700; font-size:26px; letter-spacing:.14em; }
.col.a .k { color:#f5a623; } .col.b .k { color:#2ee6d2; }
.col ul { list-style:none; margin-top:18px; }
.col li { font-size:37px; line-height:1.35; padding:12px 0; border-top:1px solid rgba(255,255,255,.08); color:#e7edf5; }
.big { font-family:'Inter Display'; font-weight:800; font-size:170px; line-height:1; color:#2ee6d2; margin-top:46px; }
.note { margin-top:auto; margin-bottom:40px; font-family:'JBM'; font-size:26px; color:#6f7c92; line-height:1.5; }
.steps { margin-top:44px; display:flex; flex-direction:column; gap:20px; }
.st { display:flex; gap:28px; align-items:flex-start; padding:38px 36px; border-radius:22px; background:#0d1626; border:1px solid #1c2a40; }
.st .n { flex:none; width:64px; height:64px; border-radius:50%; background:#2ee6d2; color:#06121a; font-family:'JBM'; font-weight:700; font-size:30px; display:flex; align-items:center; justify-content:center; }
.st .h { font-size:44px; font-weight:700; color:#fff; line-height:1.2; }
.st .d { font-size:33px; color:#97a3b6; margin-top:8px; line-height:1.38; }
.status { margin-top:auto; margin-bottom:40px; padding:30px 34px; border-radius:22px; background:rgba(245,166,35,.10); border:1.5px solid #f5a623; }
.status .k { font-family:'JBM'; font-weight:700; font-size:26px; letter-spacing:.14em; color:#f5a623; }
.status p { font-size:36px; line-height:1.4; margin-top:10px; color:#f3e6d2; }
"""

def page(inner, n, total, series):
    return f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}{EXTRA}</style></head><body>
<div class='grid'></div><div class='glow'></div><div class='wrap'>{inner}
<div class='foot'><span>@btx.community · {series}</span><span>{n}/{total}</span></div></div></body></html>"""

def r_cover(s):
    return f"""<div><span class='series'>{s['tag']}</span></div>
<div class='q'>{s['title']}</div><p class='lede'>{s['lede']}</p>
<div class='mono' style='margin-top:auto;margin-bottom:40px;font-size:28px;color:#2ee6d2;letter-spacing:.1em'>SWIPE →</div>"""

def r_text(s):
    ps = "".join(f"<p class='p'>{p}</p>" for p in s['paras'])
    big = f"<div class='big'>{s['big']}</div>" if s.get('big') else ""
    note = f"<div class='note'>{s['note']}</div>" if s.get('note') else ""
    return f"<div class='kick {s.get('kc','')}'>{s['kick']}</div><h2>{s['h']}</h2><div class='body'>{big}{ps}</div>{note}"

def r_compare(s):
    def col(c, cls):
        li = "".join(f"<li>{x}</li>" for x in c['items'])
        return f"<div class='col {cls}'><div class='k'>{c['k']}</div><ul>{li}</ul></div>"
    note = f"<div class='note'>{s['note']}</div>" if s.get('note') else ""
    return f"<div class='kick'>{s['kick']}</div><h2>{s['h']}</h2><div class='body'><div class='cmp' style='margin-top:0'>{col(s['a'],'a')}{col(s['b'],'b')}</div></div>{note}"

def r_steps(s):
    st = "".join(f"<div class='st'><div class='n'>{i}</div><div><div class='h'>{h}</div><div class='d'>{d}</div></div></div>" for i, (h, d) in enumerate(s['steps'], 1))
    stat = f"<div class='status'><div class='k'>{s['status'][0]}</div><p>{s['status'][1]}</p></div>" if s.get('status') else ""
    note = f"<div class='note'>{s['note']}</div>" if s.get('note') else ""
    return f"<div class='kick'>{s['kick']}</div><h2>{s['h']}</h2><div class='body'><div class='steps' style='margin-top:0'>{st}</div></div>{stat}{note}"

def r_status(s):
    ps = "".join(f"<p class='p'>{p}</p>" for p in s['paras'])
    return f"<div class='kick or'>{s['kick']}</div><h2>{s['h']}</h2><div class='body'>{ps}</div><div class='status'><div class='k'>{s['status'][0]}</div><p>{s['status'][1]}</p></div>"

def r_join(s):
    return f"""<div class='kick'>{s.get('kick','Learn more')}</div><h1 style='font-size:92px'>{s['h']}</h1>
<div class='cta'><div class='btn p'>Ask us on Telegram <span>LINK IN BIO</span></div>
<div class='btn s2'>btx-community.com <span>ALL INFO</span></div></div>
<p class='disc'>Not financial advice. Crypto assets carry high risks.</p>"""

R = {"cover": r_cover, "text": r_text, "compare": r_compare, "steps": r_steps, "status": r_status, "join": r_join}

async def main():
    data = json.loads((HERE / sys.argv[1]).read_text())
    keys = sys.argv[2:] or list(data)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for k in keys:
            post = data[k]; out = HERE / "explainers" / k; out.mkdir(parents=True, exist_ok=True)
            total = len(post['slides'])
            for i, s in enumerate(post['slides'], 1):
                await pg.set_content(page(R[s['type']](s), i, total, post['series']), wait_until="load")
                await pg.evaluate("document.fonts.ready")
                await pg.wait_for_timeout(200)
                await pg.screenshot(path=str(out / f"{k}-{i}.jpg"), type="jpeg", quality=92)
        await b.close()

asyncio.run(main())
