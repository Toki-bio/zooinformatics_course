// Render TeX formulas at build time with KaTeX (called by build.py; reads HTML on stdin, writes HTML to stdout).
// Source form:  <div class="formula tex"> one TeX formula per line </div>
// Each non-empty line becomes one display formula. Lines are TeX, not HTML.
// Output needs only the KaTeX stylesheet (linked by build.py); no script runs in the browser.
const katex = require('katex');
let src = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', d => (src += d));
process.stdin.on('end', () => {
  let n = 0;
  const out = src.replace(/<div class="formula tex">([\s\S]*?)<\/div>/g, (m, body) => {
    const lines = body.split('\n').map(s => s.trim()).filter(Boolean);
    const html = lines.map(t => {
      n++;
      return katex.renderToString(t, { displayMode: true, throwOnError: true, output: 'html', strict: 'error' });
    }).join('\n');
    return '<div class="formula tex">' + html + '</div>';
  });
  process.stderr.write(`tex.js: ${n} formulas rendered\n`);
  process.stdout.write(out);
});
