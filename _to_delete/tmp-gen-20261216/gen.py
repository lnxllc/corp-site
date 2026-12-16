import re, json, os, sys, html
ROOT = sys.argv[1]
GEN = os.path.join(ROOT, '_to_delete', 'tmp-gen-20261216')
TPL = open(os.path.join(ROOT, 'column/seo/bing-not-indexed-fix/index.html'), encoding='utf-8').read()
DATE = '2026-12-16'
DATE_JA = '2026年12月16日'

ARTS = [
 dict(file='a1.html', cat='seo', catname='SEO/AIO', slug='search-console-ownership-verification-failed',
   title='サーチコンソールの所有権を確認できない原因と対処',
   h1='サーチコンソールの所有権を<br/>確認できない原因と対処',
   desc='Search Console（サーチコンソール）で所有権を確認できない・「所有権を証明できませんでした」と出るときの原因と対処。初めての登録、前任者や制作会社が所有者のまま、ある日確認が外れた、ドメインプロパティのDNSの4パターンでの見分け方、確認方法別のよくある原因、前の所有者を外す手順を解説します。',
   tags=['SEO/AIO','Search Console','所有権'],
   faq=[
    ('「所有権を証明できませんでした」と出るのはなぜですか？','選んだ確認方法の確認用ファイル・タグ・DNSレコードを、Googleが見つけられなかったためです。ファイルの置き場所や名前の違い、タグが&lt;head&gt;以外にある、アナリティクスやタグマネージャーの権限が自分のアカウントに無い、DNSの反映待ちといった原因がよくあります。エラーの文言で原因を絞り込みます。'.replace('&lt;','<').replace('&gt;','>')),
    ('前の担当者が登録したSearch Consoleを引き継ぐにはどうすればよいですか？','前の担当者や制作会社に、設定のユーザーと権限から自分を所有者として追加してもらうのが最短です。連絡がつかない場合でも、サイトやドメインを自社で管理できれば、自分の確認トークンを設置して確認済み所有者になれます。'),
    ('前の所有者を削除すれば引き継ぎは完了ですか？','権限を削除するだけでは不十分です。前の所有者の確認トークン（HTMLファイル・タグ・DNSレコード）がサイトに残っていると、その人が所有権を確認し直せるため、トークンも削除します。'),
    ('DNSで確認できないときは、どのくらい待てばよいですか？','Googleのヘルプでは、手動で追加したDNSレコードは配信開始まで最大2〜3日かかることがあり、見つからない場合は1〜2日待って再試行するよう案内しています。それでも見つからない場合は、DNSを管理している会社に設定場所を確認します。'),
    ('一度確認できたのに、また確認が外れることはありますか？','あります。Search Consoleは定期的に確認状況を見直しており、リニューアルなどで確認用のタグやファイルが消えると、通知のあと猶予期間を過ぎて権限が失われます。DNSでの確認も追加しておくと防ぎやすくなります。'),
   ],
   related=[('seo/search-console-sitemap-couldnt-fetch',None),('web-marketing/web-staff-resigned-ads-analytics-handover',None),('seo/indexing-not-registered-guide',None)],
 ),
 dict(file='a2.html', cat='web-marketing', catname='Webマーケ戦略', slug='referral-dependence-new-customer-acquisition',
   title='紹介頼みの集客から脱却する手順と最初の一手',
   h1='紹介頼みの集客から<br/>脱却する手順と最初の一手',
   desc='紹介だけで仕事が回ってきた会社が、紹介が減ったり先が読めなくなったりしたときに、紹介頼みの集客から脱却する手順。紹介が来ていた理由の棚卸し、紹介されていない人にも伝わるWeb上の情報の整え方、紹介元に近い層へ届く入口の選び方、最初の3か月の進め方と判断の目安を解説します。',
   tags=['Webマーケ戦略','新規集客','紹介'],
   faq=[
    ('紹介頼みの集客は悪いことですか？','悪いことではありません。紹介は信頼が先に立つため成約しやすく、費用もかかりにくい経路です。問題は紹介しか入口が無いことで、紹介元の事情で新規が止まったり、月ごとの件数を自社で調整できなかったりする点にあります。紹介は続けたまま、ほかの入口を足すのが基本です。'),
    ('紹介以外の集客は、何から始めればよいですか？','新しい手法より先に、これまでの紹介案件を5〜10件書き出し、誰がどんな相手に何を理由に紹介してくれたかを整理します。そのうえで、その理由がホームページで伝わるように直し、紹介元に近い層へ届く入口を1つだけ始めます。'),
    ('ホームページを直すだけで新規は増えますか？','ホームページは紹介されていない人が判断する材料なので重要ですが、見られなければ問い合わせは増えません。検索や広告、提携先など、ページまで来てもらう入口とセットで考えます。'),
    ('どのくらいの期間で成果を判断すればよいですか？','当社の目安は3か月です。検索から問い合わせを増やす入口は成果が出るまで時間がかかるため、3か月目は問い合わせの数だけでなく、反応のある言葉や相手が見えてきたか、商談・受注に進んだ件数で判断します。'),
    ('社内に集客の担当者がいなくても進められますか？','進められますが、本業が優先されて止まりやすい点に注意が必要です。やることを月1〜2時間に収まる単位に絞るか、整理と振り返りだけでも外部の手を借りると続けやすくなります。'),
   ],
   related=[('web-marketing/inquiries-plateau-causes',None),('web-marketing/existing-customer-revenue-design',None),('seo/company-name-search-not-showing',None)],
 ),
]

