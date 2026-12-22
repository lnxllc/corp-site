import re, json, os, sys, html
ROOT = sys.argv[1]
GEN = os.path.join(ROOT, '_to_delete', 'tmp-gen-20261222')
DATE = '2026-12-22'
DATE_JA = '2026年12月22日'

ARTS = [
 dict(file='a1.html', cat='lp-improvement', tpl='column/lp-improvement/lp-bounce-rate-high/index.html', slug='real-estate-website-no-inquiries',
   title='不動産会社のホームページに問い合わせが来ない原因',
   h1='不動産会社のホームページに<br/>問い合わせが来ない原因',
   desc='不動産会社のホームページに問い合わせが来ない原因を5つに分け、GA4とSearch Consoleで止まっている場所を確かめる手順を解説。ポータルサイトとの役割の違い、物件ページの鮮度とおとり広告の注意点、売却・管理ページの分け方、フォームの直し方、直す順番の目安まで整理します。',
   tags=['LP改善','不動産','問い合わせ'],
   faq=[
    ('ポータルサイトに載せていれば、自社ホームページは要りませんか？','必要です。不動産情報サイト事業者連絡協議会の2026年の調査では、物件情報の鮮度や正確性が信頼できる情報源として、不動産会社の自社ホームページが不動産情報サイトに次ぐ2位でした。物件はポータルサイトで集め、自社ホームページは会社の確認と売却・管理の相談の受け皿にする、という分け方が現実的です。'),
    ('物件数が少ない会社でも、ホームページから問い合わせは来ますか？','来る可能性はあります。物件数で比べられる「部屋探し」ではなく、対応エリアや担当者の経験で選ばれる売却・相続・賃貸管理の相談に力を入れてください。エリア名と相談内容を絞ったページを1つ作るところから始められます。'),
    ('成約済みの物件ページは、残しておいたほうが検索に有利ですか？','募集中の物件として見える形で残すのは避けてください。国土交通省は、成約済みの物件を速やかに削除せずインターネット広告などに掲載し続けることも、おとり広告に当たると示しています。取扱事例として載せたい場合は、募集中ではないことが分かる別のページに分け、所有者の許可を取ってください。'),
    ('ホームページをリニューアルすれば、問い合わせは増えますか？','原因が分からないままのリニューアルはおすすめしません。まずページの種類ごとの閲覧数と、フォームの到達数・送信数を確かめてください。見る人がいないことが原因なら、見た目を変えても問い合わせは増えません。'),
    ('問い合わせが来るまで、どのくらいの期間を見ればよいですか？','フォームや窓口の見直しは、もともと見られているページなら1〜2か月で変化を確かめられます。売却や管理のページを新しく作って検索から人を集める場合は、少なくとも3〜6か月を見込んでください。いずれも当社が実務で見ている目安です。'),
   ],
   related=['web-marketing/builder-website-no-inquiries','lp-improvement/ad-click-no-inquiry','web-marketing/meo-google-business-profile'],
 ),
 dict(file='a2.html', cat='sns-marketing', tpl='column/sns-marketing/instagram-account-not-in-search/index.html', slug='instagram-comment-count-mismatch',
   title='インスタのコメント数が合わない原因と確認手順',
   h1='インスタのコメント数が<br/>合わない原因と確認手順',
   desc='インスタ（Instagram）のコメント数と、見えているコメントの数が合わない原因を公式ヘルプをもとに解説。非表示のコメントも合計に含まれる仕様、返信の数え漏れ、制限・ブロック・削除の影響、自分で確かめる手順、キャンペーン集計や月次報告で数をそろえる方法を整理します。',
   tags=['SNS運用','Instagram','コメント'],
   faq=[
    ('コメント数は表示されているのに、開くとコメントが見えません。なぜですか？','非表示になっているコメントが数に含まれている可能性が高いです。Instagramの公式ヘルプには、非表示にしたコメントも合計コメント数にカウントされると書かれています。自分の投稿なら、コメント欄の一番下にある「非表示のコメントを見る」から確認できます。'),
    ('コメントを非表示にすると、相手に分かりますか？','分かりません。Instagramの公式ヘルプでは、非表示にしてもコメントした本人には知られないと説明されています。手動で非表示にしたコメントは、本人と投稿の持ち主にだけ見え、ほかの人には表示されません。'),
    ('ブロックを解除すれば、消えたコメントは戻りますか？','戻りません。公式ヘルプでは、ブロックするとその人の「いいね！」やコメントは自分の投稿から削除され、ブロックを解除しても復元されないと説明されています。数字や記録を残したい場合は、ブロックの前に内容を保存してください。'),
    ('自分がした返信も、コメント数に入りますか？','入ると考えてください。Metaの開発者向け資料では、APIで取得できるコメント数はコメントへの返信を含むと説明されています。報告で「お客様の反応」を示したいときは、自社の返信を除いた数を別に出すと誤解がありません。'),
    ('コメント数が急に減りました。アカウントに問題があるのでしょうか？','それだけで問題があるとは言えません。相手が削除した、担当者がブロックした、自動でコメントする不正なアカウントが整理された、といった理由で減ることがあります。多くの投稿で同時に見えなくなった場合は、コメントの設定が変わっていないかを確認してください。'),
   ],
   related=['sns-marketing/instagram-post-count-mismatch','sns-marketing/instagram-story-views-viewers-mismatch','sns-marketing/sns-risk-management-guideline'],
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
