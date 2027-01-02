"""Build a citation index after the PDF is stable. Requires PyMuPDF."""
from pathlib import Path
from collections import defaultdict
import re,fitz,unicodedata
base=Path(__file__).resolve().parent
def read(name):return (base/name).read_text('utf8')
doc=fitz.open(base/'book.pdf')
names=doc.resolve_names()
keys=dict(re.findall(r'\\bibcite\{([^}]+)\}\{(\d+)\}',read('book.aux')))
links=defaultdict(set)
for page in doc:
    for l in page.get_links():
        dest=l.get('nameddest','')
        if dest.startswith('cite.'):links[dest[5:]].add(page.number+1)
assert set(keys)==set(links)
bib={}
for p in sorted((base/'bib').glob('*.tex')):
    for k,t in re.findall(r'\\bibitem\{([^}]+)\}\s*(.+?)(?=\\bibitem|\Z)',p.read_text('utf8'),re.S):
        bib[k]=t.strip()
assert set(bib)==set(keys)
def md(t):
    t=' '.join(t.split()).replace(r'\ref{ch:concordance}', 'A')
    t=t.replace(r'\~n','ñ').replace(r'\O','Ø').replace(r'\v{C}','Č').replace(r'\ss{}','ß').replace(r'\S','§')
    t=re.sub(r'\\([\'"^])([a-zA-Z])',lambda m:unicodedata.normalize('NFC',m[2]+{"'":"\u0301",'"':"\u0308","^":"\u0302"}[m[1]]),t)
    t=t.replace(r'\#','#').replace(r'\&','&').replace('/~','/XXTILDE').replace('~',' ').replace('/XXTILDE','/~')
    t=t.replace(r'\(\mathbb R_{\mathrm{an}}\)','ℝₐₙ').replace(r'\(\times m\)','×m').replace(r'\(L^2\)','L²')
    t=re.sub(r'\\emph\{([^{}]+)\}',r'*\1*',t)
    t=re.sub(r'\\textbf\{([^{}]+)\}',r'**\1**',t)
    t=re.sub(r'\\href\{([^}]+)\}\{([^{}]+)\}',lambda m:'['+m[2]+']('+m[1].replace('(','%28').replace(')','%29')+')',t)
    return t.replace('--','–').replace('{Ø}', 'Ø')
def pageurl(n):return 'DCET-3.0-revised.pdf#page='+str(n)
out=['# Bibliography and citation index','',
     'Select a reference number to open its bibliography entry. Page links lead back to the passages that cite it. Roman numerals refer to the front matter.','',
     '[Reading guide](README.md) · [Theorem index](INDEX.md) · [Earlier DCET sources](CONCORDANCE.md)','',
     '## Literature','']
for k,num in sorted(keys.items(),key=lambda item:int(item[1])):
    if k=='dcetV':out+=['## Earlier DCET proof volumes','']
    p=names['cite.'+k]['page']+1
    out+=[f'**[{num}]({pageurl(p)})**  '+md(bib[k]),'',
          'Cited on '+', '.join('['+doc[i-1].get_label()+']('+pageurl(i)+')'for i in sorted(links[k]))+'.','']
(base/'BIBLIOGRAPHY.md').write_text('\n'.join(out)+'\n',encoding='utf8')
print(f'{len(keys)} bibliography entries with {sum(map(len,links.values()))} page references')