def faq_html(faq):
    out=[]
    for q,a in faq:
        out.append('<details class="article-faq__item"><summary><span class="faq-q-badge">Q</span>%s</summary><div class="article-faq__body"><p>%s</p></div></details>' % (html.escape(q,quote=False), html.escape(a,quote=False)))
    return '\n'.join(out)

LI='<li style="border: 1px solid rgba(15,23,42,.08); border-radius: 12px; padding: 14px 16px; background: rgba(255,255,255,.96);"><a href="https://lnx.co.jp/column/%s/" style="font-size: 14px; font-weight: 700; color: rgba(15,23,42,.80); text-decoration: none;">→ %s</a></li>'
def related_html(rel):
    lis=[]
    for path,_ in rel:
        t=open(os.path.join(ROOT,'column',path,'index.html'),encoding='utf-8').read()
        title=re.search(r'<title>(.*?)</title>',t,re.S).group(1).replace(' | LnX合同会社','').strip()
        lis.append(LI%(path,title))
    return ('<div style="border-top: 1px solid rgba(15,23,42,.10); padding-top: 32px; margin-top: 40px;">\n<p style="font-size: 13px; font-weight: 800; letter-spacing: .12em; color: var(--soft); margin-bottom: 14px;">関連記事</p>\n<ul style="display: grid; gap: 10px; padding: 0; list-style: none; margin: 0;">\n'+'\n'.join(lis)+'\n</ul>\n</div>')

