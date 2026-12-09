"""Instagram carousel 'Is the dev team cooking?' on the BTX 101 explainer template."""
import asyncio, json, pathlib, sys
sys.argv = [sys.argv[0], "x"]
T = pathlib.Path("/home/claude/btx-social/templates/explainer")
src = (T / "explainer.py").read_text().split("async def main")[0]
src = src.replace('HERE = pathlib.Path(__file__).parent', f'HERE = pathlib.Path("{T}")')
exec(src)
H2 = pathlib.Path(__file__).parent
EXTRA2 = """
.stats { margin-top:44px; }
.s .v.teal { color:#2ee6d2; }
.chart { margin-top:30px; display:flex; align-items:flex-end; gap:12px; height:560px; padding-bottom:4px; border-bottom:2px solid #2a3a55; }
.col2 { flex:1; display:flex; flex-direction:column; justify-content:flex-end; align-items:center; height:100%; }
.col2 .num { font-family:'JBM'; font-weight:700; font-size:22px; color:#e7edf5; margin-bottom:8px; }
.col2 .stack { width:100%; display:flex; flex-direction:column; justify-content:flex-end; border-radius:6px 6px 0 0; overflow:hidden; }
.col2 .rv { background:rgba(46,230,210,.30); } .col2 .ld { background:#2ee6d2; }
.days { display:flex; gap:12px; margin-top:10px; }
.days span { flex:1; text-align:center; font-family:'JBM'; font-size:18px; color:#6f7c92; }
.leg { display:flex; gap:30px; margin-top:24px; font-family:'JBM'; font-size:22px; color:#a9b4c6; }
.leg i { display:inline-block; width:22px; height:22px; border-radius:4px; margin-right:10px; vertical-align:-3px; }
.br { margin-top:22px; padding:28px 30px; border-radius:22px; background:#0d1626; border:1px solid #1c2a40; }
.br .top { display:flex; justify-content:space-between; align-items:baseline; }
.br .n { font-size:38px; font-weight:700; color:#fff; } .br .t { font-family:'JBM'; font-size:21px; color:#8b97ab; letter-spacing:.06em; }
.br .m { height:20px; border-radius:10px; background:#3a1f12; overflow:hidden; margin-top:16px; display:flex; }
.br .m i { background:#2ee6d2; height:100%; }
.br .r { font-size:27px; color:#97a3b6; margin-top:12px; } .br .r b { color:#fff; }
"""
def r_stats(s):
    cards = "".join(f"<div class='s'><div class='v {c.get('cls','')}'>{c['v']}</div><div class='l'>{c['l']}</div><div class='n'>{c['n']}</div></div>" for c in s['cards'])
    return f"<div class='kick'>{s['kick']}</div><h2>{s['h']}</h2><div class='stats'>{cards}</div><div class='note'>{s['note']}</div>"
def r_chart(s):
    mx = max(s['total'])
    cols = "".join(f"<div class='col2'><div class='num'>{t}</div><div class='stack' style='height:{t/mx*92:.1f}%'><div class='rv' style='flex:{t-l}'></div><div class='ld' style='flex:{l}'></div></div></div>" for t, l in zip(s['total'], s['landed']))
    days = "".join(f"<span>{d}</span>" for d in s['days'])
    return (f"<div class='kick'>{s['kick']}</div><h2>{s['h']}</h2><div class='chart'>{cols}</div><div class='days'>{days}</div>"
            f"<div class='leg'><span><i style='background:#2ee6d2'></i>in the release branch</span><span><i style='background:rgba(46,230,210,.30)'></i>still in review</span></div>"
            f"<div class='note'>{s['note']}</div>")
def r_tests(s):
    rows = "".join(f"<div class='br'><div class='top'><span class='n'>{b['n']}</span><span class='t'>{b['t']}</span></div><div class='m'><i style='width:{b['p']}%'></i></div><div class='r'>{b['r']}</div></div>" for b in s['branches'])
    ps = "".join(f"<p class='p' style='font-size:38px;margin-top:22px'>{p}</p>" for p in s['paras'])
    return f"<div class='kick'>{s['kick']}</div><h2>{s['h']}</h2>{ps}{rows}<div class='note'>{s['note']}</div>"
R.update(stats=r_stats, chart=r_chart, tests=r_tests)
async def run():
    data = json.loads((H2 / "post.json").read_text())
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        total = len(data['slides'])
        for i, s in enumerate(data['slides'], 1):
            html = page(R[s['type']](s), i, total, data['series']).replace("</style>", EXTRA2 + "</style>", 1)
            await pg.set_content(html, wait_until="load")
            await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(200)
            await pg.screenshot(path=str(H2 / f"btx-dev-cooking-{i}.jpg"), type="jpeg", quality=92)
        await b.close()
asyncio.run(run())
