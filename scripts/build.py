#!/usr/bin/env python3
import argparse, hashlib, html, json, pathlib, re, shutil, sys
from PIL import Image, ImageDraw, ImageFont
from urllib.parse import urlsplit, parse_qs, quote

ROOT=pathlib.Path(__file__).resolve().parents[1]
DIST=ROOT/'dist'
CONTENT=ROOT/'content'
DATA=CONTENT/'collection.json'
TITLE='moons & mother tongues'
AUTHOR='Zachary Jourdan Braiker'
LOGO='/media/brand/moons-mother-tongues.png'
def logo(cls):
    return f'<img class="{cls}" src="{LOGO}" width="806" height="516" alt="" decoding="async">'
def esc(s): return html.escape(str(s),quote=True)
def youtube_id(url):
    if not url: return ''
    try:
        p=urlsplit(url.strip()); host=(p.hostname or '').lower()
        if p.scheme!='https' or p.username or p.password or p.port not in (None,443): return ''
        if host=='youtu.be': v=p.path.strip('/').split('/')[0]
        elif host in ['youtube.com','www.youtube.com','m.youtube.com','www.youtube-nocookie.com','youtube-nocookie.com']:
            seg=p.path.strip('/').split('/')
            v=parse_qs(p.query).get('v',[''])[0] if p.path=='/watch' else seg[1] if len(seg)==2 and seg[0] in ('embed','shorts','live') else ''
        else: return ''
        return v if re.fullmatch(r'[A-Za-z0-9_-]{11}',v or '') else ''
    except (ValueError,AttributeError): return ''
def external(url):
    if not url: return False
    try:
        p=urlsplit(url)
        return p.scheme=='https' and bool(p.hostname) and not p.username and not p.password
    except ValueError: return False
def asset_file(file):
    if not file: return None
    p=(CONTENT/'assets'/file).resolve()
    if not (CONTENT/'assets').resolve() in p.parents or not p.is_file() or p.suffix.lower() not in ('.jpg','.jpeg','.png','.webp','.avif','.gif'): raise ValueError('Missing or unsupported asset: '+str(file))
    return p
def asset_url(file):
    asset_file(file)
    return '/media/'+quote(file,safe='/')
def photo_delivery(file):
    """Content-addressed, broadly compatible display assets; keep the supplied original."""
    original=asset_url(file)
    source=CONTENT/'assets'/file
    if not source.is_file():
        return original, '', ''
    digest=hashlib.sha256(source.read_bytes()).hexdigest()[:10]
    base='display/'+source.stem+'-'+digest
    large=base+'-1280.jpg'
    small=base+'-640.jpg'
    if not all((CONTENT/'assets'/f).is_file() for f in (large,small)):
        return original, '', ''
    with Image.open(CONTENT/'assets'/large) as image:
        w,h=image.size
    with Image.open(CONTENT/'assets'/small) as image:
        sw=image.width
    src=asset_url(large)
    srcset=f'{asset_url(small)} {sw}w, {src} {w}w' if sw<w else ''
    dimensions=f' width="{w}" height="{h}"'
    return src,srcset,dimensions

def versioned_static(file):
    return '/'+file+'?v='+hashlib.sha256((ROOT/'src'/file).read_bytes()).hexdigest()[:12]

