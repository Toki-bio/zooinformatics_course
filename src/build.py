"""Build the course pages from src/.

    python src/build.py            build every lesson
    python src/build.py 2          build lesson 2 only

Lesson 1 is a single hand-written page (src/lesson01/lesson01.html).
Later lessons are assembled from sections: src/lessonNN/lesson.json gives the title,
introduction and order of work; src/lessonNN/sections/NN-slug.{html,js,css} are the sections.

Outputs
    lessons/NN-slug/index.html      the course page (GitHub Pages)
    build/lessonNN.html             the same page without the course frame, for preview
                                    or for publishing elsewhere (build/ is not tracked)
"""
import io, os, re, sys, glob, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')
STYLE_SOURCE = os.path.join(SRC, 'lesson01', 'lesson01.html')

# The course, in order. Add a lesson here and in index.html.
LESSONS = [
    {'number': 1, 'slug': '01-pre-assembly', 'title': 'Pre-Assembly Read Profiling'},
    {'number': 2, 'slug': '02-assembly', 'title': 'Genome Assembly'},
    {'number': 3, 'slug': '03-annotation', 'title': 'Repeats, Genes and ROH'},
    {'number': 4, 'slug': '04-demography', 'title': 'Population History from One Genome'},
    {'number': 5, 'slug': '05-many-genomes', 'title': 'Population History from Many Genomes'},
    {'number': 6, 'slug': '06-methylation', 'title': 'DNA Methylation from Long Reads'},
    {'number': 7, 'slug': '07-sines-satellites', 'title': 'SINEs and Satellite DNA'},
    {'number': 8, 'slug': '08-search', 'title': 'Searching Sequences'},
    {'number': 9, 'slug': '09-trees', 'title': 'Building Phylogenetic Trees'},
]


def read(path):
    with io.open(path, encoding='utf-8') as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


COPY_JS = '''/* ---- copy buttons ---- */
(function(){function sel(el){const r=document.createRange();r.selectNodeContents(el);const s=getSelection();s.removeAllRanges();s.addRange(r)}
document.querySelectorAll('.code button').forEach(b=>b.addEventListener('click',()=>{const t=b.nextElementSibling.innerText;const done=()=>{b.textContent='copied';setTimeout(()=>b.textContent='copy',1400)};
 try{navigator.clipboard.writeText(t).then(done,()=>sel(b.nextElementSibling))}catch(e){sel(b.nextElementSibling)}}))})();'''

FRAME_CSS = '''
/* ---- course frame (standalone hosting) ---- */
body{margin:0}
img{max-width:100%}
[hidden]{display:none!important}
/* long words (file names, sequences) wrap instead of widening the page */
.wrap{overflow-wrap:break-word}
.crumb{font-family:var(--f-mono);font-size:12.5px;color:var(--muted);display:flex;gap:8px;flex-wrap:wrap}
.crumb a{color:var(--accent);text-decoration:none}.crumb a:hover{text-decoration:underline}
.lesson-nav{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;border-top:1px solid var(--line);padding-top:16px;font-size:14.5px}
.lesson-nav a{color:var(--accent);text-decoration:none;font-weight:600}
.lesson-nav a:hover{text-decoration:underline}
.lesson-nav .next{margin-left:auto;text-align:right}
'''


