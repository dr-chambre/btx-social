import os
OUT = 'posts'
os.makedirs(OUT, exist_ok=True)

HASH = '9f3a1c7e04b2d88a 6e1f0c93ab57d2e4 c18b77f20a9e3d61 00000000003af27c 5b9e2d04f71c8a3e d2a76c1e90b4f385 7e04b2d88a9f3a1c 00000000001c8a3e'
GLOWS = ['left:-250px;top:420px', 'right:-350px;top:-250px', 'left:-300px;bottom:-350px', 'right:-300px;bottom:-200px', 'left:90px;top:-450px']

def frame(inner, top_l, top_r, bottom, i, warn=False, hashbg=False):
    g = f'<div class="glow{" warn" if warn else ""}" style="{GLOWS[i % 5]}"></div>'
    h = f'<div class="hash">{HASH}</div>' if hashbg else ''
    return f'''<div class="slide"><div class="grid"></div>{g}<div class="scan"></div>{h}
<div class="top"><span><span class="dot"></span>{top_l}</span><span>{top_r}</span></div>
{inner}
<div class="bottom">{bottom}</div></div>'''

def cover(n, prompt, title, sub, chips, foot):
    inner = f'''<div class="body" style="top:330px"><div class="prompt">{prompt}<span class="c"></span></div>
<h1>{title}</h1><p class="sub">{sub}</p>
<div class="chips">{''.join(f'<span class="chip">{c}</span>' for c in chips)}</div></div>'''
    return frame(inner, f'BTX 101 · #{n}', '@btx.community', f'<span>{foot}</span><span class="swipe">SWIPE →</span>', 0, hashbg=True)

def page(i, label, inner, top=200, warn=False):
    return frame(f'<div class="body c" style="top:{top}px">{inner}</div>', label, f'0{i} / 05',
                 '<span>Not financial advice.</span><span>btx-community.com</span>', i - 1, warn=warn)

def cta(label, title, extra=''):
    inner = f'''<h2>{title}</h2>{extra}
<div class="cta"><div class="main">Telegram<span>link in bio</span></div>
<div>btx-community.com<span>website</span></div>
<div>network.btx-monitoring.com<span>live network</span></div></div>
<p class="disc">Run by community members, not the official BTX team.<br>Not financial advice. Crypto assets carry high risks.</p>'''
    return frame(f'<div class="body c">{inner}</div>', label, '05 / 05',
                 '<span>@btx.community</span><span>follow for more</span>', 4)

def rows(items):
    return '<div class="rows">' + ''.join(f'<div class="row"><div class="n">{n}</div><div><div class="t">{t}</div><div class="d">{d}</div></div></div>' for n, t, d in items) + '</div>'

def term(lines):
    return '<div class="term"><div class="bar"><i></i><i></i><i></i></div><div class="ln">' + '<br>'.join(lines) + '</div></div>'

POSTS = {}

# ---------- #7 Tue 15.12. ----------
POSTS['07-different'] = [
 cover(7, '$ btx --diff bitcoin', 'What makes<br>BTX <em>different?</em>', "Bitcoin's rules. Rebuilt for the quantum era.",
       ['post-quantum', 'gpu mining', '21M cap'], 'block ≈ 90 s · cap 21M'),
 page(2, 'BTX vs. Bitcoin', '''<h2 style="font-size:104px">Same rules.<br><em>New armor.</em></h2>
<table><tr><th></th><th class="b">BTX</th><th>BITCOIN</th></tr>
<tr><td class="k">Signatures</td><td class="b">Post-quantum<small>ML-DSA · SLH-DSA</small></td><td class="o">Classic<small>ECDSA · Schnorr</small></td></tr>
<tr><td class="k">Mining</td><td class="b">GPUs<small>MatMul proof of work</small></td><td class="o">ASICs<small>SHA-256</small></td></tr>
<tr><td class="k">Block time</td><td class="b">≈ 90 s</td><td class="o">≈ 10 min</td></tr>
<tr><td class="k">Max supply</td><td class="b">21,000,000<span class="same">SAME</span></td><td class="o">21,000,000</td></tr></table>''', top=180),
 page(3, '01 · Signatures', '''<h2>Locks built for<br>the <em>quantum era</em></h2>
<p class="p">Coins are locked with signatures meant to withstand quantum computers. Standardised by NIST, used since block 0.</p>
''' + rows([('A', 'ML-DSA-44', 'NIST FIPS 204 · for everyday spending'), ('B', 'SLH-DSA', 'NIST FIPS 205 · hash-based fallback')]) + '''
<div class="big" style="font-size:120px">btx1z…</div><p class="p" style="margin-top:6px">Every one of these addresses starts like this.</p>'''),
 page(4, '02 · Mining', '''<h2>Matrix math<br>instead of <em>hashing</em></h2>
<p class="p">BTX miners multiply large matrices: the same work AI accelerators are built for. No ASICs needed.</p>''' +
 term(['<span class="g">$</span> mining on', '<span class="m">  ✓ NVIDIA GPU   (CUDA)</span>', '<span class="m">  ✓ Apple GPU    (Metal)</span>', '<span class="x">  ✗ CPU          not supported</span>', '<span class="m">  → one block ≈ every 90 s</span>'])),
 cta('03 · Under the hood', 'Familiar<br>under the <em>hood</em>',
     '<p class="p">The node is built on Bitcoin Knots v29.2. btxd, btx-cli, RPC and PSBTs work the way Bitcoin users know them.</p>'),
]

