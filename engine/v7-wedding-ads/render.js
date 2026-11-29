// node render.js <ad dir> <worker> <nworkers> [frames.json]  -> <dir>/ov/NNNNN.png (every frame, transparent)
const {chromium}=require('playwright');const fs=require('fs');const [d,w,n,only]=[process.argv[2],+process.argv[3],+process.argv[4],process.argv[5]];
(async()=>{const tl=JSON.parse(fs.readFileSync(`${d}/timeline.json`));const nfr=Math.round(tl.total*tl.fps);let idx=only?JSON.parse(fs.readFileSync(only)):[];if(!only)for(let i=w;i<nfr;i+=n)idx.push(i);
 const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('file:///home/user/w/gfx/wedding.html');await pg.evaluate(tl=>init(tl),tl);await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(500);
 for(const i of idx){await pg.evaluate(t=>setT(t),i/tl.fps);await pg.screenshot({path:`${d}/ov/${String(i).padStart(5,'0')}.png`,omitBackground:true})}
 if(errs.length)console.log('ERR',errs.slice(0,5));await b.close()})();
