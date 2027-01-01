"""Convert the research notebook into a cross-linked volume with Pandoc and pdfLaTeX.
Run in the directory of the notes. Pandoc 3 and the TeX packages in book_header.tex are required.
"""
from pathlib import Path
import html, re, subprocess, shutil, sys
base=Path(__file__).resolve().parent
pandoc=shutil.which("pandoc") or "pandoc"
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
from groups import groups
groups=[(title,[n for n in members if (base/(n+'.md')).is_file()]) for title,members in groups]
allmembers=[n for _,g in groups for n in g]
seen=set(allmembers)
other=sorted(x.stem for x in base.glob("*.md") if x.stem not in seen and x.stem not in {"CHECKPOINT","README","REPORT","contents","checks","index"})
if other:
    groups.append(("Further results and proof checks",other))
    seen.update(other)
print('Chapters',len(seen),'extras',other)
def into_latex(name):
    raw=(base/(name+'.md')).read_text(encoding="utf-8-sig").strip()
    # Keep displayed formulas out of the Markdown parser, including AMSTeX tags.
    formulas=[]
    def store_formula(m):
        x=m[1].strip()
        x=re.sub(r'(?m)^ {1,7}(?=\\)', '',x)
        formulas.append(x)
        return '\n\nFORMULATOKEN'+str(len(formulas)-1)+'Z\n\n'
    raw=re.sub(r'(?<!\\)\\\[(.*?)\\\]',store_formula,raw,flags=re.S)
    raw=re.sub(r'~~~python\n(.*?)~~~',lambda m:'~~~\n'+m[1]+'~~~',raw,flags=re.S)
    # Stable internal links use the note names, not mutable chapter numbering.
    tab={}
    def store_link(m):
        key="LINKTOKEN"+str(len(tab))+"Z"
        tab[key]=m[2]
        return "["+m[1]+"]("+key+")"
    raw=re.sub(r'\[([^\]\n]+)\]\(((?:[.][.]/)?[\w\d_./-]+[.](?:md|py|txt|tex|pdf))\)',store_link,raw)
    # Local links are normalized independently of the source notation.
    cmd=[pandoc,'--syntax-highlighting=none','-f','markdown+tex_math_single_backslash-raw_tex-implicit_figures-smart','-t','latex','--top-level-division=chapter','--wrap=none']
    txt=subprocess.run(cmd,input=raw,encoding='utf-8',stdout=subprocess.PIPE,check=True).stdout
    txt=re.sub(r'\\label\{[^{}]+\}', '',txt)

    lines=txt.splitlines()
    assert lines[0].startswith(r'\chapter{'), (name,lines[0])
    lines[0]+='\\label{ch:'+name+'}'
    txt='\n'.join(lines)
    def expand_formula(m):
        eq=formulas[int(m[1])]
        tag=re.search(r'\\tag\{([^{}]+)\}',eq)
        lab=tag[1] if tag else ""
        if tag: eq=eq[:tag.start()]+eq[tag.end():]
        eq='\n'.join(row for row in eq.splitlines() if row.strip())
        eq=eq.replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}')
        return '\\ResearchDisplay{'+lab+'}{%\n'+eq.strip()+'\n}'
    txt=re.sub(r'FORMULATOKEN([0-9]+)Z',expand_formula,txt)
    assert 'FORMULATOKEN' not in txt
    for token,link in tab.items():
        dst=Path(link).stem
        if dst in seen and link.endswith('.md') and '/' not in link:
            txt=txt.replace(r'\href{'+token+'}',r'\hyperref[ch:'+dst+']')
        else:
            txt=txt.replace(r'\href{'+token+'}',r'\textit')
    txt=txt.replace(r'\real{0.3333}',r'\real{0.3332}').replace(r'\real{0.3334}',r'\real{0.3332}')
    txt=txt.replace(r'\begin{longtable}',r'\begingroup\small\begin{longtable}').replace(r'\end{longtable}',r'\end{longtable}\endgroup')
    txt=txt.replace(r'\mathbf1',r'\mathbf{1}')
    txt=re.sub(r'\{([A-Za-z0-9+ -]+)\\choose\s*([A-Za-z0-9+ -]+)\}',lambda x:r'\binom{'+x[1]+'}{'+x[2]+'}',txt)
    txt=re.sub(r'\{([A-Za-z0-9+ -]+)\\brack\s*([A-Za-z0-9+ -]+)\}',lambda x:r'\genfrac{[}{]}{0pt}{}{'+x[1]+'}{'+x[2]+'}',txt)
    txt=txt.replace(r'\mathbbm{1}',r'\mathbf{1}').replace(r'\mathds{1}',r'\mathbf{1}').replace(r'\coloneqq',r'\mathrel{:=}').replace('·',r'\textperiodcentered{}').replace('≤',r'\ensuremath{\le}').replace('≥',r'\ensuremath{\ge}').replace('∞',r'\ensuremath{\infty}').replace('→',r'\ensuremath{\to}').replace('−','-').replace('≈',r'\ensuremath{\approx}').replace('∼',r'\ensuremath{\sim}').replace('∈',r'\ensuremath{\in}').replace('×',r'\ensuremath{\times}').replace('ℓ',r'\ensuremath{\ell}').replace('≠',r'\ensuremath{\ne}').replace('Θ',r'\ensuremath{\Theta}').replace('π',r'\ensuremath{\pi}').replace('Σ',r'\ensuremath{\Sigma}')

    assert 'LINKTOKEN' not in txt, name
    txt=txt.replace(r'\begin{verbatim}',r'\begingroup\footnotesize\begin{verbatim}').replace(r'\end{verbatim}', '\\end{verbatim}\n\\endgroup')
    return txt
if __name__=='__main__':
    out=base/'book-src'
    out.mkdir(exist_ok=True)
    parts=[(base/'book_header.tex').read_text('utf-8')]
    (base/'chapters.txt').write_text('\n'.join(str(k)+' '+n for k,n in enumerate([n for _,g in groups for n in g],1)),encoding='utf8')
    for num,(title,members) in enumerate(groups,1):
        for j,n in enumerate(members):
            text=into_latex(n)
            if j==0:
                text=r'\renewcommand{\partlabel}{'+str(num)+' / '+title+'}'+'\n'+text
                text=r'\clearpage\phantomsection\addcontentsline{toc}{part}{'+str(num)+'  /  '+title+'}\n'+text
            (out/(n+'.tex')).write_text(text+'\n','utf-8')
            parts.append(r'\input{book-src/'+n+'}')
    parts.append(r'\end{document}')
    (base/'proofs.tex').write_text('\n'.join(parts)+'\n','utf-8')
    print('Converted',sum(len(g) for _,g in groups),'chapters.')