def validate(d, strict=False):
    errors=[]
    if d.get('title')!=TITLE: errors.append('Unexpected project title')
    poems=d.get('poems',[]);photos=d.get('photographs',[])
    if [p.get('id') for p in poems]!=[f'{i:02}' for i in range(1,34)]: errors.append('Poems must be ordered 01–33')
    if not photos or [p.get('id') for p in photos]!=[f'{i:02}' for i in range(1,len(photos)+1)]: errors.append('Images must have consecutive IDs')
    seen={}
    for p in poems:
        k='Poem '+p['id']
        if p.get('youtube'):
            vid=youtube_id(p['youtube'])
            if not vid: errors.append(k+': invalid YouTube URL')
            elif vid in seen: errors.append(k+': duplicate video with '+seen[vid])
            else: seen[vid]=k
        song=p.get('song',{})
        if song.get('url') and not external(song['url']): errors.append(k+': invalid song link')
        if strict:
            for field in ('title','text','poet'):
                if not p.get(field,'').strip(): errors.append(k+': missing '+field)
            for field in ('title','artist','url'):
                if not song.get(field,'').strip(): errors.append(k+': missing song '+field)
        if strict and not (p.get('youtube') or p.get('instagram')): errors.append(k+': reading not assigned')
        if strict and not song.get('approved'): errors.append(k+': song not approved')
        if p.get('drawing'):
            try: asset_file(p['drawing'])
            except ValueError as e: errors.append(k+': '+str(e))
        if p.get('thumbnail'):
            try: asset_file(p['thumbnail'])
            except ValueError as e: errors.append(k+': '+str(e))
    for photo in photos:
        k='Photograph '+photo['id']
        if photo.get('file'):
            try: asset_file(photo['file'])
            except ValueError as e: errors.append(k+': '+str(e))
            if not photo.get('alt','').strip(): errors.append(k+': describe original photograph')
        elif strict: errors.append(k+': missing file')
        if strict and not photo.get('reuse_confirmed'): errors.append(k+': confirm reuse and credit')
    about=d.get('about',{})
    if about.get('portrait'):
        try: asset_file(about['portrait'])
        except ValueError as e: errors.append(str(e))
        if not about.get('portrait_alt','').strip(): errors.append('About: portrait alt text needed')
    elif strict: errors.append('About: approved color portrait needed')
    if about.get('portrait_source') and not external(about['portrait_source'].get('url','')): errors.append('About: invalid portrait source URL')
    for link in about.get('links',[]):
        if not external(link.get('url','')) or not link.get('label','').strip() or not link.get('name','').strip(): errors.append('About: invalid personal link')
    for source in about.get('bio_sources',[]):
        if not external(source.get('url','')) or not source.get('label','').strip(): errors.append('About: invalid biography source')
    if strict and (not about.get('note','').strip() or about.get('note_reviewed') is False): errors.append('About: approved note needed')
    if strict and about.get('portrait_reuse_confirmed') is not True: errors.append('About: confirm portrait permission')
    if strict and not about.get('credits'): errors.append('About: approved credits needed')
    if strict and not about.get('instagram_url'): errors.append('About: confirm Instagram profile URL')
    if strict and any(not r.get('poem_id') for r in d.get('readings',[])): errors.append('Readings: match three supplied reels to poems')
    return errors
def route(id): return '/poems/'+id+'/'
def nav():
    return f'''<header class="site-nav"><a href="/" class="site-brand" aria-label="moons &amp; mother tongues home">{logo("nav-logo")}<span>moons &amp; mother tongues</span></a><button id="menu" type="button" aria-expanded="false" aria-controls="menu-panel" aria-label="Open navigation"><span></span><span></span></button></header><nav id="menu-panel" class="menu-panel" aria-label="Site navigation" hidden><a href="/">home.</a><a href="/poems/">poems.</a><a href="/#readings">readings.</a><a href="/photographs/">photographs.</a><a href="/about/">about.</a></nav>'''
def footer():
    return f'''<footer class="footer"><a class="footer-title" href="/" aria-label="moons &amp; mother tongues home">{logo("footer-logo")}<span>moons &amp;</span><span>mother tongues</span></a><nav aria-label="Footer"><a href="/poems/">poems.</a><a href="/photographs/">photographs.</a><a href="/about/">about.</a></nav><div class="fine"><span>moons &amp; mother tongues</span><a href="/">Return to opening</a></div><p class="design-credit">site designed by <a href="https://sabrinachandini.com/">Sabrina Bhattacharjya</a></p></footer>'''
def mobile_nav(page=None, previous=None, following=None):
    if page=='poem':
        prev=f'<a href="{route(previous)}" rel="prev">Previous</a>' if previous else '<span aria-disabled="true">Previous</span>'
        next=f'<a href="{route(following)}" rel="next">Next</a>' if following else '<a href="/poems/">Finish</a>'
        return f'<nav class="mobile-nav reader-nav" aria-label="Reader navigation"><a href="/poems/">Contents</a>{prev}{next}<button type="button" data-share>Share</button></nav>'
    links=[('home','/','Home'),('contents','/poems/','Contents'),('photos','/photographs/','Photos'),('about','/about/','About')]
    return '<nav class="mobile-nav" aria-label="Site sections">'+''.join('<a href="'+url+'"'+(' aria-current="page"' if page==key else '')+'>'+label+'</a>' for key,url,label in links)+'</nav>'
