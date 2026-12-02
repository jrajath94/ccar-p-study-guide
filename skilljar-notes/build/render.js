// render.js IN.pre.html OUT.html OUT.pdf
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const [inp, outHtml, outPdf] = process.argv.slice(2);
const NM = path.join(__dirname, 'node_modules');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 900, height: 1200 } });
  const errs = [];
  page.on('pageerror', e => errs.push(String(e)));
  await page.goto('file://' + path.resolve(inp));
  await page.addScriptTag({ path: path.join(NM, 'mermaid/dist/mermaid.min.js') });
  await page.addScriptTag({ path: path.join(NM, 'd3/dist/d3.min.js') });
  await page.addScriptTag({ path: path.join(NM, 'markmap-lib/dist/browser/index.iife.js') });
  await page.addScriptTag({ path: path.join(NM, 'markmap-view/dist/browser/index.js') });
  const report = await page.evaluate(async () => {
    const bad = [];
    mermaid.initialize({ startOnLoad: false, theme: 'base', securityLevel: 'strict', htmlLabels: false,
      flowchart: { htmlLabels: false, useMaxWidth: true, wrappingWidth: 180 },
      themeVariables: { fontFamily: 'Plus Jakarta Sans, sans-serif', fontSize: '15px', primaryColor: '#eef3ff', primaryBorderColor: '#1d4ed8',
        primaryTextColor: '#1b1f24', lineColor: '#4a5560', secondaryColor: '#eefaf3', tertiaryColor: '#fff7e8' } });
    let i = 0;
    for (const pre of [...document.querySelectorAll('pre.mermaid-src')]) {
      const code = pre.textContent; i++;
      try { const { svg } = await mermaid.render('m' + i, code); pre.outerHTML = svg; }
      catch (e) { bad.push('mermaid#' + i + ': ' + String(e).slice(0, 160) + ' :: ' + code.slice(0, 80));
        const d = document.createElement('pre'); d.textContent = code; pre.replaceWith(d);
        document.querySelectorAll('#dm' + i + ', #m' + i).forEach(x => x.remove()); }
    }
    await document.fonts.ready;
    const { Transformer } = window.markmap; const { Markmap } = window.markmap;
    const tr = new Transformer();
    let k = 0;
    for (const pre of [...document.querySelectorAll('pre.markmap-src')]) {
      k++;
      try {
        const { root } = tr.transform(pre.textContent);
        const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
        pre.replaceWith(svg);
        const mm = Markmap.create(svg, { duration: 0, autoFit: true, initialExpandLevel: -1, spacingVertical: 8, paddingX: 10, fitRatio: 0.9, maxWidth: 240,
          color: (n) => ['#1d4ed8', '#b42318', '#0f7a43', '#6d28d9', '#a15c00', '#0e7490', '#be185d'][(n.state && n.state.path ? n.state.path.split('.').length > 1 ? +n.state.path.split('.')[1] : 0 : 0) % 7] }, root);
        await new Promise(r => setTimeout(r, 300)); await mm.fit();

      } catch (e) { bad.push('markmap#' + k + ': ' + String(e).slice(0, 160)); }
    }
    await new Promise(r => setTimeout(r, 500));
    // freeze: drop mermaid/d3 script tags so the HTML is static
    document.querySelectorAll('script').forEach(s => s.remove());
    return { mermaid: i, markmap: k, bad };
  });
  fs.writeFileSync(outHtml, '<!DOCTYPE html>\n' + await page.evaluate(() => document.documentElement.outerHTML));
  await page.pdf({ path: outPdf, format: 'Letter', printBackground: true, margin: { top: '16mm', bottom: '16mm', left: '15mm', right: '15mm' },
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#666;font-family:sans-serif"><span class="pageNumber"></span> / <span class="totalPages"></span></div>' });
  await browser.close();
  console.log(JSON.stringify({ ...report, errs }));
})();
