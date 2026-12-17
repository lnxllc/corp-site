import re
def card(cat,catname,slug,title,desc):
    return ('          <a class="article-card" href="https://lnx.co.jp/column/%s/%s/">\n            <div class="article-card__head"><span class="article-card__tag">%s</span><p class="article-card__title">%s</p></div>\n            <div class="article-card__body"><p class="article-card__desc">%s</p><span class="article-card__arrow">記事を読む →</span></div>\n          </a>\n'%(cat,slug,catname,title,desc))
def meta(path):
    t=open(path,encoding='utf-8').read()
    return re.search(r'<title>(.*?) \| LnX',t).group(1), re.search(r'<meta content="([^"]*)" name="description"',t).group(1)
t1,d1=meta('column/analytics/ga4-direct-traffic-increase/index.html')
t2,d2=meta('column/ai-katsuyo/chatgpt-excel-not-reading/index.html')
c1=card('analytics','計測・GA4','ga4-direct-traffic-increase',t1,d1)
c2=card('ai-katsuyo','AI活用','chatgpt-excel-not-reading',t2,d2)
a_an_start='          <a class="article-card" href="https://lnx.co.jp/column/analytics/ga4-custom-event-not-showing/">'
a_ai='          <a class="article-card" href="https://lnx.co.jp/column/ai-katsuyo/chatgpt-departing-employee-account/">'
def after_card(t,start):
    i=t.find(start); assert i>0 and t.count(start)==1
    j=t.find('</a>\n',i)+len('</a>\n'); return j
p='column/analytics/index.html'; t=open(p,encoding='utf-8').read()
j=after_card(t,a_an_start); t=t[:j]+c1+t[j:]
assert t.count('記事 35本')==1; t=t.replace('記事 35本','記事 36本'); open(p,'w',encoding='utf-8').write(t)
p='column/ai-katsuyo/index.html'; t=open(p,encoding='utf-8').read()
assert t.count(a_ai)==1; t=t.replace(a_ai,c2+a_ai)
assert t.count('記事 49本')==1; t=t.replace('記事 49本','記事 50本'); open(p,'w',encoding='utf-8').write(t)
p='column/index.html'; t=open(p,encoding='utf-8').read()
j=after_card(t,a_an_start); t=t[:j]+c1+t[j:]
assert t.count(a_ai)==1; t=t.replace(a_ai,c2+a_ai)
def bump(t,pos,old,new):
    s=t.rfind('<span class="column-section__count">',0,pos); e=t.find('</span>',s)
    seg=t[s:e]; assert seg.endswith(old),seg
    return t[:s]+seg[:-len(old)]+new+t[e:]
t=bump(t,t.find(c1),'35本','36本'); t=bump(t,t.find(c2),'49本','50本')
assert t.count('368本のコラム')==3; t=t.replace('368本のコラム','370本のコラム')
open(p,'w',encoding='utf-8').write(t)
p='sitemap.xml'; t=open(p,encoding='utf-8').read()
add=''.join('  <url>\n    <loc>https://lnx.co.jp/column/%s/</loc>\n    <lastmod>2026-12-17</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n'%s for s in ['analytics/ga4-direct-traffic-increase','ai-katsuyo/chatgpt-excel-not-reading'])
assert t.rstrip().endswith('</urlset>')
t=t.rstrip()[:-len('</urlset>')]+add+'</urlset>\n'; open(p,'w',encoding='utf-8').write(t)
print('ok')
