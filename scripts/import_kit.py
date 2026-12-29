#!/usr/bin/env python3
"""Import the explicitly supplied poetry kit, without altering text or guessing associations."""
import argparse, hashlib, json, re, shutil
from pathlib import Path
from zipfile import ZipFile
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
CONTENT=ROOT/'content'
PREFIX='poetry-website-kit/'
ARTISTS=[
'Sting','Nat King Cole','Bob Marley & The Wailers','Shervin Hajipour','Roberta Flack','The Verve Pipe','Damien Rice','The Smashing Pumpkins','Eminem','DMX','The Postal Service','Tracy Chapman','Third Eye Blind','Counting Crows','Nas','Calum Scott','Wyclef Jean','gnash','Aventura','Counting Crows','Ewan J Phillips','Death Cab for Cutie','A.R. Rahman','Marc Cohn','John Legend','Lauryn Hill','Joanna Sherlin','Daughter','Van Morrison','Snow Patrol','Tracy Chapman','Michael Jackson','David Gray']
REELS=[
'https://www.instagram.com/reel/Dhf-WHbvo0V/?gwpx=MTVyYTM0bXgxNWZ2bw==',
'https://www.instagram.com/reel/DgUiiwwSQnW/?knvt=MW4yOGlhYm55dWVvaw==',
'https://www.instagram.com/reel/Df7BIrDtf1M/?fqnt=cnE5MW1qcHR4OWoz']
SELECTED=[
('polka-dot-dress-painting.jpg','02','A painting of a woman in a red polka-dot dress amid patterned buildings and shapes.'),
('woman-by-the-window.jpg','06','A woman with long dark hair seated beside a window.'),
('performer-orange-jacket.jpg','25','A performer wearing an orange jacket, tall multicolored hat and face paint.'),
('sepia-portrait.jpg','31','Sepia portrait of a young man in a suit and tie.')]
HELD=['garden-painting.jpg','blue-hat-painting.jpg','arms-open.jpg','man-with-penny-farthing.jpg']
PORTRAIT='red-hat-sunset.jpg'

