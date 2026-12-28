import re, json, os, sys, html
ROOT = sys.argv[1]
GEN = os.path.join(ROOT, '_to_delete', 'tmp-gen-20261228')
DATE = '2026-12-28'
DATE_JA = '2026年12月28日'

exec(open(os.path.join(GEN,'arts.py'),encoding='utf-8').read())
def src(m):
    u,n=SRC[m.group(1)]
    return '（出典：<a href="%s" target="_blank" rel="noopener">%s</a>）'%(u,n)

def faq_html(faq):
    return '\n'.join('<details class="article-faq__item"><summary><span class="faq-q-badge">Q</span>%s</summary><div class="article-faq__body"><p>%s</p></div></details>' % (html.escape(q,quote=False), html.escape(a,quote=False)) for q,a in faq)

LI='<li style="border: 1px solid rgba(15,23,42,.08); border-radius: 12px; padding: 14px 16px; background: rgba(255,255,255,.96);"><a href="https://lnx.co.jp/column/%s/" style="font-size: 14px; font-weight: 700; color: rgba(15,23,42,.80); text-decoration: none;">→ %s</a></li>'
def related_html(rel):
    lis=[]
    for path in rel:
        t=open(os.path.join(ROOT,'column',path,'index.html'),encoding='utf-8').read()
        title=re.search(r'<title>(.*?)</title>',t,re.S).group(1).replace(' | LnX合同会社','').strip()
        lis.append(LI%(path,title))
    return ('<div style="border-top: 1px solid rgba(15,23,42,.10); padding-top: 32px; margin-top: 40px;">\n<p style="font-size: 13px; font-weight: 800; letter-spacing: .12em; color: var(--soft); margin-bottom: 14px;">関連記事</p>\n<ul style="display: grid; gap: 10px; padding: 0; list-style: none; margin: 0;">\n'+'\n'.join(lis)+'\n</ul>\n</div>')

def sub1(pat, rep, t, flags=0):
    n = len(re.findall(pat, t, flags))
    assert n>=1, pat
    return re.sub(pat, rep, t, flags=flags)

for a in ARTS:
    TPL=open(os.path.join(ROOT,a['tpl']),encoding='utf-8').read()
    AUTHOR=re.search(r'<div class="article-author">.*?</p>\s*</div>\s*</div>',TPL,re.S).group(0)
    # template breadcrumb category name
    lds=[json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',TPL,re.S)]
    bcold=[x for x in lds if x.get('@type')=='BreadcrumbList'][0]
    catname=bcold['itemListElement'][2]['name']; caturl=bcold['itemListElement'][2]['item']
    url='https://lnx.co.jp/column/%s/%s/'%(a['cat'],a['slug'])
    full=a['title']+' | LnX合同会社'
    body=open(os.path.join(GEN,a['file']),encoding='utf-8').read()
    CMP=re.search(r'<!-- 依頼先の比較記事.*?</ul></div>',open(os.path.join(ROOT,'column/advertising/google-ads-disapproved/index.html'),encoding='utf-8').read(),re.S).group(0)
    body=body.replace('{COMPARE}',CMP).replace('{FAQ}',faq_html(a['faq'])).replace('{RELATED}',related_html(a['related'])).replace('{AUTHOR}',AUTHOR)
    body=re.sub(r'\{S:(\w+)\}',src,body)
    t=TPL
    t=re.sub(r'<title>.*?</title>','<title>%s</title>'%full,t,count=1)
    t=sub1(r'<link rel="canonical" href="[^"]*"/>','<link rel="canonical" href="%s"/>'%url,t)
    t=sub1(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+full,t)
    t=sub1(r'(<meta name="twitter:title" content=")[^"]*',lambda m:m.group(1)+full,t)
    t=sub1(r'(<meta property="og:description" content=")[^"]*',lambda m:m.group(1)+a['desc'],t)
    t=sub1(r'(<meta name="twitter:description" content=")[^"]*',lambda m:m.group(1)+a['desc'],t)
    t=sub1(r'(<meta property="og:url" content=")[^"]*',lambda m:m.group(1)+url,t)
    t=sub1(r'<meta content="[^"]*" name="description"/>',lambda m:'<meta content="%s" name="description"/>'%a['desc'],t)
    art={"@context":"https://schema.org","@type":"Article","headline":a['title'],"description":a['desc'],"url":url,"datePublished":DATE,"dateModified":DATE,
         "author":{"@type":"Organization","name":"LnX合同会社","url":"https://lnx.co.jp"},
         "publisher":{"@type":"Organization","name":"LnX合同会社","url":"https://lnx.co.jp","logo":{"@type":"ImageObject","url":"https://lnx.co.jp/assets/img/logo.webp"}},
         "mainEntityOfPage":{"@type":"WebPage","@id":url}}
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"TOP","item":"https://lnx.co.jp/"},
        {"@type":"ListItem","position":2,"name":"コラム","item":"https://lnx.co.jp/column/"},
        {"@type":"ListItem","position":3,"name":catname,"item":caturl},
        {"@type":"ListItem","position":4,"name":a['title'],"item":url}]}
    fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q,ans in a['faq']]}
    ld=''.join('<script type="application/ld+json">%s</script>'%json.dumps(x,ensure_ascii=False,indent=2) for x in (art,bc,fq))
    # replace the three ld blocks: remove all, insert at first position
    first=t.find('<script type="application/ld+json">')
    t2=re.sub(r'<script type="application/ld\+json">.*?</script>\s*','',t,flags=re.S)
    t=t2[:first]+ld+'\n'+t2[first:]
    t=sub1(r'<span class="cur">.*?</span>',lambda m:'<span class="cur">%s</span>'%a['title'],t)
    t=re.sub(r'<h1 class="article-hero__title">.*?</h1>',lambda m:'<h1 class="article-hero__title">%s</h1>'%a['h1'],t,count=1,flags=re.S)
    t=re.sub(r'<time datetime="[^"]*">[^<]*</time>','<time datetime="%s">%s</time>'%(DATE,DATE_JA),t,count=1)
    t=re.sub(r'(<span class="article-hero__tag">[^<]*</span>\s*)+',lambda m:''.join('<span class="article-hero__tag">%s</span>'%x for x in a['tags']),t,count=1)
    t=re.sub(r'<article class="article-body">.*?</article>',lambda m:'<article class="article-body">\n'+body+'</article>',t,count=1,flags=re.S)
    toc=re.search(r'<nav aria-label="目次" class="toc">.*?<ol>\s*(.*?)\s*</ol>',body,re.S).group(1)
    t,n=re.subn(r'(<div class="sidebar-card sidebar-toc">\s*<p class="sidebar-card__title">目次</p>\s*<ol>\s*).*?(\s*</ol>)',lambda m:m.group(1)+toc+m.group(2),t,count=1,flags=re.S)
    assert n==1,'sidebar toc'
    # leftover old slug check
    oldslug=a['tpl'].split('/')[2]
    assert oldslug not in t, [x for x in re.findall('.{60}'+oldslug+'.{20}',t)][:3]
    d=os.path.join(ROOT,'column',a['cat'],a['slug']); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(t)
    print('wrote',d,len(t),catname)
