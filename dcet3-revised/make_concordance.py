"""Rebuild the chapter concordance from local editorial metadata.
Run with --check-sources beside the earlier DCET editions to check their paths.
The printed book uses the included routes.tex and requires only TeX Live.
"""
from pathlib import Path
import re, sys
BASE = Path(__file__).resolve().parent
READ = lambda p: (BASE / p).read_text(encoding='utf-8')
SOURCES = {
    "A": "work/foundations_20261105",
    "B": "work/intrinsic_moments_20261216",
    "R": "work/reconstruction_20261226",
    "C": "work/dimensions_20261227",
    "E": "work/equivalence_20261227b",
    "V": "work/dcet2",
    "W": "work/dcet21",
    "X": "work/dcet22",
    "Y": "work/dcet22_delta",
    "F": "dcet-fractals-chaos",
    "J": "dcet-dynamics-20270101",
    "D": "dcet-dynamics-20270101-delta",
    "N": "dcet-dynamics-20270102"
}
rows = [l.split(' | ') for l in READ('routes.txt').splitlines() if l.strip()]
chapters = re.findall(r'\\chapterfile\{([a-z0-9]+)\}',READ('book.tex'))
assert [r[0] for r in rows] == chapters[:-1] and chapters[-1]=='concordance'

notes = ['# DCET 3.0 revised edition · Source concordance','',
 'The numbered chapters are the proof text. Select a chapter title for the new LaTeX source. Links to earlier volumes point into the public collection. Unlinked keys identify source notes outside this distribution. The build needs no neighboring files. The proof notes specify where a restored application invokes a longer earlier argument. The source keys distinguish the two January continuations.','',
 '| Key | Earlier source directory |','|---|---|']
def earlier(label, path):
    name = path.removeprefix("work/")
    if name.split("/")[0] in {"foundations_20261105", "dcet-dynamics-20270101-delta", "dcet-dynamics-20270102"}:
        return f"`{label}`"
    link = ("https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/tree/v3.0-revised-supplement/" if name.endswith("/") else "https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/v3.0-revised-supplement/") + name
    return f"[{label}]({link})"
notes += [f"| {k} | {earlier(v, v+'/')} |" for k,v in SOURCES.items()]
notes += ['','The concordance traces selected theorem families. It omits duplicate drafts and alternative calculations unless they clarify a change of hypotheses. The entries marked internal are deductions within this edition.','']
book = [r'\begingroup\small\setlength{\tabcolsep}{3.2pt}\renewcommand{\arraystretch}{1.03}',
r'\begin{longtable}{@{}r>{\raggedright\arraybackslash}p{.285\linewidth}>{\raggedright\arraybackslash}p{.621\linewidth}@{}}',
r'\toprule Ch. & Subject & Primary source stems\\\midrule\endfirsthead',
r'\toprule Ch. & Subject & Primary source stems\\\midrule\endhead',
r'\bottomrule\endfoot']
used=set()
for no,(name,subject,refs) in enumerate(rows,1):
    source='text/'+name+'.tex'
    title=re.search(r'\\chapter\{([^}]+)\}',READ(source))[1].replace('--','–')
    notes.append(f'## [{no}. {title}]({source})\n')
    seq=[]; links=[]
    for ref in refs.split():
        key,names=ref.split(':')
        items=names.split(',')
        if key=='internal':
            seq.append('Chapters '+', '.join(r'\ref{ch:'+k+'}' for k in items))
            links.extend(f'[{k}](text/{k}.tex)' for k in items)
            continue
        names2=[]
        for stem in items:
            filename=stem if '.' in stem else stem+'.md'
            loc=SOURCES[key]+'/'+filename
            if '--check-sources' in sys.argv and not (BASE.parent/loc).is_file():
                raise FileNotFoundError(loc)
            used.add(loc)
            links.append(earlier(f'{key}/{stem}', loc))
            names2.append(r'\nolinkurl{'+stem+'}')
        seq.append(r'{\color{rust}\bfseries '+key+r'}\enspace '+', '.join(names2))
    notes.extend([' · '.join(links),''])
    for line in READ('text/'+name+'.map').splitlines():
        if line.strip():notes.append('- '+line.strip())
    notes.append('')
    book.append(r'\ref{ch:'+name+'} & '+subject+' & '+r'\quad '.join(seq)+r'\\')
book.append(r'\end{longtable}\endgroup')
(BASE/'routes.tex').write_text('\n'.join(book)+'\n',encoding='utf8')
(BASE/'CONCORDANCE.md').write_text('\n'.join(notes)+'\n',encoding='utf8')
print(f'{len(rows)} chapters, {len(used)} distinct prior sources in {len(SOURCES)} directories')
