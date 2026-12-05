import os, re, hashlib
from bs4 import BeautifulSoup
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ['index.html','akkay-300/index.html','fabrication/index.html','impact/index.html','a-propos/index.html','contact/index.html','don/index.html']
TEXT = {'h1','h2','h3','h4','h5','p','li','a','button','summary','td','th','figcaption','label','option','small','span','b','strong','em','div','i'}
INLINE = {'span','b','strong','em','i','br','small','sup','sub','svg','img','u'}
ATTRS = ['alt','title','placeholder','aria-label']
def norm(s): return re.sub(r'\s+',' ',s).strip()
def key(s): return hashlib.md5(s.encode()).hexdigest()[:10]
def has_letters(s): return bool(re.search(r'[A-Za-zÀ-ÿ]', s))
def protect(el):
    """inner html avec svg/img remplacés par {0},{1}…"""
    saved=[]; parts=[]
    for c in el.contents:
        parts.append(c)
    html=''.join(str(c) for c in el.contents)
    def rep(m):
        saved.append(m.group(0)); return '{%d}'%(len(saved)-1)
    html=re.sub(r'<svg\b.*?</svg>|<img\b[^>]*>', rep, html, flags=re.S)
    return norm(html), saved
def restore(html, saved):
    for i,v in enumerate(saved): html=html.replace('{%d}'%i, v)
    return html
def is_unit(el):
    if el.name not in TEXT: return False
    if el.find_parent(class_='langsw') or 'langsw' in (el.get('class') or []): return False
    if el.find_parent(['script','style','svg','select']) and el.name!='option': return False
    for d in el.descendants:
        if getattr(d,'name',None) and d.name not in INLINE and not d.find_parent('svg') and d.name not in ('path','circle','rect','line','g','defs','linearGradient','stop','polyline','polygon'):
            return False
    return True
def units(soup):
    out=[]
    for el in soup.find_all(True):
        if not is_unit(el): continue
        if any(getattr(p,'_u',False) for p in el.parents): continue
        txt=el.get_text()
        if not has_letters(txt): continue
        el._u=True; out.append(el)
    return out
