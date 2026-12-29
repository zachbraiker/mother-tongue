#!/usr/bin/env python3
"""Retarget the supplied static release without changing poem text or visual design."""
from pathlib import Path
from urllib.parse import urlsplit
import argparse, html, json, re
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
DIST=ROOT/'dist'
DATA=ROOT/'content/collection.json'
def valid_origin(value):
    p=urlsplit(value)
    if p.scheme!='https' or not p.hostname or p.username or p.password or p.port not in (None,443) or p.path not in ('','/') or p.query or p.fragment:
        raise ValueError('Supply the actual HTTPS origin only, such as https://your-domain.com')
    return 'https://'+p.hostname.lower()
def apply_site_metadata(dist, data):
    origin=valid_origin(data['site_origin'])
    index=bool(data.get('indexing_enabled',False))
    urls=[]
    for path in sorted(dist.rglob('*.html')):
        relative=path.relative_to(dist).as_posix()
        route='/' if relative=='index.html' else '/'+relative.removesuffix('index.html') if relative.endswith('/index.html') else '/'+relative
        page=path.read_text(encoding='utf-8')
        error=(relative=='404.html')
        # Update only share-card metadata. Never rewrite external song, reading, or credit links.
        page=re.sub(r'(<meta property="og:image" content=")[^"]*(/share/[^"]+)(")',lambda m:m.group(1)+html.escape(origin+m.group(2),quote=True)+m.group(3),page)
        page=re.sub(r'<link rel="canonical" href="[^"]*">','',page)
        page=re.sub(r'<meta name="robots" content="[^"]*">','<meta name="robots" content="'+('index,follow' if index and not error else 'noindex,nofollow')+'">',page)
        if not error:
            url=origin+route
            page=page.replace('</head>','<link rel="canonical" href="'+html.escape(url,quote=True)+'"></head>',1)
            urls.append(url)
        path.write_text(page,encoding='utf-8')
    sitemap=dist/'sitemap.xml'
    if index:
        root=ET.Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
        for url in urls:
            ET.SubElement(ET.SubElement(root,'url'),'loc').text=url
        ET.ElementTree(root).write(sitemap,encoding='utf-8',xml_declaration=True)
        (dist/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+origin+'/sitemap.xml\n',encoding='utf-8')
    else:
        sitemap.unlink(missing_ok=True)
        (dist/'robots.txt').write_text('User-agent: *\nDisallow: /\n',encoding='utf-8')
    print(f'Origin {origin}; {len(urls)} canonical pages; indexing '+('enabled' if index else 'disabled'))
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('origin',help='Actual HTTPS Vercel or custom-domain origin')
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--enable-indexing',action='store_true',help='Only after explicit release approval')
    group.add_argument('--disable-indexing',action='store_true')
    args=parser.parse_args()
    data=json.loads(DATA.read_text(encoding='utf-8'))
    data['site_origin']=valid_origin(args.origin)
    data['host_configured']=True
    if args.enable_indexing or args.disable_indexing:
        data['indexing_enabled']=args.enable_indexing
    else:
        data.setdefault('indexing_enabled',False)
    apply_site_metadata(DIST,data)
    DATA.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':
    main()
