// Usage: node render.js in.html out.pdf format landscape(0|1) footer(0|1) margin
const { chromium } = require('playwright');
(async () => {
  const [inp, out, fmt, land, foot, margin] = process.argv.slice(2);
  const br = await chromium.launch();
  const pg = await br.newPage();
  await pg.goto('file://' + require('path').resolve(inp));
  await pg.evaluate(() => document.fonts.ready);
  const ft = '<div style="font-family:sans-serif;font-size:7.5pt;color:#55606d;width:100%;text-align:center"><span class="pageNumber"></span> / <span class="totalPages"></span></div>';
  await pg.pdf({ path: out, format: fmt, landscape: land === '1', printBackground: true,
    displayHeaderFooter: foot === '1', headerTemplate: '<div></div>', footerTemplate: foot === '1' ? ft : '<div></div>',
    margin: { top: margin, bottom: foot === '1' ? '0.65in' : margin, left: margin, right: margin } });
  await br.close();
})();
