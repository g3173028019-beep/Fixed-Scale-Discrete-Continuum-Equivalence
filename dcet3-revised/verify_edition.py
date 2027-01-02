"""Check a compiled edition. Needs Python 3 and PyMuPDF."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import re,sys,fitz
base=Path(__file__).resolve().parent
def read(path):
    return (base/path).read_text(encoding='utf8')
def digest(p):
    return sha256(p.read_bytes()).hexdigest()
book=read('book.tex')
names=re.findall(r'\\chapterfile\{([^}]+)\}',book)
assert len(names)==len(set(names)) and names[-1]=='concordance'
assert set(names)=={p.stem for p in (base/'text').glob('*.tex')}
sources='\n'.join(read('text/'+k+'.tex') for k in names)
labels=re.findall(r'\\label\{([^}]+)\}',sources)
assert len(labels)==len(set(labels))
refs=re.findall(r'\\(?:eq|page)?ref\*?\{([^}]+)\}',sources+read('routes.tex')+read('front.tex'))
assert not set(refs)-set(labels)-{'#1'}
log=(base/'book.log').read_text(encoding='latin1')
trouble=('Missing character:', 'Overfull ', 'Undefined control sequence', 'undefined references',
         'multiply defined','multiply-defined','LaTeX Error:', 'Rerun to get','Label(s) may have changed',
         'destination with the same identifier','LaTeX Font Warning:','Package hyperref Warning:')
assert not any(w in log for w in trouble), [l[:120] for l in log.splitlines() if any(w in l for w in trouble)]
statementtypes='theorem|lemma|proposition|corollary|example|definition|proof'
counts=Counter(re.findall(r'\\begin\{('+statementtypes+r')\}',sources))
doc=fitz.open(base/'book.pdf')
assert not doc.is_repaired
outline=doc.get_toc()
named=doc.resolve_names()
assert all(1<=x[2]<=len(doc) for x in outline)
assert all(0<=x.get('page',-1)<len(doc) for x in named.values())
chapters={r[1].split()[0]:r[2] for r in outline if r[0]==2 and r[1]!='Bibliography'}
bibpage=next(r[2] for r in outline if r[1]=='Bibliography')
assert list(chapters)==[str(k)for k in range(1,len(names))]+['A']
front=chapters['1']-1
assert front==6
auxlabels=re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}\{.*?\}\{([^}]+)\}\{\}\}',read('book.aux'))
assert set(k for k,_,_,_ in auxlabels)==set(labels)
for key,num,folio,destination in auxlabels:
    assert destination in named,(key,destination)
    # Equations on multi-page displays can share the display anchor.
    if key.startswith('ch:'):
        assert named[destination]['page']+1==int(folio)+front==chapters[num],(key,destination)
        assert names[int(num)-1 if num!='A' else -1]==key[3:]
bib={k:int(v) for k,v in re.findall(r'\\bibcite\{([^}]+)\}\{(\d+)\}',read('book.aux'))}
used={z.strip() for group in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',sources+read('front.tex')+read('routes.tex')+book) for z in group.split(',')}
assert set(bib)==used, (set(bib)-used,used-set(bib))
assert all('cite.'+k in named for k in bib)
print(f'{len(bib)} cited bibliography entries, each with a PDF destination')
links,targets=Counter(),[]
external=set()
for i,page in enumerate(doc):
    text=page.get_text()
    assert len(text.strip())>=140,(i,text)
    assert not any(k in text for k in ['??','\ufffd','\x00','DRAFT MISSING','TODO','FIXME']),i
    assert not any(ord(x)<32 and x not in '\n\t' for x in text),i
    if i>=front: assert text.splitlines()[-1]==str(i+1-front),i
    for l in page.get_links():
        if l['kind']==fitz.LINK_URI:
            assert l['uri'].startswith('https://')
            external.add(l['uri'])
            continue
        assert 0<=l.get('page',-1)<len(doc),(i,l)
        links['internal']+=1
        if 4<=i<front:targets.append(l['page']+1)
assert targets==list(chapters.values())+[bibpage]
for name in ['README.md','INDEX.md','CONCORDANCE.md','BIBLIOGRAPHY.md']:
    md=read(name)
    for item in re.findall(r'\]\(([^)]+)\)',md):
        path,_,fragment=item.partition('#')
        if path.startswith(('https://','http://')): continue
        if path.startswith('../') and '--check-sources' not in sys.argv: continue
        if path=='DCET-3.0-revised.pdf':
            if fragment: assert 1<=int(fragment.split('=')[1])<=len(doc)
            continue
        assert (base/path).exists(),(name,item)
print(f'{len(doc)} pages, {len(names)-1} chapters plus appendix, {len(outline)} bookmarks')
print(f'{len(labels)} labels, {len(named)} PDF destinations, {links["internal"]} internal links, {len(targets)} contents entries')
print('Text and printed folios checked on every page. All internal destinations resolve.')
print('Counts of formal environments:',dict(counts))
print(f'{len(external)} external URLs checked for syntax only')
print('SHA256',digest(base/'book.pdf'))
