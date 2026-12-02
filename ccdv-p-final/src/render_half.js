// Usage: node render_half.js in.html out.pdf "footer label"
const { chromium } = require('playwright');
(async () => {
  const [inp, out, label] = process.argv.slice(2);
  const br = await chromium.launch();
  const pg = await br.newPage();
  await pg.goto('file://' + require('path').resolve(inp));
  await pg.evaluate(() => document.fonts.ready);
  const ft = `<div style="font-family:sans-serif;font-size:6pt;color:#55606d;width:100%;text-align:right;padding-right:0.24in">${label} &#183; <span class="pageNumber"></span> / <span class="totalPages"></span></div>`;
  await pg.pdf({ path: out, preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<div></div>', footerTemplate: ft });
  await br.close();
})();
