// render.js TL.json PHOTOS.json OUTDIR WORKER WORKERS [frame,frame] : transparent overlay PNGs, 1080x1920 at 30 fps. PHOTOS.json: [{file, before:[x,y,w], after:[x,y,w]}]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const [tlp,php,out,k,n,only]=process.argv.slice(2),tl=JSON.parse(fs.readFileSync(tlp)),dir=path.dirname(path.resolve(php));
 const crops=JSON.parse(fs.readFileSync(php)).map(c=>({...c,src:'data:image/jpeg;base64,'+fs.readFileSync(path.resolve(dir,c.file)).toString('base64')}));
 const br=await chromium.launch(),pg=await br.newPage({viewport:{width:1080,height:1920}});
 await pg.goto('file://'+path.join(__dirname,'engine.html'));await pg.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load()))});await pg.evaluate(([tl,c])=>init(tl,c),[tl,crops]);
 const N=Math.round(tl.total*30),list=only?only.split(',').map(Number):[...Array(N).keys()].filter(f=>f%n==k);
 for(const f of list){await pg.evaluate(t=>setT(t),f/30+1e-4);await pg.screenshot({path:`${out}/${String(f).padStart(4,'0')}.png`,omitBackground:true})}
 await br.close()})();
