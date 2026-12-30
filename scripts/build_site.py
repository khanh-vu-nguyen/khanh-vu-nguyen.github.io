#!/usr/bin/env python3
"""Build the published copy of the website.

The publish workflow runs:  python scripts/build_site.py site _site
It copies site/ to _site/ and prepares the CV there. Your files in site/ are
never changed.

CV: put your CV in site/ as cv.md, cv.pdf, or both (any letter case, e.g. CV.pdf).
  cv.md   becomes cv.html, a page in the site's style. A first heading such as
          "# Khanh Vu" is left out, because the page already shows your name.
          Each line keeps its own line, as written.
          The .md file itself is not published.
  cv.pdf  is published as it is. If cv.md also exists, the CV page links to it.
The empty CV link on the home page (href="") is pointed at cv.html, or else at
cv.pdf. A CV link you filled in yourself is left alone.

Email addresses in cv.md, written with @ or [at], are shown with [at] and made
clickable by script.js, the same way as on the home page.

The note to automated agents in the home page footer (<p class="bot-note">) is
repeated at the foot of the CV page, so it only needs editing in index.html.
"""
import html
import re
import shutil
import sys
from pathlib import Path

import markdown

# [text](mailto:user@domain), <user@domain>, user@domain or user[at]domain
EMAIL = re.compile(
    r'\[(?P<text>[^\]]*)\]\(mailto:(?P<mu>[^@\s()]+)@(?P<md>[^\s()]+)\)'
    r'|<(?P<au>[^@\s<>]+)@(?P<ad>[^\s<>]+)>'
    r'|(?P<bu>[A-Za-z0-9._%+-]+)(?:@|\[at\])(?P<bd>[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,})'
)
BARE_EMAIL = re.compile(r'([A-Za-z0-9._%+-]+)@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,})')

PAGE = '''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>$title</title>
  <meta name="description" content="Curriculum vitae of $title_name.">
$canonical  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main>
    <header>
      <h1><a href="./">$name</a></h1>
      <p class="role">Curriculum Vitae</p>
$pdf_link    </header>

    <article class="cv-body">
$body
    </article>

    <footer>
      <p id="updated"></p>
$bot_note    </footer>
  </main>
  <script src="script.js"></script>
</body>
</html>
'''


def email_link(m):
    """Turn one email match into a link that script.js makes clickable."""
    if m.group('mu') is not None:
        user, domain = m.group('mu'), m.group('md')
        text = m.group('text').strip()
        shown = BARE_EMAIL.sub(r'\1[at]\2', text) if text else '%s[at]%s' % (user, domain)
    else:
        user = m.group('au') or m.group('bu')
        domain = m.group('ad') or m.group('bd')
        shown = '%s[at]%s' % (user, domain)
    return '<a class="email" data-user="%s" data-domain="%s">%s</a>' % (
        html.escape(user), html.escape(domain), shown)


def build_cv_page(md_path, has_pdf, index):
    source = EMAIL.sub(email_link, md_path.read_text(encoding='utf-8'))
    # nl2br: each line written in cv.md shows as its own line on the page
    body = markdown.markdown(source, extensions=['extra', 'sane_lists', 'smarty', 'nl2br'])
    # The page header already shows the name, so drop a leading top heading
    body = re.sub(r'\A\s*<h1\b[^>]*>.*?</h1>\s*', '', body, count=1, flags=re.S)

    found = re.search(r'<h1>(.*?)</h1>', index, re.S)
    name = found.group(1).strip() if found and found.group(1).strip() else 'Curriculum Vitae'
    title_name = html.escape(re.sub(r'<[^>]+>', '', name), quote=True)
    found = re.search(r'<link rel="canonical" href="([^"]+)">', index)
    canonical = ('  <link rel="canonical" href="%scv.html">\n' % found.group(1)) if found else ''
    pdf_link = '      <nav><a href="cv.pdf">PDF</a></nav>\n' if has_pdf else ''
    # Repeat the home page's note to automated agents, unless it is removed or commented out
    found = re.search(r'<p\b[^>]*\bclass="bot-note"[^>]*>.*?</p>',
                      re.sub(r'<!--.*?-->', '', index, flags=re.S), re.S)
    bot_note = ('      %s\n' % found.group(0)) if found else ''

    page = PAGE
    for key, value in (('$title_name', title_name), ('$title', title_name + ', CV'),
                       ('$canonical', canonical), ('$pdf_link', pdf_link),
                       ('$bot_note', bot_note), ('$name', name), ('$body', body)):
        page = page.replace(key, value)
    return page


def cv_file(out, name):
    """Find name in out/ in any letter case (CV.pdf, Cv.md) and publish it as name."""
    exact = out / name
    if exact.exists():
        return exact
    for path in sorted(out.iterdir()):
        if path.is_file() and path.name.lower() == name:
            path.rename(exact)
            return exact
    return None


def main(src, out):
    src, out = Path(src), Path(out)
    if out.exists():
        sys.exit('Refusing to overwrite %s: remove it first.' % out)
    shutil.copytree(src, out)

    index_path = out / 'index.html'
    index = index_path.read_text(encoding='utf-8')
    md_path, pdf_path = cv_file(out, 'cv.md'), cv_file(out, 'cv.pdf')

    if md_path:
        (out / 'cv.html').write_text(build_cv_page(md_path, bool(pdf_path), index), encoding='utf-8')
        md_path.unlink()  # publish the page, not the raw Markdown
        target = 'cv.html'
        print('CV: built cv.html from cv.md' + (', with a link to cv.pdf' if pdf_path else ''))
    elif pdf_path:
        target = 'cv.pdf'
        print('CV: using cv.pdf')
    else:
        target = None
        print('CV: no cv.md or cv.pdf in site/, so the CV link stays hidden')

    if target:
        index, count = re.subn(r'<a href="">CV</a>', '<a href="%s">CV</a>' % target, index)
        if count:
            index_path.write_text(index, encoding='utf-8')
            print('CV: home page CV link points to ' + target)
        else:
            print('CV: home page CV link was already filled in, left as it is')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('Usage: build_site.py SOURCE_DIR OUTPUT_DIR')
    main(sys.argv[1], sys.argv[2])
