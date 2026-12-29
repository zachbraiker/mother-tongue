#!/usr/bin/env python3
"""Search and share metadata only. Run after build.py and configure_site.py.

Rewrites <title>, description, og/twitter tags and JSON-LD in dist/*.html.
Never touches poem text, images, links or layout. Safe to run repeatedly.
"""
from pathlib import Path
import html, json, re

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
DATA = json.loads((ROOT / 'content/collection.json').read_text(encoding='utf-8'))
ORIGIN = DATA['site_origin'].rstrip('/')
AUTHOR = DATA['author']
BOOK = DATA['title']
INSTAGRAM = 'https://www.instagram.com/zachbraiker/'
SAME_AS = [INSTAGRAM] + [l['url'] for l in DATA.get('about', {}).get('links', []) if l.get('url')]
PERSON = {'@type': 'Person', 'name': AUTHOR, 'url': ORIGIN + '/about/', 'sameAs': SAME_AS}
SEP = ' \u2014 '  # the separator the site already uses in its titles


def opening(text, limit=110):
    """The poem's own first lines, joined, cut at a line boundary."""
    out = ''
    for line in (l.strip() for l in text.splitlines()):
        if not line:
            continue
        nxt = (out + ' / ' + line) if out else line
        if len(nxt) > limit and out:
            break
        out = nxt
        if len(out) >= limit:
            break
    return out


def set_meta(page, title, desc, ld, og_type):
    t, d = html.escape(title, quote=True), html.escape(desc, quote=True)
    page = re.sub(r'<title>.*?</title>', lambda m: '<title>' + t + '</title>', page, count=1, flags=re.S)
    page = re.sub(r'<meta name="description" content="[^"]*">', lambda m: '<meta name="description" content="' + d + '">', page, count=1)
    page = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: '<meta property="og:title" content="' + t + '">', page, count=1)
    page = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: '<meta property="og:description" content="' + d + '">', page, count=1)
    page = re.sub(r'<meta property="og:type" content="[^"]*">', lambda m: '<meta property="og:type" content="' + og_type + '">', page, count=1)
    # remove anything this script added on an earlier run, then add it fresh
    page = re.sub(r'<!--seo-->.*?<!--/seo-->', '', page, flags=re.S)
    extra = ('<!--seo--><meta property="og:site_name" content="' + html.escape(BOOK, quote=True) + '">'
             '<meta name="author" content="' + html.escape(AUTHOR, quote=True) + '">'
             '<meta name="twitter:card" content="summary_large_image">'
             '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script><!--/seo-->')
    return page.replace('</head>', extra + '</head>', 1)


def main():
    book = {'@type': 'Book', 'name': BOOK, 'url': ORIGIN + '/', 'author': PERSON, 'genre': 'Poetry', 'inLanguage': 'en'}
    pages = {
        'index.html': (BOOK + SEP + 'poems by ' + AUTHOR,
                       f'{len(DATA["poems"])} poems by {AUTHOR}, read aloud, with the full text, a paired song and artwork.',
                       {'@context': 'https://schema.org', '@graph': [
                           {'@type': 'WebSite', 'name': BOOK, 'url': ORIGIN + '/', 'author': PERSON}, book]}, 'website'),
        'poems/index.html': ('the poems' + SEP + BOOK + ' by ' + AUTHOR,
                             f'All {len(DATA["poems"])} poems in {BOOK} by {AUTHOR}.',
                             {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'the poems', 'url': ORIGIN + '/poems/', 'isPartOf': book}, 'website'),
        'photographs/index.html': ('photographs' + SEP + BOOK + ' by ' + AUTHOR,
                                   f'Photographs and paintings from {BOOK}, a poetry collection by {AUTHOR}.',
                                   {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'photographs', 'url': ORIGIN + '/photographs/', 'isPartOf': book}, 'website'),
        'about/index.html': ('about ' + AUTHOR + SEP + BOOK,
                             f'About {AUTHOR}, poet and author of {BOOK}.',
                             {'@context': 'https://schema.org', '@type': 'ProfilePage', 'url': ORIGIN + '/about/', 'mainEntity': PERSON}, 'profile'),
    }
    for p in DATA['poems']:
        url = f'{ORIGIN}/poems/{p["id"]}/'
        first = opening(p.get('text') or '')
        first = first.rstrip(' ,;:/—-')
        desc = (first + (' ' if first[-1:] in '.!?' else '. ') if first else '') + f'A poem by {AUTHOR}, from {BOOK}.'
        ld = {'@context': 'https://schema.org', '@type': 'CreativeWork', 'name': p['title'], 'genre': 'Poetry',
              'url': url, 'author': PERSON, 'isPartOf': book, 'inLanguage': 'en',
              'image': f'{ORIGIN}/share/{p["id"]}.png'}
        pages[f'poems/{p["id"]}/index.html'] = (p['title'] + SEP + 'a poem by ' + AUTHOR, desc, ld, 'article')
    done = 0
    for rel, (title, desc, ld, og_type) in pages.items():
        path = DIST / rel
        if not path.exists():
            print('skipped (missing):', rel)
            continue
        path.write_text(set_meta(path.read_text(encoding='utf-8'), title, desc, ld, og_type), encoding='utf-8')
        done += 1
    print(f'Updated search metadata on {done} pages')


if __name__ == '__main__':
    main()
