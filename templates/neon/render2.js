const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:1080,height:1350}, deviceScaleFactor:1 });
 for (const f of process.argv.slice(2)) { await p.goto('file://'+path.resolve(f)); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
  const s = await p.$$('.slide'); const name = path.basename(f,'.html');
  for (let i=0;i<s.length;i++){ const over = await s[i].evaluate(el=>{const b=el.querySelector('.body'); if(!b) return 0; const top=el.getBoundingClientRect().top; return b.scrollHeight>b.clientHeight+2 && b.clientHeight>0 ? 9999 : Math.round(b.getBoundingClientRect().bottom-top);});
   if (over>1225) console.log('OVERFLOW',name,i+1,over);
   await s[i].screenshot({path:`posts/out/${name}-${i+1}.jpg`,type:'jpeg',quality:92}); } }
 await b.close(); })();