def lesson_page(n):
    """Return (head_html_with_style, body_html) of lesson n without the course frame."""
    if n == 1:
        s = read(STYLE_SOURCE)
        i = s.index('</style>')
        body = s[i + len('</style>'):]
        if os.path.exists(os.path.join(SRC, 'basics', f'{LESSONS[0]["slug"]}.html')):
            body = body.replace('</h1>\n', '</h1>\n  <p class="lede"><a href="basics/">New here? Start with the basics of this lesson</a>: a few short blocks with things to try.</p>\n', 1)
        return s[:i], body
    cfg = json.loads(read(os.path.join(SRC, f'lesson{n:02d}', 'lesson.json')))
    base = read(STYLE_SOURCE)
    style = base[base.index('<style>') + 7:base.index('</style>')]
    links = base[:base.index('<style>')]
    links = re.sub(r'<title>.*?</title>', f'<title>{cfg["title"]}</title>', links)
    sec_dir = os.path.join(SRC, f'lesson{n:02d}', 'sections')
    slugs = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(sec_dir, '[0-9][0-9]-*.html')))
    opt = lambda f: read(os.path.join(sec_dir, f)) if os.path.exists(os.path.join(sec_dir, f)) else ''
    steps = '\n'.join(
        f'    <li><div><b>{st["title"]}</b><a href="#s{i + 1:02d}">section {i + 1}</a>'
        f'<div class="d">{st["what"]}</div><div class="t">{st["tools"]}</div></div></li>'
        for i, st in enumerate(cfg['steps']))
    intro = '\n'.join(f'  <p class="lede">{p}</p>' for p in cfg['intro'])
    first = ('  <p class="lede"><a href="basics/">New here? Start with the basics of this lesson</a>: a few short blocks with things to try.</p>\n'
             if os.path.exists(os.path.join(SRC, 'basics', f'{LESSONS[n - 1]["slug"]}.html')) else '')
    header = f'''<header style="display:flex;flex-direction:column;gap:12px">
  <div class="eyebrow">{cfg["eyebrow"]}</div>
  <h1>{cfg["title"]}</h1>
{first}{intro}
</header>

<section aria-labelledby="flow{n}">
  <h2 id="flow{n}">The order of work</h2>
  <ol class="steps">
{steps}
  </ol>
</section>
'''
    css = '\n'.join(opt(s + '.css') for s in slugs)
    sections = '\n\n'.join(f'<!-- ============ {s} ============ -->\n' + opt(s + '.html').strip() for s in slugs)
    js = '\n'.join(f'/* ==== {s} ==== */\n' + opt(s + '.js').strip() for s in slugs)
    footer = ('<footer style="display:flex;flex-direction:column;gap:8px;font-size:13px;color:var(--muted)">\n'
              f'  <p>{cfg["footer"]}</p>\n</footer>')
    if 'class="formula tex"' in sections:
        sections = render_tex(sections)
        links += KATEX_CSS_LINK
        css += TEX_CSS
    head = links + '<style>' + style + '\n/* ---- section css ---- */\n' + css + '\n'
    body = ('\n\n<div class="wrap">\n\n' + header + '\n' + sections + '\n\n' + footer + '\n</div>\n\n<script>\n'
            + js + '\n' + COPY_JS + '\n</script>\n')
    return head, body


# Formulas: <div class="formula tex"> holds TeX, one formula per line. src/tex.js renders them with
# KaTeX at build time (npm install once); the page then needs only the KaTeX stylesheet, same version.
KATEX_VERSION = '0.16.9'
KATEX_CSS_LINK = (f'<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/{KATEX_VERSION}/katex.min.css" '
                  'crossorigin="anonymous" referrerpolicy="no-referrer">\n')
TEX_CSS = '''
/* ---- formulas (KaTeX, rendered at build time) ---- */
.formula.tex{font-family:inherit;font-size:inherit;background:none;border:0;padding:4px 0;white-space:normal;overflow-x:auto;overflow-y:hidden}
.formula.tex .katex-display{margin:.55em 0}
.formula.tex .katex{font-size:1.2em}
@media (max-width:560px){.formula.tex .katex{font-size:1em}}
'''


def render_tex(html):
    import subprocess
    r = subprocess.run(['node', os.path.join(SRC, 'tex.js')], input=html.encode('utf-8'),
                       capture_output=True, cwd=ROOT)
    if r.returncode != 0:
        sys.exit('tex.js failed:\n' + r.stderr.decode('utf-8', 'replace'))
    sys.stderr.write(r.stderr.decode('utf-8', 'replace'))
    out = r.stdout.decode('utf-8')
    have = len(re.findall(r'class="formula tex"', html))
    if len(re.findall(r'class="formula tex"', out)) != have:
        sys.exit('tex.js: formula block count changed')
    return out