def doc(title, body, desc, home=False, share_image="", page=None, previous=None, following=None):
    og_image=f'<meta property="og:image" content="{esc(share_image)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">' if share_image else ""
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="robots" content="noindex,nofollow"><title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website">{og_image}<meta name="theme-color" content="#ffffff"><link rel="icon" type="image/png" href="{LOGO}"><link rel="apple-touch-icon" href="{LOGO}"><link rel="stylesheet" href="{versioned_static('style.css')}"><script src="{versioned_static('main.js')}" defer></script><script defer src="/_vercel/insights/script.js"></script></head><body class="{'home' if home else ('reader-page' if page=='poem' else 'inner-page')}"><div class="scroll-progress" aria-hidden="true"><span></span></div><a class="skip" href="{'#collection' if home else '#main'}">Skip to {'collection' if home else 'content'}</a>{nav()}<main id="main">{body}</main>{footer()}{mobile_nav(page or ('home' if home else None),previous,following)}<p class="share-status" role="status" hidden></p><dialog class="photo-dialog" id="photo-dialog" aria-label="Photograph viewer"><div class="viewer-top"><span class="viewer-position" aria-live="off"></span><button type="button" class="viewer-close" aria-label="Close photograph viewer">Close</button></div><div class="viewer-stage"><img class="viewer-image" alt="" hidden><div class="viewer-placeholder" hidden><span>Photograph pending</span></div></div><div class="viewer-bottom"><button type="button" class="viewer-prev">Previous</button><p class="viewer-caption"></p><button type="button" class="viewer-next">Next</button></div></dialog></body></html>'''
def photo_frame(photo, label=None, extra=''):
    label=label or 'Photograph '+photo.get('id','')
    file=photo.get('file','')
    if file:
        positions={'center','top','bottom','left','right'}
        pos=photo.get('position','center')
        pos=pos if pos in positions else 'center'
        src,srcset,dimensions=photo_delivery(file)
        responsive=f' srcset="{esc(srcset)}" sizes="(max-width:700px) 100vw, 65vw"' if srcset else ''
        maxsize=''
        if dimensions:
            w,h=re.findall(r'="(\d+)"',dimensions)
            maxsize=f';--photo-max-w:{w}px;--photo-max-h:{h}px'
        return f'<div class="image-frame supplied-image {esc(extra)}"><img src="{esc(src)}" alt="{esc(photo.get("alt",""))}"{responsive}{dimensions} loading="eager" decoding="auto" style="object-position:{pos}{maxsize}"></div>'
    return f'<div class="image-frame placeholder {esc(extra)}" role="img" aria-label="{esc(label)} placeholder"><span>{esc(label)} · pending</span></div>'
def photo_figure(photo):
    frame=photo_frame(photo)
    cap=photo.get('caption','')
    photo_id=photo.get('id','')
    src=photo_delivery(photo['file'])[0] if photo.get('file') else ''
    data=f'data-photo-id="{esc(photo_id)}" data-photo-src="{esc(src)}" data-photo-alt="{esc(photo.get("alt",""))}" data-photo-caption="{esc(cap)}"'
    if src:
        frame=f'<a href="{esc(src)}" class="photo-link" {data} aria-label="View photograph {esc(photo_id)}">{frame}<span class="photo-open" aria-hidden="true">View</span></a>'
    else:
        frame=frame.replace("<div ", "<span ", 1).replace("</div>", "</span>", 1)
        frame=f'<button type="button" class="photo-preview" {data} aria-label="Preview photograph {esc(photo_id)} placeholder" disabled>{frame}<span class="photo-open" aria-hidden="true">View</span></button>'
    return f'<figure>{frame}'+(f'<figcaption class="caption">{esc(cap)}</figcaption>' if cap else '')+'</figure>' 
