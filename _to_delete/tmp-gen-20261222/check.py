import re,json,os,unicodedata,glob
import xml.dom.minidom as m
from html.parser import HTMLParser
for p in ['lp-improvement/real-estate-website-no-inquiries','sns-marketing/instagram-comment-count-mismatch']:
    t=open('column/%s/index.html'%p,encoding='utf-8').read(); print('==',p,len(t))
    ti=re.search('<title>(.*?)</title>',t).group(1); print(ti,sum(1 if unicodedata.east_asian_width(c) in 'WFA' else .5 for c in ti))
    for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
        j=json.loads(x); print(j['@type'],'a-tag' if '<a' in x else 'ok',j.get('datePublished',''))
    b=re.search(r'<article class="article-body">(.*?)</article>',t,re.S).group(1)
    print('chars',len(re.sub(r'\s','',re.sub('<[^>]+>','',b))),'h2',b.count('<h2'))
    ids=re.findall(r'<h2 id="([^"]+)"',b); tocs=re.findall(r'<ol>(.*?)</ol>',t,re.S)
    tl=[re.findall('href="#([^"]+)"',x) for x in tocs]; tl=[x for x in tl if x]; print('toc',[x==ids for x in tl])
    for g in ['div','p','ul','ol','li','table','tr','td','th','h2','h3','a','details','summary','article','nav','strong']:
        o=len(re.findall('<%s[ >]'%g,t));c=t.count('</%s>'%g)
        if o!=c: print('MISMATCH',g,o,c)
    for u in set(re.findall(r'href="https://lnx.co.jp/([^"#?]*)',t)):
        f=u if u.endswith('.html') else os.path.join(u,'index.html')
        if not os.path.exists(f) and not os.path.exists(u): print('MISSING',u)
    for a in re.findall(r'<a [^>]*href="http[^"]*"[^>]*>',b):
        if 'lnx.co.jp' not in a and ('target="_blank"' not in a or 'rel="noopener"' not in a): print('BAD',a)
    print('cta',re.findall(r'article-cta__(?:label|title|btn)"[^>]*>[^<]*',b),'lead' if 'article-cta__lead' in b else 'nolead','GTM' if 'GTM-T88FG4HN' in t else 'NOGTM', 'v4' if 'site-v4.css' in t else 'nov4','{' in re.sub('<[^>]+>','',b), '結論' in b[:2500])
    print(re.findall(r'canonical" href="[^"]*|og:url" content="[^"]*',t), len(re.findall('出典：',b)), 'site-shot' in b)
ct=open('column/index.html',encoding='utf-8').read(); tot=0
for c in ['seo','ai-katsuyo','advertising','web-marketing','lp-improvement','sns-marketing','analytics']:
    n=len(glob.glob('column/%s/*/index.html'%c)); tot+=n; s=open('column/%s/index.html'%c,encoding='utf-8').read()
    print(c,n,s.count('class="article-card"'),re.findall('記事 (\d+)本',s))
print(tot,re.findall('(\d+)本のコラム',ct),re.findall(r'__count">(\d+)本',ct),ct.count('<a class="article-card"'))
m.parse('sitemap.xml'); s=open('sitemap.xml').read(); print(len(re.findall(r'/column/[a-z-]+/[a-z0-9-]+/</loc>',s)))
