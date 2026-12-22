const {chromium}=require(process.env.PW||'playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///tmp/br/br.html');
for(const [k,n] of [['walk',84],['food',84]]){fs.mkdirSync('/tmp/br/'+k,{recursive:true});
 for(let i=0;i<n;i++){const d=await p.evaluate(([k,t])=>frame(k,t),[k,i/30]);fs.writeFileSync(`/tmp/br/${k}/${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'));}}
await b.close()})();
