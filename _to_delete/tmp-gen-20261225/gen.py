import re, json, os, sys, html
ROOT = sys.argv[1]
GEN = os.path.join(ROOT, '_to_delete', 'tmp-gen-20261225')
DATE = '2026-12-25'
DATE_JA = '2026年12月25日'

SRC={
 'report':('https://support.google.com/webmasters/answer/7440203?hl=ja','ページ インデックス登録レポート｜Search Console ヘルプ'),
 'crawl':('https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors?hl=ja','Google 検索のクロールエラーのトラブルシューティング｜Google 検索セントラル'),
 'blog':('https://developers.google.com/search/blog/2011/05/do-404s-hurt-my-site?hl=ja','404 エラーがサイトに与える悪影響｜Google 検索セントラル ブログ'),
 'inspect':('https://support.google.com/webmasters/answer/9012289?hl=ja','URL 検査ツール｜Search Console ヘルプ'),
 'wp':('https://ja.wordpress.org/support/article/common-wordpress-errors/','WordPress の一般的なエラー｜WordPress.org 日本語'),
 'redirect':('https://developers.google.com/search/docs/crawling-indexing/301-redirects?hl=ja','リダイレクトと Google 検索｜Google 検索セントラル'),
 'move':('https://developers.google.com/search/docs/advanced/crawling/what-is-site-move?hl=ja','サイトを移転する方法｜Google 検索セントラル'),
 'meta':('https://transparency.meta.com/ja-jp/features/explaining-ranking/ig-stories/','InstagramストーリーズのAIシステム｜Meta 透明性センター'),
 'rank':('https://about.instagram.com/blog/announcements/instagram-ranking-explained','Instagram Ranking Explained｜Instagram'),
 'plus':('https://webtan.impress.co.jp/n/2026/06/08/52761','Metaが「Instagram」の有料プラン「Instagram Plus」を日本でも提供、月額319円｜Web担当者Forum'),
 'viewer':('https://help.instagram.com/iphone-app/202055156863605/?locale=ja_JP','自分のInstagramストーリーズを見た人を確認する方法｜Instagramヘルプセンター'),
 'r29':('https://www.refinery29.com/en-gb/instagram-stories-viewers-ranking','Instagram Storiesの閲覧者の並びに関する記事（英語）｜Refinery29'),
 'appllio':('https://appllio.com/instagram-story-browsing-order','【インスタグラム】ストーリー閲覧者リストの順番は「見た順」なのか｜アプリオ'),
 'mute':('https://about.instagram.com/ja-jp/blog/tips-and-tricks/restrict-mute-block-report-guide','Instagramでの制限、ミュート、ブロック、報告の違い｜Instagram'),
}
def src(m):
    u,n=SRC[m.group(1)]
    return '（出典：<a href="%s" target="_blank" rel="noopener">%s</a>）'%(u,n)