def index(poems,page=False):
    tag='h1' if page else 'h2'
    rows=[]
    for p in poems:
        title=p.get('title') or 'Title pending'
        rows.append(f'<a href="{route(p["id"])}" id="{esc(p.get("address","").lstrip("#"))}" class="index-item{"" if p.get("title") else " pending"}" data-poem-index="{esc(p["id"])}" aria-label="{esc("Poem "+p["id"]+": "+title)}"><span class="n">{esc(p["id"])}</span><strong>{esc(title)}</strong></a>')
    finder='<div class="poem-finder" hidden><label for="poem-search">Find a poem</label><div class="search-box"><input id="poem-search" type="search" placeholder="Title or poem number" autocomplete="off"><button type="button" id="clear-search" hidden>Clear</button></div><p class="search-count" role="status">33 poems</p></div>' if page else ''
    more='<a href="/photographs/" class="underlink index-photos">The photographs</a>' if page else '<a href="/poems/" class="underlink index-all">View all 33 poems</a><a href="/photographs/" class="underlink index-photos">The photographs</a>'
    return f'<section class="section index-section{" page-index" if page else " home-index"}" id="collection" data-editorial><div class="index-header"><{tag}>the poems.</{tag}><p class="small">33 poems</p></div>{finder}<div class="index-list">{"".join(rows)}</div>{more}</section>'
def photos_section(photos,full):
    return f'<section class="section {"essay-page" if full else ""}" data-editorial><div class="essay-heading"><{"h1" if full else "h2"} class="essay-title">photographs.</{"h1" if full else "h2"}><p class="small">{len(photos)} images</p></div><div class="essay-grid">{"".join(photo_figure(p) for p in (photos if full else photos[1:4]))}</div>{"" if full else "<div class=\"essay-end\"><a class=\"underlink\" href=\"/photographs/\">View the photographic essay</a></div>"}</section>'