# ---------- #8 Wed 16.12. ----------
POSTS['08-goal'] = [
 cover(8, '$ btx --mission', 'What is BTX<br>trying to <em>build?</em>', 'Sound money for the quantum era. Plus an open network for AI.',
       ['money', 'mining', 'ai network'], 'what runs today · what comes next'),
 page(2, 'Goal 01 · Money', '''<h2>Bitcoin's rules.<br><em>Quantum-safe.</em></h2>
''' + rows([('21M', 'Hard cap', 'Never more than 21,000,000 BTX.'), ('⛏', 'Mining only', 'New BTX only come from mining.'), ('½', 'Halving', 'Every 525,000 blocks, about every 18 months.')]) +
 '<p class="p">Bitcoin still has to solve the switch to post-quantum signatures. BTX started with them.<span class="status s-live">LIVE</span></p>'),
 page(3, 'Goal 02 · Mining', '''<h2>Mining on <em>GPUs</em>,<br>not ASIC farms</h2>
<p class="p">BTX uses matrix multiplication as proof of work. Gaming and workstation GPUs can take part. No special mining chips required.</p>''' +
 term(['<span class="g">$</span> btx mining --hardware', '<span class="m">  gaming GPU       </span><span class="g">✓</span>', '<span class="m">  workstation GPU  </span><span class="g">✓</span>', '<span class="m">  custom ASIC      </span><span class="m">not needed</span>']) +
 '<p class="p">Status <span class="status s-live">LIVE</span></p>'),
 page(4, 'Goal 03 · What comes next', '''<h2>An open network<br>for <em>AI</em> and swaps</h2>''' +
 rows([('AI', 'Native Model Network <span class="status s-test">EARLY STAGE</span>', 'Nodes find and share verified, free AI models and run them locally. Not release-qualified yet.'),
       ('⇄', 'SwapNet <span class="status s-test">IN TESTING</span>', 'Atomic swaps directly between two people, e.g. BTX for BTC. Not audited, not for real funds yet.')])),
 cta('Why it matters', 'Prepare now,<br>not <em>later.</em>',
     '<p class="p">Strong money rules, open mining, and room to grow. Follow along as it gets built.</p>'),
]

# ---------- #9 Thu 17.12. ----------
POSTS['09-myth'] = [
 cover(9, '$ btx --myth-check', '<span style="font-size:104px;display:block;line-height:1"><em class="r">Myth:</em> quantum<br>computers break<br>Bitcoin <em class="r">tomorrow</em></span>', "What's true, what's not, and why BTX prepares anyway.",
       [], 'myth vs. fact'),
 page(2, 'Fact 01', '''<h2>Not <em>tomorrow.</em></h2>
<p class="p">Today's quantum computers are far too small and too error-prone to break Bitcoin's signatures.</p>
<p class="p">When they might get there is unknown. Expert estimates differ widely.</p>
<div class="vs"><div class="card r"><div class="label r">Myth</div><div class="t">"Your coins can be stolen next week."</div></div>
<div class="card g"><div class="label">Fact</div><div class="t">No known machine can do this today.</div></div></div>'''),
 page(3, 'Fact 02', '''<h2>Signatures are the<br><em>weak spot</em></h2>
<p class="p">A large enough quantum computer running <b>Shor's algorithm</b> could work out a private key from its public key. That threatens ECDSA and Schnorr signatures.</p>
''' +
 term(['<span class="m">public key</span> <span class="g">──Shor──▶</span> private key', '<span class="x">  ✗ ECDSA · Schnorr at risk</span>', '', '<span class="m">SHA-256</span>    <span class="g">──Grover─▶</span> weakened', '<span class="g">  ✓ not broken</span>'])),
 page(4, 'Fact 03', '''<h2>Switching takes <em>years</em></h2>
<p class="p">Coins with a public key already visible on the chain, e.g. from reused addresses, are at risk first. Moving to new signatures needs:</p>''' +
 rows([('1', 'Broad agreement', 'Everyone has to accept the new rules.'), ('2', 'New software', 'Wallets, nodes and services all update.'), ('3', 'Every holder moves coins', 'Old coins stay exposed until they move.')])),
 cta('So why BTX?', 'Nothing<br>to <em>migrate.</em>',
     '<p class="p">BTX uses NIST-standardised post-quantum signatures (FIPS 204, FIPS 205) from block 0. Not a reason to panic. A reason to prepare.</p>'),
]

