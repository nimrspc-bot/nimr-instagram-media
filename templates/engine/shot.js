// usage: node shot.js W H out_dir file1.html file2.html ...
const puppeteer = require('/home/claude/fonts/node_modules/puppeteer-core');
(async () => {
  const [W, H, out, ...files] = process.argv.slice(2);
  const b = await puppeteer.launch({executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--allow-file-access-from-files', '--disable-web-security']});
  const p = await b.newPage();
  await p.setViewport({width: +W, height: +H, deviceScaleFactor: 1});
  for (const f of files) {
    await p.goto('file://' + f, {waitUntil: 'networkidle0'});
    await p.evaluate(() => document.fonts.ready);
    await new Promise(r => setTimeout(r, 150));
    const name = f.split('/').pop().replace('.html', '.jpg');
    await p.screenshot({path: out + '/' + name, type: 'jpeg', quality: 93});
    console.log(name);
  }
  await b.close();
})();
