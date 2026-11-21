// usage: node rec.js page.html seconds out_silent.mp4 [fps] [onlyFramesAt=comma list of seconds -> png previews]
const puppeteer = require('/home/claude/fonts/node_modules/puppeteer-core');
const {spawn} = require('child_process');
(async () => {
  const [file, secs, out, fpsArg, previews] = process.argv.slice(2);
  const fps = +(fpsArg || 30);
  const b = await puppeteer.launch({executablePath: '/usr/bin/google-chrome',
    args: ['--no-sandbox', '--allow-file-access-from-files', '--disable-web-security', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']});
  const p = await b.newPage();
  p.on('console', m => console.log('PAGE:', m.text()));
  p.on('pageerror', e => console.log('ERR:', e.message));
  await p.setViewport({width: 1080, height: 1920, deviceScaleFactor: 1});
  await p.goto('file://' + file, {waitUntil: 'networkidle0'});
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => window.ready ? window.ready() : null);
  if (previews) {
    for (const t of previews.split(',')) {
      await p.evaluate(t => window.seek(+t), t);
      await p.screenshot({path: out.replace('.mp4', '') + '_t' + t + '.jpg', type: 'jpeg', quality: 85});
    }
    await b.close(); return;
  }
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(fps), out], {stdio: ['pipe', 'inherit', 'inherit']});
  const N = Math.round(+secs * fps);
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => window.seek(t), i / fps);
    const buf = await p.screenshot({type: 'jpeg', quality: 92});
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 150 === 0) console.log('frame', i, '/', N);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await b.close();
  console.log('done', out);
})();
