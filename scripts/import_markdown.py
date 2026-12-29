#!/usr/bin/env python3
"""Reconcile a forthcoming Markdown handoff without inventing title/video associations."""
import argparse, json, pathlib, re, sys
from build import DATA, validate, youtube_id
FIELDS={'title':'title','poet / attribution':'poet','poet':'poet','reader credit':'reader','reader':'reader','youtube url':'youtube','youtube':'youtube','paired song title':'song.title','song artist':'song.artist','song url':'song.url','thumbnail (optional approved file)':'thumbnail'}
URL_RE=re.compile(r'https://[^\s<>\]\)]+')
HEADING_RE=re.compile(r'^#{1,6}\s+(?:poem\s+)?(0?[1-9]|[12][0-9]|3[0-3])(?:\s*[:.\-–—]\s*|\s*$)',re.I)
LINE_RE=re.compile(r'^\s*(0?[1-9]|[12][0-9]|3[0-3])\s*[.)\-:]\s*')
def urls(s): return [u.rstrip('.,;') for u in URL_RE.findall(s) if youtube_id(u.rstrip('.,;'))]
def parse(text,allow_order=False):
    records={};active=None;in_fence=False;text_mode=False;fence=[]
    for line in text.splitlines(keepends=True):
        clean=line.rstrip('\r\n')
        if in_fence:
            if clean.strip().startswith('```'):
                if active and text_mode: records[active]['text']=''.join(fence).removesuffix('\n').removesuffix('\r')
                in_fence=False;text_mode=False;fence=[]
            else: fence.append(line)
            continue
        if clean.strip().startswith('```'):
            in_fence=True;fence=[];continue
        heading=HEADING_RE.match(clean)
        if heading:
            active=f'{int(heading.group(1)):02}'
            records.setdefault(active,{})
            # Heading suffix is not automatically assumed to be exact poem title.
            continue
        if active and clean.strip().lower().strip('*').rstrip(':')=='exact text': text_mode=True;continue
        m=re.match(r'^\s*[-*]\s+([^:]+):\s*(.*)$',clean)
        if active and m:
            k=FIELDS.get(m.group(1).strip().lower()); value=m.group(2).strip()
            if k and value:
                if k=='youtube':
                    links=urls(value)
                    if len(links)!=1: raise ValueError('Invalid/ambiguous YouTube field for '+active)
                    value=links[0]
                if k in records[active] and records[active][k]!=value: raise ValueError('Conflicting '+k+' for '+active)
                records[active][k]=value
            continue
        line_num=LINE_RE.match(clean)
        if line_num:
            links=urls(clean)
            if len(links)>1: raise ValueError('Multiple YouTube links on numbered line')
            if links:
                i=f'{int(line_num.group(1)):02}'
                r=records.setdefault(i,{})
                if 'youtube' in r and youtube_id(r['youtube'])!=youtube_id(links[0]): raise ValueError('Conflicting reading links for '+i)
                r['youtube']=links[0]
    if in_fence: raise ValueError('Unclosed fenced block')
    records={k:v for k,v in records.items() if v}
    # If not mapped by explicit numbers, import only with deliberate ordered-list flag.
    if not records:
        links=urls(text)
        if not links: raise ValueError('No recognized YouTube URLs or explicit numbered content fields found')
        if not allow_order: raise ValueError('Unnumbered links: confirm intended order using --assume-list-order')
        if len(links)!=33: raise ValueError('Ordered import needs exactly 33 links; received '+str(len(links)))
        records={f'{i+1:02}':{'youtube':u} for i,u in enumerate(links)}
    mappings={youtube_id(r['youtube']) for r in records.values() if r.get('youtube')}
    found={youtube_id(u) for u in urls(text)}
    if found-mappings: raise ValueError('Some video URLs could not be reconciled to an explicit poem number; supply 01–33 mapping')
    return records
def merge(data,records,replace=False):
    changes=[]
    for p in data['poems']:
        for field,value in records.get(p['id'],{}).items():
            target,key=(p['song'],field.split('.',1)[1]) if field.startswith('song.') else (p,field)
            old=target.get(key,'')
            if old and old!=value and not replace: raise ValueError(f'Conflict for poem {p["id"]} {field}; review and explicitly use --replace')
            if old!=value: target[key]=value;changes.append((p['id'],field))
    errors=validate(data)
    if errors: raise ValueError('\n'.join(errors))
    return changes
def main():
    parser=argparse.ArgumentParser();parser.add_argument('source',type=pathlib.Path);parser.add_argument('--assume-list-order',action='store_true');parser.add_argument('--replace',action='store_true');parser.add_argument('--apply',action='store_true');args=parser.parse_args()
    data=json.loads(DATA.read_text())
    try: records=parse(args.source.read_text(encoding='utf-8-sig'),args.assume_list_order);changes=merge(data,records,args.replace)
    except ValueError as err: sys.exit(str(err))
    print(f'{len(records)} records reconciled; {len(changes)} field changes; '+('APPLY' if args.apply else 'DRY RUN'))
    for i,k in changes: print(i,k)
    if args.apply: DATA.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__': main()
