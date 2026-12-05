// Render lesson.html scenes to PNG frames.
// node render.js jobs.json [worker nworkers]
// jobs.json: [{cfg:{mode,...}, out:"dir", dur:3.2, fps:25, clip:{x,y,width,height}|null, transparent:true}]
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const jobs = JSON.parse(fs.readFileSync(process.argv[2])); const W = +(process.argv[3] || 0), N = +(process.argv[4] || 1);
(async () => {
  const b = await chromium.launch({args: ['--allow-file-access-from-files']});
  const pg = await b.newPage({viewport: {width: 1920, height: 1080}});
  const errs = []; pg.on('pageerror', e => errs.push(e.message)); pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()) });
  for (let j = W; j < jobs.length; j += N) {
    const job = jobs[j]; fs.mkdirSync(job.out, {recursive: true});
    await pg.goto('file://' + path.join(__dirname, 'lesson.html'));
    await pg.evaluate(c => init(c), job.cfg); await pg.waitForTimeout(150);
    const n = job.frames || Math.round(job.dur * job.fps);
    for (let i = 0; i < n; i++) {
      await pg.evaluate(t => setT(t), i / job.fps);
      await pg.screenshot({path: path.join(job.out, String(i).padStart(4, '0') + '.png'), omitBackground: job.transparent !== false, clip: job.clip || undefined});
    }
    console.log('done', job.out, n);
  }
  if (errs.length) console.log('ERR', errs.slice(0, 5)); await b.close();
})();
