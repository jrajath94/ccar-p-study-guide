const { chromium } = require('/home/claude/sj/node_modules/playwright');
(async () => {
  const [inp, out] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + inp, { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  await p.emulateMedia({ media: 'print' });
  await p.pdf({ path: out, printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