def read_kit(path):
    with ZipFile(path) as z:
        bad=z.testzip()
        if bad: raise ValueError('Corrupt archive entry: '+bad)
        raw=z.read(PREFIX+'poetry-website-brief.md')
        brief=raw.decode('utf-8')
        # Exact fenced text, including internal whitespace. Only the delimiters' line endings are excluded.
        section=brief.split('## 12. The poems and their songs',1)[1]
        pattern=r'^### (\d+)\. ([^\n]+)\n\n(.*?)^\x60\x60\x60text\n(.*?)\n\x60\x60\x60(?:\n|$)'
        matches=re.findall(pattern,section,re.M|re.S)
        if [int(m[0]) for m in matches]!=list(range(1,34)):raise ValueError('Unexpected poem ordering or missing poem')
        poems=[]
        for n,title,meta,text in matches:
            i=int(n)
            address=re.search(r'^- Address: `(#[^\x60]+)`$',meta,re.M).group(1)
            drawings=re.findall(r'`([^\x60]+\.webp)`',re.search(r'^- Drawings: (.+)$',meta,re.M).group(1))
            song_name,song_tail=re.search(r'^- Song: \*\*(.+?)\*\*, (.+)$',meta,re.M).groups()
            artist=ARTISTS[i-1]
            prefix=artist+'. '
            if not song_tail.startswith(prefix):raise ValueError(f'Artist mismatch for {i}: {song_tail}')
            search=re.search(r'^- Find it: (https://[^\s]+)$',meta,re.M).group(1)
            if not drawings or any(PREFIX+'drawings/'+f not in z.namelist() for f in drawings):raise ValueError(f'Drawing missing for poem {i}')
            if re.search(r'^- Reading: (.+)$',meta,re.M).group(1)!='none yet':raise ValueError('Unexpected reading assignment')
            poems.append({'id':f'{i:02}','title':title,'text':text,'poet':'Zachary Jourdan Braiker','reader':'','youtube':'','instagram':'','address':address,'prose':i in (12,16,29),'drawings':['drawings/'+f for f in drawings],'drawing': 'drawings/'+drawings[0],'song':{'title':song_name,'artist':artist,'url':'','search_url':search,'rationale':song_tail[len(prefix):],'approved':False},'thumbnail':''})
        snippets=json.loads(re.search(r'\x60\x60\x60json\n(.*?)\n\x60\x60\x60',brief,re.S).group(1))
        assert len(snippets)==16 and all(s['from'] in {p['title'] for p in poems} for s in snippets)
        old=json.loads((CONTENT/'collection.json').read_text())
        about=old['about']
        # Keep the earlier online biography as an explicitly unreviewed draft in the source only.
        old_bio={k:about[k] for k in ['note','bio_sources','note_reviewed'] if k in about}
        data={'title':'moons & mother tongues','author':'Zachary Jourdan Braiker','review':True,'site_origin':old['site_origin'],'poems':poems,'scattered_lines':snippets,
        'readings': [{'url':url,'poem_id':None,'featured':i==0} for i,url in enumerate(REELS)],
        'photographs':[{'id':f'{i:02}','file':'images/'+file,'alt':alt,'caption':'','position':'center','after_poem':poem,'reuse_confirmed':False} for i,(file,poem,alt) in enumerate(SELECTED,1)],
        'held_back_images':['images/'+x for x in HELD],
        'about':{'name':'Zachary Jourdan Braiker','portrait':'images/'+PORTRAIT,'portrait_alt':'Zach wearing a red hat, black glasses and bright blue scarf in the sunset.','portrait_position':'center','portrait_reuse_confirmed':False,'note':'','note_reviewed':False,'biography_draft':old_bio,'instagram_url':'','credits':{}},
        'source_sha256':hashlib.sha256(raw).hexdigest()}
        return data,raw

def import_kit(path):
    data,raw=read_kit(path)
    # The source kit remains authoritative; preserve exact bytes of supplied assets.
    selected_drawings={p['drawing'] for p in data['poems']}
    all_drawings={f for p in data['poems'] for f in p['drawings']}
    selected_photos={p['file'] for p in data['photographs']}|{data['about']['portrait']}
    assert len(selected_drawings)==33
    with ZipFile(path) as z:
        for name in z.namelist():
            if name.endswith('/') or not name.startswith(PREFIX):continue
            rel=name[len(PREFIX):]
            if not rel.startswith(('images/','drawings/')):continue
            if Path(rel).is_absolute() or '..' in Path(rel).parts or len(Path(rel).parts)!=2:raise ValueError('Unsafe asset path')
            folder=CONTENT/'assets' if rel in selected_photos|selected_drawings else CONTENT/'reserve'
            target=folder/rel;target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(z.read(name))
            with Image.open(target) as im:im.verify()
    for p in data['poems']:
        assert (CONTENT/'assets'/p['drawing']).exists()
    # Remove the superseded online portrait from the deployable assets; the new user-supplied portrait replaces it.
    old_photo=CONTENT/'assets'/'zach-braiker-portrait.jpg'
    if old_photo.exists():
        reserve=CONTENT/'reserve'/'previous';reserve.mkdir(parents=True,exist_ok=True)
        shutil.move(str(old_photo),str(reserve/old_photo.name))
    (CONTENT/'source-brief.md').write_bytes(raw)
    (CONTENT/'collection.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Imported',len(data['poems']),'poems,',len(data['scattered_lines']),'scattered lines,',len(data['readings']),'unassigned reel links,',len(all_drawings),'named poem drawings,',len(selected_photos),'selected images.')
    print('Source SHA256',data['source_sha256'])

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('zip',type=Path);args=ap.parse_args();import_kit(args.zip)
