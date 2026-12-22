// Render reel.html layers to PNG frames.
// node render.js job.json worker nworkers
// job.json: {cfg:{layer:'bg'|'fg',...}, out:"dir", frames:N, fps:30, transparent:true}
// Worker w renders frames w, w+n, w+2n ...
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const job = JSON.parse(fs.readFileSync(process.argv[2])); const W = +(process.argv[3] || 0), N = +(process.argv[4] || 1);
(async () => {
  const b = await chromium.launch({args: ['--allow-file-access-from-files']});
  const pg = await b.newPage({viewport: {width: 1080, height: 1920}});
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto('file://' + path.join(__dirname, 'reel.html'));
  await pg.evaluate(c => init(c), job.cfg); await pg.waitForTimeout(300);
  fs.mkdirSync(job.out, {recursive: true});
  for (let i = W; i < job.frames; i += N) {
    const f = path.join(job.out, String(i).padStart(5, '0') + '.png');
    if (fs.existsSync(f)) continue;
    await pg.evaluate(t => setT(t), i / job.fps);
    await pg.screenshot({path: f, omitBackground: job.transparent !== false});
  }
  if (errs.length) console.log('ERR', errs.slice(0, 5)); await b.close();
})();
