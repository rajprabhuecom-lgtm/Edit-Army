// Export the logo to PNG: node export.js  (run from this folder)
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const dir = __dirname; const svg = fs.readFileSync(path.join(dir, 'logo.svg'), 'utf8');
const page = (bg, w, h, inner) => `<!doctype html><html><head><link rel=stylesheet href="brand.css">
<style>html,body{margin:0;background:${bg};width:${w}px;height:${h}px;overflow:hidden}
.c{width:${w}px;height:${h}px;display:flex;align-items:center;justify-content:center}</style></head>
<body><div class=c>${inner}</div></body></html>`;
const jobs = [
  ['logo_full.png', 'transparent', 1240, 360, svg],
  ['logo_full_on_dark.png', '#080A0D', 1400, 500, svg],
  ['logo_icon.png', 'transparent', 340, 360, svg.replace('viewBox="0 0 1240 360" width="1240" height="360"', 'viewBox="0 0 340 360" width="340" height="360"')],
];
(async () => {
  const b = await chromium.launch();
  for (const [name, bg, w, h, inner] of jobs) {
    const tmp = path.join(dir, '_tmp.html'); fs.writeFileSync(tmp, page(bg, w, h, inner));
    const p = await b.newPage({viewport: {width: w, height: h}, deviceScaleFactor: 2});
    await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({path: path.join(dir, name), omitBackground: bg === 'transparent'}); await p.close();
    console.log('wrote', name);
  }
  fs.unlinkSync(path.join(dir, '_tmp.html')); await b.close();
})();
