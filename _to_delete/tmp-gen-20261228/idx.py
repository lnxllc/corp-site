import re
def card(cat,catname,slug,title,desc):
    return ('          <a class="article-card" href="https://lnx.co.jp/column/%s/%s/">\n            <div class="article-card__head"><span class="article-card__tag">%s</span><p class="article-card__title">%s</p></div>\n            <div class="article-card__body"><p class="article-card__desc">%s</p><span class="article-card__arrow">記事を読む →</span></div>\n          </a>\n'%(cat,slug,catname,title,desc))
def meta(path):
    t=open(path,encoding='utf-8').read()
    return re.search(r'<title>(.*?) \| LnX',t).group(1), re.search(r'<meta content="([^"]*)" name="description"',t).group(1)
L=[('advertising','広告運用','google-ads-review-weekend','advertising/mid-career-recruitment-ad-strategy',77),('ai-katsuyo','AI活用','chatgpt-workspace-delete','ai-katsuyo/copilot-chat-files-onedrive-folder',52)]
ct=open('column/index.html',encoding='utf-8').read()
for cat,name,slug,anc,n in L:
    c=card(cat,name,slug,*meta('column/%s/%s/index.html'%(cat,slug)))
    a='          <a class="article-card" href="https://lnx.co.jp/column/%s/">'%anc
    p='column/%s/index.html'%cat; t=open(p,encoding='utf-8').read()
    assert t.count(a)==1 and slug not in t and t.count('記事 %d本'%n)==1
    t=t.replace(a,c+a).replace('記事 %d本'%n,'記事 %d本'%(n+1)); open(p,'w',encoding='utf-8').write(t)
    assert ct.count(a)==(2 if cat=='seo' else 1) and slug not in ct
    ct=ct.replace(a,c+a,1); pos=ct.find(c)
    s=ct.rfind('<span class="column-section__count">',0,pos); e=ct.find('</span>',s)
    assert ct[s:e].endswith('>%d本'%n)
    ct=ct[:s]+'<span class="column-section__count">%d本'%(n+1)+ct[e:]
assert ct.count('382本のコラム')==3; ct=ct.replace('382本のコラム','384本のコラム'); open('column/index.html','w',encoding='utf-8').write(ct)
t=open('sitemap.xml',encoding='utf-8').read()
add=''.join('  <url>\n    <loc>https://lnx.co.jp/column/%s/%s/</loc>\n    <lastmod>2026-12-28</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n'%(x[0],x[2]) for x in L)
assert t.rstrip().endswith('</urlset>') and L[0][2] not in t
open('sitemap.xml','w',encoding='utf-8').write(t.rstrip()[:-len('</urlset>')]+add+'</urlset>\n')
print('ok')