# template parts
m_author=re.search(r'<div class="article-author">.*?</p>\s*</div>\s*</div>',TPL,re.S)
AUTHOR=m_author.group(0)
for a in ARTS:
    url='https://lnx.co.jp/column/%s/%s/'%(a['cat'],a['slug'])
    full=a['title']+' | LnX合同会社'
    body=open(os.path.join(GEN,a['file']),encoding='utf-8').read()
    body=body.replace('{FAQ}',faq_html(a['faq'])).replace('{RELATED}',related_html(a['related'])).replace('{AUTHOR}',AUTHOR)
    t=TPL
    t=re.sub(r'<title>.*?</title>','<title>%s</title>'%full,t,count=1)
    t=re.sub(r'<link rel="canonical" href="[^"]*"/>','<link rel="canonical" href="%s"/>'%url,t,count=1)
    t=re.sub(r'(<meta property="og:title" content=")[^"]*','\\g<1>'+full,t)
    t=re.sub(r'(<meta name="twitter:title" content=")[^"]*','\\g<1>'+full,t)
    t=re.sub(r'(<meta property="og:description" content=")[^"]*','\\g<1>'+a['desc'],t)
    t=re.sub(r'(<meta name="twitter:description" content=")[^"]*','\\g<1>'+a['desc'],t)
    t=re.sub(r'(<meta property="og:url" content=")[^"]*','\\g<1>'+url,t)
    t=re.sub(r'<meta content="[^"]*" name="description"/>','<meta content="%s" name="description"/>'%a['desc'],t,count=1)
    # JSON-LD
    art={"@context":"https://schema.org","@type":"Article","headline":a['title'],"description":a['desc'],"url":url,"datePublished":DATE,"dateModified":DATE,
         "author":{"@type":"Organization","name":"LnX合同会社","url":"https://lnx.co.jp"},
         "publisher":{"@type":"Organization","name":"LnX合同会社","url":"https://lnx.co.jp","logo":{"@type":"ImageObject","url":"https://lnx.co.jp/assets/img/logo.webp"}},
         "mainEntityOfPage":{"@type":"WebPage","@id":url}}
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"TOP","item":"https://lnx.co.jp/"},
        {"@type":"ListItem","position":2,"name":"コラム","item":"https://lnx.co.jp/column/"},
        {"@type":"ListItem","position":3,"name":a['catname'],"item":"https://lnx.co.jp/column/%s/"%a['cat']},
        {"@type":"ListItem","position":4,"name":a['title'],"item":url}]}
    fq={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q,ans in a['faq']]}
    ld=''.join('<script type="application/ld+json">%s</script>'%json.dumps(x,ensure_ascii=False,indent=2) for x in (art,bc,fq))
    t=re.sub(r'(<script type="application/ld\+json">.*?</script>)+',lambda m: ld,t,count=1,flags=re.S)
    # hero
    t=re.sub(r'<a href="../../../column/seo/">SEO/AIO</a>','<a href="../../../column/%s/">%s</a>'%(a['cat'],a['catname']),t,count=1)
    t=re.sub(r'<span class="cur">.*?</span>','<span class="cur">%s</span>'%a['title'],t,count=1)
    t=re.sub(r'<p class="article-hero__kicker"><span></span>.*?</p>','<p class="article-hero__kicker"><span></span>%s</p>'%a['catname'],t,count=1)
    t=re.sub(r'<h1 class="article-hero__title">.*?</h1>','<h1 class="article-hero__title">%s</h1>'%a['h1'],t,count=1,flags=re.S)
    t=re.sub(r'<time datetime="[^"]*">[^<]*</time>','<time datetime="%s">%s</time>'%(DATE,DATE_JA),t,count=1)
    t=re.sub(r'(<span class="article-hero__tag">[^<]*</span>)+',''.join('<span class="article-hero__tag">%s</span>'%x for x in a['tags']),t,count=1)
    # body
    t=re.sub(r'<article class="article-body">.*?</article>',lambda m:'<article class="article-body">\n'+body+'</article>',t,count=1,flags=re.S)
    # sidebar toc
    toc=re.search(r'<nav aria-label="目次" class="toc">.*?<ol>\s*(.*?)\s*</ol>',body,re.S).group(1)
    t=re.sub(r'(<div class="sidebar-card sidebar-toc">\s*<p class="sidebar-card__title">目次</p>\s*<ol>\s*).*?(\s*</ol>)',lambda m:m.group(1)+toc+m.group(2),t,count=1,flags=re.S)
    assert 'bing' not in t.lower().replace('bingbot',''), [x for x in re.findall(r'.{40}bing.{40}',t,re.I)][:5]
    d=os.path.join(ROOT,'column',a['cat'],a['slug']); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(t)
    print('wrote',d,len(t))