def about_section(about, full):
    photo={'file':about.get('portrait',''),'alt':about.get('portrait_alt',''),'position':about.get('portrait_position','center')}
    name=about.get('name') or 'Zach'
    note=about.get('note','')
    credits=about.get('credits',{})
    portrait_source=about.get('portrait_source',{})
    bio_sources=about.get('bio_sources',[])
    if not full:
        return f'<section class="section about-grid" id="about-project" data-editorial>{photo_frame(photo,"Zach’s portrait","portrait")}<div><h2 class="about-title">about.</h2><p class="about-teaser">{esc(name)}</p><a href="/about/" class="underlink about-link">About the project</a></div></section>'
    credits_html=''
    if credits:
        credits_html='<section class="about-credits" aria-label="Credits"><h2>credits.</h2><dl class="credits">'+''.join(f'<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k,v in credits.items())+'</dl></section>'
    note_html=f'<div class="about-body">{esc(note)}</div>' if note else ""
    portrait=photo_frame(photo,"Color portrait of Zach","portrait portrait-color")
    portrait_credit=f'<figcaption class="portrait-credit">Portrait via <a href="{esc(portrait_source["url"])}">{esc(portrait_source["label"])}</a></figcaption>' if photo['file'] and portrait_source else ''
    source_links=' · '.join(f'<a href="{esc(source["url"])}">{esc(source["label"])}</a>' for source in bio_sources)
    sources=f'<p class="bio-sources">Biography sources: {source_links}</p>' if source_links else ''
    personal_links=''.join(f'<a href="{esc(link["url"])}" class="about-external-link"><span>{esc(link["label"])}</span><strong>{esc(link["name"])}</strong></a>' for link in about.get('links',[]))
    personal_links=f'<nav class="about-external" aria-label="Zach’s writing and work">{personal_links}</nav>' if personal_links else ''
    return f'''<section class="about-exhibition" id="about-project" aria-labelledby="about-heading">
        <header class="about-masthead"><h1 id="about-heading">about.</h1></header>
        <figure class="about-portrait" data-editorial>{portrait}{portrait_credit}</figure>
        <div class="about-intro"><h2 class="about-name">{esc(name)}</h2>{note_html}{sources}{personal_links}</div>
        <div class="about-project-note"><a href="/poems/" class="underlink">Explore the poems</a></div>
        {credits_html}
    </section>'''
def photo_journey(photos):
    frames=''.join(f'<div class="journey-card" data-journey-item>{photo_figure(p)}</div>' for p in photos[1:])
    return f'''<section class="photo-journey" id="photography" aria-label="Photographic essay"><div class="journey-sticky"><div class="journey-header"><h2>photographs.</h2><a class="underlink" href="/photographs/">View all {len(photos)}</a></div><div class="journey-window" tabindex="0" aria-label="Photographs, swipe or use Previous and Next"><div class="journey-rail">{frames}</div></div><div class="journey-controls" hidden><div class="journey-meter" aria-hidden="true"><span></span></div><div class="journey-buttons"><button data-journey-prev type="button">Previous</button><button data-journey-next type="button">Next</button></div><output class="journey-position" aria-live="off"></output><a class="journey-skip" href="#about-project">Skip photographs</a></div></div></section>'''
def mobile_gallery(photos):
    return f'<section class="section mobile-gallery" aria-labelledby="mobile-gallery-title"><h2 id="mobile-gallery-title">photographs.</h2><div class="mobile-gallery-grid">{"".join(photo_figure(p) for p in photos)}</div><a href="/photographs/" class="underlink">View the photographs</a></section>'
def introduction(d):
    text=d.get('introduction','').strip()
    if not text: return ''
    paragraphs=''.join(f'<p>{esc(x.strip())}</p>' for x in text.split('\n\n') if x.strip())
    return f'<section class="section collection-note" id="introduction" aria-labelledby="introduction-heading"><h2 id="introduction-heading">the collection.</h2><div class="collection-note-body">{paragraphs}<p class="collection-note-sign">{esc(d["author"])}</p><a class="underlink" href="/poems/01/">Begin with the first poem</a></div></section>'
def home(d):
    return f'''<section class="hero-track"><div class="hero">{logo("hero-logo")}<h1 aria-label="moons &amp; mother tongues"><span class="mother">moons &amp;</span><span class="tongue">mother tongues</span></h1><div class="mobile-opening"><p class="opening-author">{esc(d["author"])}</p><div class="opening-actions"><a href="/poems/" class="opening-primary">Read the poems</a><a href="#readings" class="opening-secondary">Watch readings</a></div></div><a class="hero-begin" href="/poems/01/">Begin reading</a><a class="down" href="#reveal"><span>Discover the collection</span></a></div></section><section class="intro-track" id="reveal"><div class="section black-scene"><div class="scene-cut" aria-hidden="true"></div><div class="count" aria-hidden="true">33.</div><div class="scene-copy"><h2>poems.</h2><p><span>Readings.</span> <span>Words.</span> <span>Music.</span></p><div class="rule" aria-hidden="true"></div></div></div></section>{introduction(d)}<section class="section feature-photo" data-editorial><div class="feature-typography"><h2><a href="#collection">the<br>poems.</a></h2><a class="underlink" href="#collection">Explore the collection</a></div>{photo_figure(d["photographs"][0])}</section>{featured_reading(d)}{index(d["poems"])}{photo_journey(d["photographs"])}{mobile_gallery(d["photographs"])}{about_section(d["about"],False)}'''
def instagram_id(url):
    match=re.fullmatch(r'/reel/([A-Za-z0-9_-]+)/?',urlsplit(url).path)
    return match.group(1) if urlsplit(url).hostname in ('www.instagram.com','instagram.com') and match else ''
def reel_embed(url):
    code=instagram_id(url)
    return f'<div class="reel-frame"><p class="video-fallback reel-direct"><a class="underlink" href="{esc(url)}">Watch on Instagram</a></p><div class="reel-stage"><button class="reel-play" type="button" data-reel-src="https://www.instagram.com/reel/{esc(code)}/embed/" hidden>Play reading here</button></div></div>' if code else ''
def featured_reading(d):
    readings=d.get('readings',[])
    featured=next((r for r in readings if r.get('featured')),None)
    if not featured: return ''
    others=''.join(f'<a class="underlink" href="{esc(r["url"])}">Reading {i+1} on Instagram</a>' for i,r in enumerate(readings) if not r.get('featured'))
    return f'<section class="section featured-reading" id="readings" data-editorial><div class="readings-heading"><h2>readings.</h2><p class="small">{esc(d["author"])}</p></div>{reel_embed(featured["url"])}<div class="other-readings">{others}</div></section>'
def video(p,next=False):
    vid=youtube_id(p.get('youtube',''))
    title=p.get('title') or 'Poem reading'
    thumb=p.get('thumbnail')
    if thumb:
        base=f'<img class="thumbnail" src="{esc(asset_url(thumb))}" alt="" loading="lazy">'
    else:
        base='<div class="video-placeholder"><span class="video-icon" aria-hidden="true"></span><span class="video-status">Reading video · '+('preview' if vid else 'pending')+'</span></div>'
    if vid and not next:
        return f'<div class="video-wrap">{base}<button class="load-video" type="button" data-video-id="{esc(vid)}" data-title="{esc(title)}" aria-label="{esc("Play "+title)}"><span class="video-icon" aria-hidden="true"></span></button></div><p class="video-fallback"><a class="underlink" href="https://www.youtube.com/watch?v={esc(vid)}">Watch on YouTube</a></p>'
    return f'<div class="video-wrap" role="img" aria-label="{esc("Reading video preview" if vid else "Generic reading video thumbnail; link pending")}">{base}</div>'
def poem_page(p,next_p,previous_p=None,after_photo=None):
    title=p.get('title') or 'Title pending.'
    text=p.get('text','')
    attribution=' · '.join(filter(None,[p.get('poet'),('Read by '+p['reader']) if p.get('reader') else '']))
    song=p.get('song',{})
    song_title=song.get('title') or 'Track title pending'
    song_artist=song.get('artist') or 'Artist and link pending'
    song_url=song.get('url') or song.get('search_url','')
    song_label='Listen on YouTube' if youtube_id(song.get('url','')) else 'Find on YouTube'
    song_link=f'<a class="underlink small song-link" href="{esc(song_url)}">{song_label}</a>' if song_url else ''
    track_title=f'<a class="song-title-link" href="{esc(song_url)}">{esc(song_title)}</a>' if song_url else esc(song_title)
    has_reading=bool(p.get('youtube') or p.get('instagram'))
    reading_html=('<div id="reading-video">'+(reel_embed(p['instagram']) if p.get('instagram') else video(p))+'</div>') if has_reading else ''
    watch='<a href="#reading-video" data-chapter="reading-video">Watch</a>' if has_reading else ''
    drawing=f'<figure class="poem-drawing"><img src="{esc(asset_url(p["drawing"]))}" alt="Illustration from the book for {esc(title)}" loading="eager" decoding="auto"></figure>' if p.get('drawing') else ''
    interlude=f'<section class="poem-interlude">{photo_figure(after_photo)}</section>' if after_photo else ''
    next_video=f'<a href="{route(next_p["id"])}" aria-label="Open next poem">{video(next_p,True)}</a>' if next_p and next_p.get('youtube') else ''
    next_html=f'<section class="next" data-editorial><div><p class="small">Next poem</p><h2><a href="{route(next_p["id"])}">{esc(next_p.get("title") or "Title pending.")}</a></h2><a class="underlink" href="{route(next_p["id"])}">Read the next poem</a></div>{next_video}</section>' if next_p else '<section class="next"><div><h2><a href="/poems/">the collection.</a></h2><a class="underlink" href="/poems/">Return to the poems</a></div></section>'
    previous_link=f'<a href="{route(previous_p["id"])}" class="underlink">Previous poem</a>' if previous_p else '<span></span>'
    return f'<header class="poem-top theme-{int(p["id"])}" data-editorial><p class="poem-location">Poem {int(p["id"])} of 33</p><div class="opening-mark" aria-hidden="true"></div><h1>{esc(title)}</h1></header>{reading_html}<nav class="poem-jump" aria-label="Poem sections">{watch}<a href="#poem-text" data-chapter="poem-text">Read</a><a href="#paired-song" data-chapter="paired-song">Paired song</a><a href="/poems/" class="chapter-index">Contents</a><button type="button" data-share class="desktop-share">Share</button></nav><article id="poem-text" class="reading" aria-label="Poem text"><div class="poem-text{" prose" if p.get("prose") else ""}{"" if text else " pending"}">{esc(text or "The poem text is pending.")}</div>{f"<p class=\"attribution\">{esc(attribution)}</p>" if attribution else ""}{drawing}<section id="paired-song" class="track" aria-label="Paired song"><div class="disc" aria-hidden="true"></div><div><p class="meta">Paired song</p><h3>{track_title}</h3><p class="small muted">{esc(song_artist)}</p>{song_link}</div></section></article>{interlude}<div class="index-back">{previous_link}<a href="/poems/" class="underlink">All poems</a></div>{next_html}'
def write(path,s):
    path= DIST / path
    path.parent.mkdir(parents=True,exist_ok=True);path.write_text(s,encoding='utf-8')
def share_card(label, filename):
    folder=DIST/'share';folder.mkdir(exist_ok=True)
    image=Image.new('RGB',(1200,630),'white')
    draw=ImageDraw.Draw(image)
    font_path=str(ROOT/'tools/fonts/LiberationSans-Bold.ttf')
    small=ImageFont.truetype(font_path,36)
    draw.text((75,65),TITLE,font=small,fill='black')
    draw.rectangle((75,135,1125,141),fill='black')
    def wrap(text,font):
        lines=[];line=''
        for word in text.split():
            candidate=(line+' '+word).strip()
            if line and draw.textlength(candidate,font=font)>1045: lines.append(line);line=word
            else: line=candidate
        if line:lines.append(line)
        return lines
    size=118
    while size>22:
        font=ImageFont.truetype(font_path,size);lines=wrap(label,font)
        if len(lines)*size*.99<410 and all(draw.textlength(x,font=font)<=1045 for x in lines):break
        size-=4
    y=205
    for line in lines:
        draw.text((75,y),line,font=font,fill='black',anchor='lt');y+=int(size*.99)
    image.save(folder/filename,'PNG',optimize=True)

def build():
    d=json.loads(DATA.read_text())
    errors=validate(d,strict=not d.get('review',True))
    if errors: raise SystemExit('\n'.join(errors))
    if DIST.exists(): shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copy(ROOT/'src/style.css',DIST/'style.css');shutil.copy(ROOT/'src/main.js',DIST/'main.js')
    shutil.copytree(CONTENT/'assets',DIST/'media',ignore=shutil.ignore_patterns('.*'))
    origin=d.get('site_origin','').rstrip('/')
    share_card(TITLE,'index.png')
    write('index.html',doc(d['title'],home(d),'33 poems by Zachary Jourdan Braiker, with readings, song pairings and artwork.',True,origin+'/share/index.png'))
    write('poems/index.html',doc('the poems. — moons & mother tongues',index(d['poems'],True),'The literary index of 33 poems.',page='contents'))
    write('photographs/index.html',doc('photographs. — moons & mother tongues',photos_section(d['photographs'],True),'Photographs and paintings from the collection.',page='photos'))
    write('about/index.html',doc('about. — moons & mother tongues',about_section(d['about'],True),'Zachary Jourdan Braiker',page='about'))
    for i,p in enumerate(d['poems']):
        share_card(p.get('title') or 'Title pending.',p['id']+'.png')
        write(f'poems/{p["id"]}/index.html',doc((p.get('title') or 'Poem title pending')+' — moons & mother tongues',poem_page(p,d['poems'][i+1] if i+1<len(d['poems']) else None,d['poems'][i-1] if i else None,next((photo for photo in d['photographs'] if photo.get('after_poem')==p['id']),None)),'Poem reading, text and paired song.',share_image=origin+'/share/'+p['id']+'.png',page='poem',previous=d['poems'][i-1]['id'] if i else None,following=d['poems'][i+1]['id'] if i+1<len(d['poems']) else None))
    write('404.html',doc('Not found — moons & mother tongues','<section class="section"><h1 class="essay-title">not found.</h1><p style="margin-top:30px"><a class="underlink" href="/poems/">Return to the collection</a></p></section>','Page not found.'))
    write('robots.txt','User-agent: *\nDisallow: /\n')
    if d.get('host_configured'):
        from configure_site import apply_site_metadata
        apply_site_metadata(DIST,d)
    print('Built',len(list(DIST.rglob('*.html'))),'HTML pages; private review mode:',d.get('review',True))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check-launch',action='store_true');args=parser.parse_args()
    if args.check_launch:
        errors=validate(json.loads(DATA.read_text()),strict=True)
        if errors:
            print(f'Launch content gate: {len(errors)} unresolved items');print('\n'.join(errors));sys.exit(1)
        print('Launch content gate passed. Visibility and device QA are separate.')
    else: build()