# ---------- #10 Fri 18.12. ----------
POSTS['10-ticker'] = [
 cover(10, '$ btx --verify', 'Not every "BTX"<br>is <em>our BTX</em>', "Same ticker, different coins. Here's how to tell them apart.",
       ['ticker', 'price', 'address'], 'stay safe · check twice'),
 page(2, '01 · The ticker', '''<h2>"BTX" is taken<br><em class="r">several times</em></h2>
<p class="p">Other projects use the same ticker, for example <b>BitCore</b> and <b>BitciX</b>.</p>
<div class="vs"><div class="card r"><div class="label r">Careful</div><div class="t">Prices for "BTX" on CoinGecko or CoinLore are <b>not</b> this project.</div></div>
<div class="card g"><div class="label">This project</div><div class="t">Post-quantum BTX. Addresses start with btx1z.</div></div></div>''', warn=True),
 page(3, '02 · The price', '''<h2>No exchange<br><em>listing</em> yet</h2>
<p class="p">BTX is not listed on any exchange today. Trading happens over the counter (OTC).</p>
<p class="p">btxprice.com shows a <b>model price</b>, not an exchange rate. An "exchange price" for BTX almost always belongs to a different coin.</p>'''),
 page(4, '03 · Check it yourself', '''<h2>How to spot<br>the <em>real</em> BTX</h2>''' +
 rows([('✓', 'Addresses start with btx1z', 'Post-quantum P2MR address format.'), ('✓', 'Code: github.com/btxchain/btx', 'The official source code and releases.'), ('✓', 'Explorer: btxscan.io', 'Look up blocks, transactions and addresses.')])),
 cta('Stay safe', 'Never share<br>your <em>seed.</em>',
     '<p class="p">Nobody from the community will ever ask for your seed, keys or funds. If someone does, it\'s a scam.</p>'),
]

# ---------- #11 Sat 19.12. ----------
POSTS['11-keys'] = [
 cover(11, '$ btx --self-custody', 'Your keys.<br><em>Your coins.</em>', 'How to keep your BTX safe yourself.',
       ['seed', 'backup', 'test'], 'self-custody basics'),
 page(2, '01 · The seed', '''<h2>The seed <em>is</em><br>the wallet</h2>
<p class="p">Every key and every address of your wallet comes from the seed.</p>''' +
 term(['<span class="g">seed</span>  → all keys, all addresses', '<span class="g">passphrase</span> → only locks the wallet file', '', '<span class="x">! anyone with your seed can spend</span>', '<span class="x">  your coins, no passphrase needed</span>'])),
 page(3, '02 · Never upload', '''<h2>Never upload<br>your <em class="r">wallet file</em></h2>
<p class="p">A website that asks for your seed or your wallet file can take your coins. Keep both offline.</p>
<div class="vs"><div class="card r"><div class="label r">Never</div><div class="t">Type your seed into a website or send a wallet file.</div></div>
<div class="card g"><div class="label">Always</div><div class="t">Install wallets only from links you trust.</div></div></div>''', warn=True),
 page(4, '03 · Back it up', '''<h2>Back it up.<br><em>Test</em> it first.</h2>''' +
 rows([('1', 'Write the seed on paper', 'Steel is even better. Keep it away from cameras and cloud.'), ('2', 'Two backups, two places', 'Encrypted, stored separately.'), ('3', 'Restore before you fund', 'Prove the backup works, then start with a small test amount.')])),
 cta('Learn more', 'The full<br><em>guide</em>',
     '<p class="p">Step-by-step self-custody guide by Jpp: btx-community.com → Links → Self-custody guide.</p>'),
]

for name, slides in POSTS.items():
    html = '<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../fonts.css"><link rel="stylesheet" href="../neon.css"></head><body>' + '\n'.join(slides) + '</body></html>'
    open(f'{OUT}/{name}.html', 'w').write(html.replace('node_modules', '../node_modules'))
    print(name, len(slides))