ARTS = [
 dict(file='a1.html', cat='seo', tpl='column/seo/duplicate-without-user-selected-canonical/index.html', slug='not-found-404-search-console',
   title='「見つかりませんでした（404）」の対処と放置の判断',
   h1='「見つかりませんでした（404）」の<br/>対処と放置の判断',
   desc='Search Consoleの「見つかりませんでした（404）」を、放置してよいものと直すべきものに分ける手順を解説。順位への影響、参照元とサイトマップの調べ方、戻す・301で転送する・404のままにするの選び方、トップページへの一括転送など避けたい直し方、件数が減らないときの待ち方を公式情報をもとに整理します。',
   tags=['SEO','Search Console','404エラー'],
   faq=[
    ('「見つかりませんでした（404）」は放置しても大丈夫ですか？','不要になって削除したページや、見覚えのないURLなら放置して問題ありません。Googleは、存在しないページが404を返すのは想定内で、サイト全体の登録や順位に影響しないと説明しています。今も必要なページ、URLを変えたページ、自社のリンクやサイトマップに残っているURLだけは直してください。'),
    ('404のURLは、すべてトップページへ転送すればよいですか？','おすすめしません。無関係なページへの転送は、Googleにソフト404として扱われます。来た人も、探していた情報が見つからず混乱します。転送するのは、内容が同等の代わりのページがあるURLだけにしてください。'),
    ('存在した覚えのないURLが404に出ています。不正アクセスですか？','404を返しているだけなら、多くは心配いりません。リンクの書き間違いや、Googleが文字列をURLとして読み取った場合にも出ます。そのURLが実際に開けて、知らない内容が表示される場合は改ざんの可能性があるため、「セキュリティの問題」を確認し、制作会社やサーバー会社に連絡してください。'),
    ('404と410は、どちらを返すべきですか？','どちらでもかまいません。Googleはインデックス登録において、404と410を同じように扱うと説明しています。410のほうが、その後にGoogleが確認しに来る頻度は下がるのが普通ですが、一般的な会社のサイトで設定を変えてまで使う必要はほとんどありません。'),
    ('直したのに、404の件数が減らないのはなぜですか？','レポートは、Googleが前回読みに来た時点の結果だからです。URL検査の「公開URLをテスト」で問題がなければ、次に読みに来るまで待ちます。404のままでよいURLが一覧に残っている場合、件数は0にはなりません。'),
   ],
   related=['seo/soft-404-search-console-fix','seo/page-with-redirect-search-console','web-marketing/website-renewal-inquiries-dropped'],
 ),
 dict(file='a2.html', cat='sns-marketing', tpl='column/sns-marketing/instagram-comment-count-mismatch/index.html', slug='instagram-story-order-changed',
   title='インスタのストーリーの順番が変わった原因と見方',
   h1='インスタのストーリーの<br/>順番が変わった原因と見方',
   desc='インスタ（Instagram）のストーリーの順番が変わった原因を、画面上部の並びと閲覧者リストの並びに分けて解説。Metaの公式説明で分かること・分からないこと、新しい順に見る方法、仕様か不具合かの確かめ方、企業アカウントがフォロワーの画面で前に出るためにできることを整理します。',
   tags=['SNS運用','Instagram','ストーリーズ'],
   faq=[
    ('ストーリーの順番が急に変わったのは、不具合ですか？','並びが入れ替わっただけなら、仕様と考えてください。Metaの公式ページでは、ストーリーズは見る人の関心が高いと予測した順に並び、その手がかりは頻繁に変わると説明されています。読み込めない、全員分が消えたという場合は、アプリの更新と再起動を試してください。'),
    ('閲覧者リストの一番上にいる人は、何度も見ている人ですか？','そうとは言い切れません。公式ヘルプには、閲覧者リストの並び順の決まり方が書かれていません。順番から相手の気持ちや見た回数を判断せず、返信やスタンプの反応を目安にしてください。'),
    ('ストーリーを新しい順に並べることはできますか？','画面上部の並びそのものは変えられませんが、ホーム画面の「フォロー中」を開くと、フォローしているアカウントのストーリーズを新しい順に見られます。親しい友達リストのアカウントから順に表示されます。人によっては、この機能を使えない場合があります。'),
    ('特定の人のストーリーが後ろに下がりました。ミュートされたのでしょうか？','相手のミュートは、あなたの画面の並びとは関係ありません。並びは、あなたがそのアカウントのストーリーを見た回数や反応などから決まります。しばらく見ていなかった、別の人とのやり取りが増えた、といった変化で後ろに下がることがあります。'),
    ('企業アカウントのストーリーを、フォロワーの先頭に固定できますか？','固定する機能は、公式の案内には見当たりません。有料プランのInstagram Plusには、友達の画面で優先的に表示する機能がありますが、先頭への固定を約束するものではありません。返信やスタンプで反応してもらえる投稿を続けることが基本です。'),
   ],
   related=['sns-marketing/instagram-story-views-sudden-drop','sns-marketing/instagram-story-views-viewers-mismatch','sns-marketing/instagram-inquiry-funnel'],
 ),
]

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
    body=body.replace('{FAQ}',faq_html(a['faq'])).replace('{RELATED}',related_html(a['related'])).replace('{AUTHOR}',AUTHOR)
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
