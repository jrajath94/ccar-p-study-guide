// Usage: node mmrender.js in.json out.json MERMAID_JS
// in.json: {"id": "mermaid source"}. out.json: {"id": "<svg...>"}
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [inp, out, lib, css] = process.argv.slice(2);
  const src = JSON.parse(fs.readFileSync(inp, 'utf8'));
  const br = await chromium.launch();
  const pg = await br.newPage();
  await pg.setContent('<html><head><style>' + (css ? fs.readFileSync(css, 'utf8') : '') + '</style></head><body><span style="font-family:Plus Jakarta Sans">x</span></body></html>');
  await pg.evaluate(async () => { await document.fonts.load('13px "Plus Jakarta Sans"'); await document.fonts.ready; });
  await pg.addScriptTag({ path: lib });
  const res = await pg.evaluate(async (src) => {
    mermaid.initialize({ startOnLoad: false, theme: 'base', securityLevel: 'strict',
      flowchart: { htmlLabels: false, curve: 'basis', nodeSpacing: 22, rankSpacing: 30, padding: 6 },
      themeVariables: { fontFamily: 'Plus Jakarta Sans, sans-serif', fontSize: '13px',
        primaryColor: '#ffffff', primaryBorderColor: '#1f2937', primaryTextColor: '#111827',
        lineColor: '#4b5563', secondaryColor: '#f3f4f6', tertiaryColor: '#ffffff', edgeLabelBackground: '#ffffff' } });
    const o = {};
    for (const [k, v] of Object.entries(src)) {
      try { o[k] = (await mermaid.render('m_' + k, v)).svg; } catch (e) { o[k] = 'ERROR ' + e.message; }
    }
    return o;
  }, src);
  fs.writeFileSync(out, JSON.stringify(res));
  await br.close();
})();