def build(n):
    meta = LESSONS[n - 1]
    head, body = lesson_page(n)
    # preview copy without the course frame
    write(os.path.join(ROOT, 'build', f'lesson{n:02d}.html'), head + '</style>' + body)
    # course page
    head = head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
    crumbs = ['<a href="../../">← Zooinformatics course</a>']
    for m in LESSONS[:n - 1]:
        crumbs.append(f'<a href="../{m["slug"]}/">Lesson {m["number"]}</a>')
    crumbs.append(f'<span>Lesson {n}</span>')
    crumb = ('\n<nav class="crumb" aria-label="Course navigation">' + '<span>/</span>'.join(crumbs) + '</nav>\n')
    prev_l = LESSONS[n - 2] if n > 1 else None
    next_l = LESSONS[n] if n < len(LESSONS) else None
    nav = '<nav class="lesson-nav" aria-label="Previous and next lesson">'
    nav += (f'<a href="../{prev_l["slug"]}/">← Lesson {prev_l["number"]}: {prev_l["title"]}</a>' if prev_l
            else '<a href="../../">← Course home</a>')
    nav += (f'<a class="next" href="../{next_l["slug"]}/">Lesson {next_l["number"]}: {next_l["title"]} →</a>' if next_l
            else '<a class="next" href="../../">Course home →</a>')
    nav += '</nav>\n'
    body = body.replace('<div class="wrap">\n', '<div class="wrap">' + crumb, 1)
    k = body.index('</div>\n\n<script>')  # end of .wrap, just before the page script
    body = body[:k] + nav + body[k:]
    doc = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
           '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
           + head + FRAME_CSS + '</style>\n</head>\n<body>\n' + body.strip() + '\n</body>\n</html>\n')
    out = os.path.join(ROOT, 'lessons', meta['slug'], 'index.html')
    write(out, doc)
    print(f'lesson {n}: {os.path.relpath(out, ROOT)} ({len(doc):,} bytes)')


def basics_file(n, ext):
    return os.path.join(SRC, 'basics', f'{LESSONS[n - 1]["slug"]}.{ext}')


def build_basics(n):
    """The short first version of lesson n, nested at lessons/NN-slug/basics/. Source: src/basics/NN-slug.{html,js,css}."""
    if not os.path.exists(basics_file(n, 'html')):
        return
    meta = LESSONS[n - 1]
    base = read(STYLE_SOURCE)
    style = base[base.index('<style>') + 7:base.index('</style>')]
    links = base[:base.index('<style>')].replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
    links = re.sub(r'<title>.*?</title>', f'<title>{meta["title"]}: the basics</title>', links)
    css = read(basics_file(n, 'css')) if os.path.exists(basics_file(n, 'css')) else ''
    js = read(basics_file(n, 'js')) if os.path.exists(basics_file(n, 'js')) else ''
    crumb = ('<nav class="crumb" aria-label="Course navigation"><a href="../../../">← Zooinformatics course</a><span>/</span>'
             f'<a href="../">Lesson {n}</a><span>/</span><span>The basics</span></nav>')
    head = (f'<header style="display:flex;flex-direction:column;gap:12px">\n  <div class="eyebrow">Lesson {n} · the basics</div>\n'
            f'  <h1>{meta["title"]}: the basics</h1>\n'
            '  <p class="lede">The main ideas in a few short blocks, with things to try. The <a href="../">full lesson</a> has the details, commands and sources.</p>\n</header>')
    nav = (f'<nav class="lesson-nav" aria-label="Back to the lesson"><a href="../../../">← Course home</a>'
           f'<a class="next" href="../">Full lesson {n}: {meta["title"]} →</a></nav>')
    doc = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
           '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
           + links + '<style>' + style + '\n' + css + FRAME_CSS + '</style>\n</head>\n<body>\n<div class="wrap">\n' + crumb + '\n' + head + '\n'
           + read(basics_file(n, 'html')) + '\n' + nav + '\n</div>\n<script>\n' + js + '\n</script>\n</body>\n</html>\n')
    out = os.path.join(ROOT, 'lessons', meta['slug'], 'basics', 'index.html')
    write(out, doc)
    print(f'basics {n}: {os.path.relpath(out, ROOT)} ({len(doc):,} bytes)')


if __name__ == '__main__':
    todo = [int(a) for a in sys.argv[1:]] or [m['number'] for m in LESSONS]
    for n in todo:
        build(n)
        build_basics(n)
