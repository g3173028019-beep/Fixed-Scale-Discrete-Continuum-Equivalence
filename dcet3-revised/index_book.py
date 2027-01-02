"""Rebuild the searchable source index from book.aux after a clean pdfLaTeX build."""
from pathlib import Path
import re

base = Path(__file__).resolve().parent
def read(name):
    return (base/name).read_text(encoding='utf8')

fallback = {
    'atlas:prediction':'Prediction on both sides of an observation',
    'atlas:smooth':'Two-reading test for smoothness',
    'boundary:wronskian':'Linear dependence of characters on an arc',
    'boxes:infinite':'Closed classes and diffuse marks',
    'bridge:closure':'Finite output levels and differential words',
    'bridge:ode':'The leading Hankel determinant',
    'classification:rev':'Reversibility at increasing finite depths',
    'coeff:function':'Uniform high-mode bounds',
    'compact:main':'A compact defect in fifteen coordinates',
    'compact:address':'Short addresses at fixed displacement',
    'compact:lists':'Lists of locations at high frequency',
    'endpoint:tight':'Tightness at fixed separation',
    'endpoint:borelexample':'A closed cutoff and the Baire obstruction',
    'examples:family':'Every visible rank at a fixed least smooth dimension',
    'finitelower:finite':'Finite exclusion with uniform bounds',
    'flat:cube':'Uniform diameter of lifted phase cubes',
    'flat:group':'A finite-index abelian subgroup',
    'flat:drift':'Asymptotic drift along a geodesic',
    'flow:root':'Analytic coefficients of the frequency polynomial',
    'flow:common':'One velocity space for all regular patches',
    'horizontal:frame':'Bounded spectral support on a frame',
    'inverse:codes':'Dimensions of event histories',
    'inverse:detector':'One scalar seed detects positive entropy',
    'inverse:pairs':'Separated finite orbit pairs',
    'metrics:lower':'Weighted entropy lower bound',
    'metrics:lowering':'Dimension of a preimage',
    'moments:sixth':'Higher moments in the eleven-mode example',
    'orders:warped':'A two-mode band on a warped four-torus',
    'products:countblocks':'Block counts under energy collisions',
    'words:algebra':'The intrinsic gradient algebra',
}
aux = {}
for match in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}\{(.*?)\}\{((?:theorem|chapter|appendix)\.[^}]+)\}',read('book.aux')):
    name,num,page,title,dest = match.groups()
    aux[name]=(num,int(page),title,dest)
def pretty(s):
    return s.replace('---','—').replace('--','–').replace(r"\'e","é").replace(r'\v{C}','Č').replace('|','\\|')
out=['# DCET 3.0 revised edition · Mathematical index','',
     'Select a heading to jump to the reading PDF. Each source link opens the corresponding LaTeX chapter. The page numbers are printed folios. PDF page indices include six pages of front matter. The list covers labeled statements, with short descriptions for untitled entries.','',
     '[Reading guide](README.md) · [Source concordance](CONCORDANCE.md) · [Bibliography and citations](BIBLIOGRAPHY.md)','']
n = 0
for match in re.finditer(r'\\division\{([^}]+)\}\{([^}]+)\}|\\chapterfile\{([^}]+)\}',read('book.tex')):
    roman,heading,chapter=match.groups()
    if heading:
        out+=['## '+roman+' · '+heading,'']
        continue
    f='text/'+chapter+'.tex'
    tex=read(f)
    ch,p,name,_=aux['ch:'+chapter]
    level='##' if ch=='A' else '###'
    out+=[f'{level} [{ch} · {pretty(name)}](DCET-3.0-revised.pdf#page={p+6})','',f'[Chapter source]({f}) · p. {p}','']
    starts=list(re.finditer(r'\\begin\{(theorem|corollary|proposition|lemma|definition|example|remark)\}',tex))
    rows=[]
    for m in re.finditer(r'\\label\{([^}]+)\}',tex):
        key=m[1]
        if key not in aux or not aux[key][3].startswith('theorem.'):
            continue
        num,page,title,_=aux[key]
        env=next(a[1] for a in reversed(starts) if a.start()<m.start())
        description=pretty(title or fallback.get(key,key.split(':')[-1].replace('-',' ').capitalize()))
        rows.append(f'| [{env.title()} {num}](DCET-3.0-revised.pdf#page={page+6}) | {description} | {page} |')
        n+=1
    if rows: out+=['| Statement | Subject | Page |','|---|---|---:|',*rows,'']
assert n==sum(s[3].startswith('theorem.') for s in aux.values())
(base/'INDEX.md').write_text('\n'.join(out)+'\n',encoding='utf8')
print(f'Indexed {n} labeled statements')
