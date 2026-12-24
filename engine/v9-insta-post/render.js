// render.js TL.json OUTDIR WORKER WORKERS [frame,frame] : transparent overlay PNGs at 30 fps
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const [tlp,out,k,n,only]=process.argv.slice(2),tl=JSON.parse(fs.readFileSync(tlp));
 const br=await chromium.launch(),pg=await br.newPage({viewport:{width:1080,height:1350}});
 await pg.goto('file://'+path.join(process.env.ENGINE||__dirname,'engine.html'));
 await pg.evaluate(tl=>init(tl),tl);await pg.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load()))});
 const N=Math.round(tl.total*30),list=only?only.split(',').map(Number):[...Array(N).keys()].filter(f=>f%n==k);
 for(const f of list){await pg.evaluate(t=>setT(t),f/30+1e-4);await pg.screenshot({path:`${out}/${String(f).padStart(4,'0')}.png`,omitBackground:true})}
 await br.close()})();
