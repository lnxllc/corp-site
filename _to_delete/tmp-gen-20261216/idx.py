import re
R='column/'
def card(cat,catname,slug,title,desc):
    return ('          <a class="article-card" href="https://lnx.co.jp/column/%s/%s/">\n            <div class="article-card__head"><span class="article-card__tag">%s</span><p class="article-card__title">%s</p></div>\n            <div class="article-card__body"><p class="article-card__desc">%s</p><span class="article-card__arrow">記事を読む →</span></div>\n          </a>\n'%(cat,slug,catname,title,desc))
def meta(path):
    t=open(path,encoding='utf-8').read()
    title=re.search(r'<title>(.*?) \| LnX',t).group(1)
    desc=re.search(r'<meta content="([^"]*)" name="description"',t).group(1)
    return title,desc
t1,d1=meta('column/seo/search-console-ownership-verification-failed/index.html')
t2,d2=meta('column/web-marketing/referral-dependence-new-customer-acquisition/index.html')
c1=card('seo','SEO/AIO','search-console-ownership-verification-failed',t1,d1)
c2=card('web-marketing','Webマーケ戦略','referral-dependence-new-customer-acquisition',t2,d2)
anchor_seo='          <a class="article-card" href="https://lnx.co.jp/column/web-marketing/ai-search-llmo-guide/">\n            <div class="article-card__head"><span class="article-card__tag">SEO/AIO</span>'
anchor_wm='          <a class="article-card" href="https://lnx.co.jp/column/web-marketing/google-reviews-disappeared-store/">'
# seo index
p='column/seo/index.html'; t=open(p,encoding='utf-8').read()
assert t.count(anchor_seo)==1; t=t.replace(anchor_seo,c1+'\n'+anchor_seo)
assert t.count('記事 68本')==1; t=t.replace('記事 68本','記事 69本')
open(p,'w',encoding='utf-8').write(t)
# wm index
p='column/web-marketing/index.html'; t=open(p,encoding='utf-8').read()
assert t.count(anchor_wm)==1; t=t.replace(anchor_wm,c2+anchor_wm)
assert t.count('記事 65本')==1; t=t.replace('記事 65本','記事 66本')
open(p,'w',encoding='utf-8').write(t)
# column index
p='column/index.html'; t=open(p,encoding='utf-8').read()
i=t.find(anchor_seo); j=t.find(anchor_seo,i+1)
assert i>0 and j>i
# seo section: first occurrence is in seo section (line ~589)
t=t[:i]+c1+'\n'+t[i:]
k=t.find(anchor_wm); assert k>0 and t.count(anchor_wm)==1
t=t[:k]+c2+t[k:]
# section counts: find the count span preceding each section
def bump(t,pos,old,new):
    s=t.rfind('<span class="column-section__count">',0,pos)
    e=t.find('</span>',s)
    seg=t[s:e]; assert seg.endswith(old),seg
    return t[:s]+seg[:-len(old)]+new+t[e:]
i=t.find(c1); t=bump(t,i,'68本','69本')
k=t.find(c2); t=bump(t,k,'65本','66本')
assert t.count('365本のコラム')==3; t=t.replace('365本のコラム','367本のコラム')
open(p,'w',encoding='utf-8').write(t)
# sitemap
p='sitemap.xml'; t=open(p,encoding='utf-8').read()
add=''.join('  <url>\n    <loc>https://lnx.co.jp/column/%s/</loc>\n    <lastmod>2026-12-16</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n'%s for s in ['seo/search-console-ownership-verification-failed','web-marketing/referral-dependence-new-customer-acquisition'])
assert t.rstrip().endswith('</urlset>')
t=t.rstrip()[:-len('</urlset>')]+add+'</urlset>\n'
open(p,'w',encoding='utf-8').write(t)
print('ok')
