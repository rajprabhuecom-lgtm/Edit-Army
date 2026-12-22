// render overlay frames [from,to) of plan time at 30fps; PNG with alpha
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [a,b,out,only]=process.argv.slice(2);const tl=JSON.parse(fs.readFileSync(process.env.TL||'/tmp/v4/w/tl4.json'));
 const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});
 await pg.goto('file:///tmp/v4/engine.html');await pg.evaluate(tl=>init(tl),tl);await pg.evaluate(()=>document.fonts.ready);
 const list=only?only.split(',').map(Number):[...Array(+b-+a).keys()].map(i=>i+ +a);
 for(const f of list){const full=await pg.evaluate(t=>setT(t),f/30);
  await pg.screenshot({path:`${out}/${String(f).padStart(4,'0')}.png`,omitBackground:true})}
 await br.close()})();
