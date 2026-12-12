// node shot.js jobs.json   jobs: [{html, out, w, h}]
const puppeteer = require('/home/claude/fonts/node_modules/puppeteer-core');
(async () => {
  const jobs = require(require('path').resolve(process.argv[2]));
  const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', protocolTimeout: 600000,
    args: ['--no-sandbox', '--allow-file-access-from-files', '--disable-web-security', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  for (const j of jobs) {
    const p = await b.newPage();
    p.on('pageerror', e => console.log('ERR', j.out, e.message));
    p.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', j.out, m.text()); });
    await p.setViewport({ width: j.w, height: j.h, deviceScaleFactor: 1 });
    await p.goto('file://' + j.html, { waitUntil: 'networkidle0', timeout: 300000 });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForFunction('window.DONE === true', { timeout: 300000, polling: 200 });
    await p.screenshot({ path: j.out, type: 'jpeg', quality: 93 });
    await p.close(); console.log('ok', j.out);
  }
  await b.close();
})();
