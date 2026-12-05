import os, json, sys
sys.path.insert(0, os.path.dirname(__file__))
from i18n_lib import *
strings={}
for p in PAGES:
    soup=BeautifulSoup(open(os.path.join(ROOT,p),encoding='utf-8').read(),'html.parser')
    for el in units(soup):
        h,_=protect(el); strings[key(h)]=h
    for el in soup.find_all(True):
        for a in ATTRS:
            v=el.get(a)
            if v and has_letters(v): strings[key(norm(v))]=norm(v)
    for m in soup.find_all('meta'):
        if m.get('name')=='description' or m.get('property') in ('og:title','og:description'):
            v=norm(m.get('content','')); strings[key(v)]=v
json.dump(strings,open(os.path.join(ROOT,'build','strings_fr.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(strings), sum(len(v) for v in strings.values()))
