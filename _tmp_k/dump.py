import sys, glob
from bs4 import BeautifulSoup
for f in sys.argv[1:]:
    s = BeautifulSoup(open(f, encoding='utf-8').read(), 'html.parser')
    d = s.select_one('div.theme-doc-markdown')
    for m in d.select('.katex'):
        a = m.find('annotation')
        m.replace_with('$'+(a.text if a else '?')+'$')
    print('=====', f)
    for el in d.find_all(['h1','h2','h3','h4','p','li','pre','img','table','div'], recursive=True):
        if el.name=='img': print('IMG', el.get('src'), el.get('alt'))
        elif el.name=='div' and 'admonition' in ' '.join(el.get('class',[])): print('ADMON', el.get('class'))
        elif el.name in ('p','h1','h2','h3','h4','pre') or el.name=='li':
            print(el.name.upper(), el.get_text(' ', strip=True)[:3000])
