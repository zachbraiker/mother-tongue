import json, pathlib, re, sys, unittest, hashlib, html
from html.parser import HTMLParser
from build import ROOT,DIST,DATA,validate,youtube_id,external,about_section,photo_delivery
from unittest.mock import patch
from import_markdown import parse,merge
class Links(HTMLParser):
 def __init__(self): super().__init__();self.links=[];self.anchors=[];self.h1=0;self.iframes=0
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='a' and 'href' in d:self.links.append(d['href']);self.anchors.append(d)
  if tag=='h1':self.h1+=1
  if tag=='iframe':self.iframes+=1
def page(path):
 p=Links();p.feed((DIST/path).read_text());return p
def fixture(n):return 'https://youtu.be/' + str(n).zfill(11)
class Test(unittest.TestCase):
 def test_counts(self):
  d=json.loads(DATA.read_text());self.assertEqual(validate(d),[]);self.assertEqual(len(d['poems']),33);self.assertEqual(len(d['photographs']),15);self.assertEqual(len(list(DIST.glob('poems/*/index.html'))),33)
 def test_index(self):
  p=page('poems/index.html');self.assertEqual(len([l for l in p.links if re.fullmatch(r'/poems/[0-9]{2}/',l)]),33)
 def test_detail(self):
  for i in range(1,34):
   path=f'poems/{i:02}/index.html';p=page(path);self.assertEqual(p.h1,1);self.assertIn('/poems/',p.links)
   if i<33:self.assertIn(f'/poems/{i+1:02}/',p.links)
   if not json.loads(DATA.read_text())['poems'][i-1]['youtube']:self.assertEqual(p.iframes,0)
 def test_internal_routes(self):
  for file in DIST.rglob('*.html'):
   p=Links();p.feed(file.read_text())
   for l in p.links:
    if l.startswith('/') and not l.startswith('//'):
     path, _, fragment=l.partition('#')
     dest=DIST/path.lstrip('/')
     if path.endswith('/'):dest=dest/'index.html'
     if fragment:self.assertIn('id="'+fragment+'"',dest.read_text())
     self.assertTrue(dest.exists(),f'{file}: {l}')
 def test_urls(self):
  for u in ['https://youtu.be/abcdefghijk','https://www.youtube.com/watch?v=abcdefghijk','https://youtube.com/shorts/abcdefghijk']:self.assertEqual(youtube_id(u),'abcdefghijk')
  for u in ['https://youtube.com.evil.test/watch?v=abcdefghijk','javascript:alert(1)','http://youtu.be/abcdefghijk','https://user@youtu.be/abcdefghijk']:self.assertEqual(youtube_id(u),'')
  self.assertFalse(external('javascript:alert(1)'))
 def test_import_numbered(self):
  data=json.loads(DATA.read_text());rows=parse('\n'.join(f'{i}. {fixture(i)}' for i in range(1,34)));self.assertEqual(len(rows),33);self.assertEqual(len(merge(data,rows)),33)
 def test_import_order(self):
  text='\n'.join(fixture(i) for i in range(1,34))
  with self.assertRaises(ValueError):parse(text)
  self.assertEqual(len(parse(text,True)),33)
 def test_import_fields(self):
  record=parse('### 01\n- Title: Test\n- YouTube URL: '+fixture(1)+'\n**Exact text:**\n```text\nfirst\n\n  second\n```\n');self.assertEqual(record['01']['text'],'first\n\n  second');self.assertEqual(record['01']['title'],'Test')
 def test_conflict(self):
  data=json.loads(DATA.read_text());merge(data,{'01':{'youtube':fixture(1)}})
  with self.assertRaises(ValueError):merge(data,{'01':{'youtube':fixture(2)}})
 def test_scroll_sections(self):
  home=(DIST/'index.html').read_text()
  self.assertEqual(home.count('data-journey-item'),14)
  self.assertNotIn('placeholder; link pending',home)
  self.assertIn('data-journey-prev',home);self.assertIn('data-journey-next',home)
  self.assertIn('href="#about-project"',home);self.assertIn('id="about-project"',home)
  for i in range(1,34):
   text=(DIST/f'poems/{i:02}/index.html').read_text()
   for anchor in ('poem-text','paired-song'):
    self.assertIn('href="#'+anchor+'"',text);self.assertIn('id="'+anchor+'"',text)
 def test_exhibition_gallery(self):
  home=(DIST/'index.html').read_text()
  gallery=(DIST/'photographs/index.html').read_text()
  for text in (home,gallery):
   self.assertEqual(len(set(re.findall(r'data-photo-id="([0-9]{2})"',text))),15)
   self.assertIn('id="photo-dialog"',text)
   self.assertIn('class="viewer-close"',text)
   self.assertIn('class="viewer-prev"',text)
   self.assertIn('class="viewer-next"',text)
  for i in range(1,34):
   text=(DIST/f'poems/{i:02}/index.html').read_text()
   for chapter in ('poem-text','paired-song'):
    self.assertIn('data-chapter="'+chapter+'"',text)
   if i>1:self.assertIn(f'href="/poems/{i-1:02}/" class="underlink">Previous poem',text)
 def test_about_exhibition(self):
  about=(DIST/'about/index.html').read_text()
  home=(DIST/'index.html').read_text()
  self.assertEqual(page('about/index.html').h1,1)
  self.assertIn('class="about-exhibition"',about)
  self.assertIn('portrait-color',about)
  self.assertNotIn('portrait-color',home)
  data=json.loads(DATA.read_text())['about']
  self.assertIn('Zachary Jourdan Braiker',about)
  self.assertIn('src="'+photo_delivery(data['portrait'])[0]+'"',about)
  self.assertTrue((DIST/'media/images/zach-epilogue.webp').is_file())
  self.assertNotIn('Biography sources:',about)
  self.assertNotIn('Biography pending.',about)
  self.assertIn('Color portrait of Zach placeholder',about_section({},True))
  self.assertNotIn('Biography pending.',about_section({},True))
  self.assertNotIn('Credit pending',about)
  with patch('build.asset_url',return_value='/media/zach.jpg'):
   populated=about_section({'portrait':'zach.jpg','portrait_alt':'Zach outdoors','note':'First paragraph.\n\nSecond <paragraph>.','credits':{'Photo':'Approved photographer'}},True)
  self.assertIn('src="/media/zach.jpg" alt="Zach outdoors"',populated)
  self.assertIn('First paragraph.\n\nSecond &lt;paragraph&gt;.',populated)
  self.assertIn('Approved photographer',populated)
  self.assertNotIn('pending',populated)
  self.assertIn('.about-portrait .portrait-color img{filter:none!important}',(DIST/'style.css').read_text())
  self.assertIn('About: confirm portrait permission',validate(json.loads(DATA.read_text()),strict=True))
  self.assertIn('About: approved note needed',validate(json.loads(DATA.read_text()),strict=True))
 def test_exact_manuscript(self):
  d=json.loads(DATA.read_text())
  raw=(ROOT/'content/source-brief.md').read_bytes()
  self.assertEqual(hashlib.sha256(raw).hexdigest(),d['source_sha256'])
  source=raw.decode('utf-8')
  rows=re.findall(r'^### (\d+)\. ([^\n]+)\n\n.*?^```text\n(.*?)\n```(?:\n|$)',source,re.M|re.S)
  self.assertEqual(len(rows),33)
  for (n,title,text),p in zip(rows,d['poems']):
   self.assertEqual(int(n),int(p['id']))
   self.assertEqual(title,p['title'])
   self.assertEqual(text,p['text'])
   rendered=(DIST/f'poems/{p["id"]}/index.html').read_text()
   parsed=re.search(r'<div class="poem-text[^"]*">(.*?)</div>',rendered,re.S)
   self.assertEqual(html.unescape(parsed.group(1)),text)
   self.assertIn('src="/media/'+p['drawing']+'"',rendered)
   self.assertNotIn('id="reading-video"',rendered)
   self.assertIn(html.escape(p['song']['url'] or p['song']['search_url'],quote=True),rendered)
   self.assertIn(html.escape(p['song']['title']),rendered)
   self.assertIn(html.escape(p['song']['artist']),rendered)
  self.assertEqual(sum(len(p['text'].splitlines()) for p in d['poems']),1032)
  self.assertEqual(len(d['scattered_lines']),16)
 def test_media_mapping(self):
  d=json.loads(DATA.read_text())
  home=(DIST/'index.html').read_text()
  self.assertEqual(len(d['readings']),3)
  self.assertEqual(sum(bool(r['featured']) for r in d['readings']),1)
  self.assertEqual(home.count('<iframe '),0)
  self.assertEqual(home.count('data-reel-src='),1)
  for r in d['readings']:
   self.assertIsNone(r['poem_id'])
   self.assertIn(html.escape(r['url'],quote=True),home)
  self.assertIn('https://www.instagram.com/reel/Dhf-WHbvo0V/embed/',home)
  self.assertEqual(sum(bool(youtube_id(p['song']['url'])) for p in d['poems']),31)
  self.assertEqual(sum('youtube.com/results?' in (p['song']['url'] or p['song']['search_url']) for p in d['poems']),2)
  self.assertEqual([p['after_poem'] for p in d['photographs'] if p['after_poem']],['02','06','25','31'])
  for p in d['photographs']:
   if not p['after_poem']:continue
   rendered=(DIST/f'poems/{p["after_poem"]}/index.html').read_text()
   self.assertIn('class="poem-interlude"',rendered)
   self.assertIn(photo_delivery(p['file'])[0],rendered)
  self.assertEqual(len(list((DIST/'media/drawings').glob('*.webp'))),33)
  self.assertEqual(len(list((DIST/'media/images').iterdir())),17)
  self.assertFalse((DIST/'reserve').exists())
 def test_mobile_navigation(self):
  home=(DIST/'index.html').read_text()
  self.assertIn('class="opening-primary">Read the poems',home)
  self.assertIn('href="#readings" class="opening-secondary"',home)
  self.assertIn('id="readings"',home)
  self.assertIn('class="section mobile-gallery"',home)
  self.assertIn('href="/poems/">Contents',home)
  contents=(DIST/'poems/index.html').read_text()
  self.assertIn('type="search"',contents)
  self.assertEqual(contents.count('data-poem-index='),33)
  self.assertIn('href="/poems/" aria-current="page">Contents',contents)
  for i in range(1,34):
   detail=(DIST/f'poems/{i:02}/index.html').read_text()
   self.assertIn(f'Poem {i} of 33',detail)
   self.assertIn('class="mobile-nav reader-nav"',detail)
   self.assertIn('button type="button" data-share>Share',detail)
   if i>1:self.assertIn(f'href="/poems/{i-1:02}/" rel="prev"',detail)
   else:self.assertIn('aria-disabled="true">Previous',detail)
   if i<33:self.assertIn(f'href="/poems/{i+1:02}/" rel="next"',detail)
   else:self.assertIn('href="/poems/">Finish',detail)
   if i in (12,16,29):self.assertIn('class="poem-text prose"',detail)
 def test_mobile_motion_regression(self):
  js=(DIST/'main.js').read_text()
  css=(DIST/'style.css').read_text()
  self.assertIn('const cinematic=()=>!reduce.matches;',js)
  self.assertIn('.motion-ready .home .hero-track{height:calc(141svh',css)
  self.assertIn('.motion-ready .home .intro-track{display:block!important',css)
  self.assertIn('.motion-ready .home .photo-journey{display:block!important',css)
  self.assertIn('.motion-ready .home .feature-photo{',css)
  self.assertIn('.motion-ready .home .hero.dark-stage',css)
  self.assertIn('.poem-top[class*="theme-"] h1{margin-left:0;margin-right:0;text-align:left}',css)
  self.assertIn('railWindow.scrollTo({left:journeyStops[index],behavior})',js)
  self.assertIn('prefers-reduced-motion',js)
  self.assertIn('mobile-nav', (DIST/'index.html').read_text())
 def test_mobile_external_links(self):
  d=json.loads(DATA.read_text())
  for p in d['poems']:
   dest=p['song']['url'] or p['song']['search_url']
   doc=page(f'poems/{p["id"]}/index.html')
   links=[a for a in doc.anchors if a['href']==dest]
   self.assertEqual(len(links),2,p['id'])
   self.assertEqual({a.get('class') for a in links},{'song-title-link','underlink small song-link'})
   for a in links:self.assertNotIn('target',a)
   label='Listen on YouTube' if youtube_id(p['song']['url']) else 'Find on YouTube'
   self.assertIn(label,(DIST/f'poems/{p["id"]}/index.html').read_text())
  home=page('index.html')
  for r in d['readings']:
   links=[a for a in home.anchors if a['href']==r['url']]
   self.assertEqual(len(links),1)
   self.assertNotIn('target',links[0])
  markup=(DIST/'index.html').read_text()
  self.assertLess(markup.index('Watch on Instagram'),markup.index('Play reading here'))
  for file in DIST.rglob('*.html'):
   parser=Links();parser.feed(file.read_text())
   for a in parser.anchors:
    if a['href'].startswith('https://'):self.assertNotIn('target',a)
 def test_photo_delivery(self):
  from PIL import Image
  from urllib.parse import unquote
  d=json.loads(DATA.read_text())
  files=[p['file'] for p in d['photographs']]+[d['about']['portrait']]
  for f in files:
   src,srcset,dims=photo_delivery(f)
   self.assertTrue(src.startswith('/media/display/'),f)
   self.assertTrue(dims)
   paths=[src]+[v.strip().split(' ')[0] for v in srcset.split(',') if v.strip()]
   for url in set(paths):
    path=DIST/unquote(url.lstrip('/'))
    self.assertTrue(path.is_file(),url)
    with Image.open(path) as im:
     self.assertEqual(im.format,'JPEG');self.assertLessEqual(max(im.size),1280);im.verify()
    self.assertLess(path.stat().st_size,400000)
  for page_name in ('index.html','photographs/index.html','about/index.html'):
   markup=(DIST/page_name).read_text()
   self.assertNotIn('loading="lazy"',markup)
   self.assertRegex(markup,r'/style.css\?v=[a-f0-9]{12}')
   self.assertRegex(markup,r'/main.js\?v=[a-f0-9]{12}')
  for p in d['poems']:
   markup=(DIST/f'poems/{p["id"]}/index.html').read_text()
   self.assertIn('loading="eager" decoding="auto"',markup)
 def test_brand_and_design_credit(self):
  from PIL import Image
  source=ROOT/'content/assets/brand/moons-mother-tongues.png'
  logo=DIST/'media/brand/moons-mother-tongues.png'
  self.assertEqual(logo.read_bytes(),source.read_bytes())
  with Image.open(logo) as im:self.assertEqual(im.size,(806,516));im.verify()
  for f in DIST.rglob('*.html'):
   text=f.read_text()
   self.assertIn('rel="icon" type="image/png" href="/media/brand/moons-mother-tongues.png"',text)
   self.assertIn('class="nav-logo"',text)
   self.assertIn('class="footer-logo"',text)
   self.assertIn('site designed by <a href="https://sabrinachandini.com/">Sabrina Bhattacharjya</a>',text)
  self.assertIn('class="hero-logo"',(DIST/'index.html').read_text())
 def test_original_photograph_presentation(self):
  css=(DIST/'style.css').read_text()
  frame=css.rsplit('.image-frame.supplied-image{',1)[1].split('}',1)[0]
  image=css.rsplit('.image-frame.supplied-image img{',1)[1].split('}',1)[0]
  viewer=css.rsplit('.viewer-image{',1)[1].split('}',1)[0]
  for rule in ('aspect-ratio:auto!important','height:auto!important','overflow:visible!important','clip-path:none!important'):
   self.assertIn(rule,frame)
  for rule in ('width:auto!important','height:auto!important','object-fit:contain!important','filter:none!important','max-width:min(100%,var(--photo-max-w,100%))'):
   self.assertIn(rule,image)
  self.assertIn('filter:none!important',viewer)
  self.assertIn('object-fit:contain!important',viewer)
 def test_about_personal_links(self):
  d=json.loads(DATA.read_text())
  about=page('about/index.html')
  self.assertEqual([link['url'] for link in d['about']['links']],['https://alifeofwonder.org/','https://www.linkedin.com/in/zachbraiker/'])
  for link in d['about']['links']:
   matches=[a for a in about.anchors if a['href']==link['url']]
   self.assertEqual(len(matches),1)
   self.assertNotIn('target',matches[0])
   self.assertEqual(matches[0]['class'],'about-external-link')
 def test_about_project_link_without_redundant_heading(self):
  markup=(DIST/'about/index.html').read_text()
  self.assertIn('<div class="about-project-note"><a href="/poems/" class="underlink">Explore the poems</a></div>',markup)
  rules=(DIST/'style.css').read_text()
  self.assertNotRegex(rules,r'\.about-project-note\{[^}]*border-top')
 def test_launch_gate(self):
  d=json.loads(DATA.read_text());self.assertGreater(len(validate(d,strict=True)),0)
if __name__=='__main__':unittest.main(verbosity=2)
