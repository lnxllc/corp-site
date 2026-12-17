import re, json, os, sys, html
ROOT = sys.argv[1]
GEN = os.path.join(ROOT, '_to_delete', 'tmp-gen-20261217')
DATE = '2026-12-17'
DATE_JA = '2026年12月17日'

ARTS = [
 dict(file='a1.html', cat='analytics', tpl='column/analytics/ga4-total-row-sum-mismatch/index.html', slug='ga4-direct-traffic-increase',
   title='GA4のDirectが急に増えた原因と確認手順',
   h1='GA4のDirectが<br/>急に増えた原因と確認手順',
   desc='GA4のDirect（(direct)/(none)）が急に増えたときの原因と確認手順。Directは「参照元が分からない訪問」の集まりです。UTMの無いリンク、アプリ内ブラウザ、リダイレクト、広告のリンク設定、サイト変更、botなど原因7つの見分け方と、原因別の直し方、様子を見てよい増え方の目安を解説します。',
   tags=['GA4','計測','Direct'],
   faq=[
    ('GA4のDirectが増えたのは、指名検索やリピーターが増えたからですか？','そうとは限りません。GA4のDirectは、リファラーもUTMなどのキャンペーン情報も無かった訪問をまとめたものです。UTMの無いリンクやアプリ内ブラウザ、リダイレクトで流入元が分からなくなった訪問も含まれます。問い合わせや回遊も同じように増えているかを見て判断します。'),
    ('Directが増えた原因を最短で調べるには、どこを見ればよいですか？','まず日別の推移で増え始めた日を特定し、その日に配信・配布・広告の入稿・サイトの変更が無かったかを確かめます。次にDirectのセッションをランディングページ、デバイス、ブラウザ、国別に分けて見ると、多くの原因は絞り込めます。'),
    ('LINEやメルマガからの流入がDirectになってしまいます。どうすればよいですか？','配信するリンクにUTMパラメータを付けてください。utm_sourceにline、utm_mediumにsocialやemailのように、社内で決めた書き方にそろえると、GA4で配信ごとの流入を分けて確認できます。'),
    ('設定を直せば、過去のDirectも正しい流入元に変わりますか？','変わりません。直した日以降のデータから反映されます。直した日を記録しておき、その前後で数字を単純に比べないようにしてください。'),
    ('Directの割合は何%くらいなら正常ですか？','公式の基準はありません。業種やサイトの使われ方で大きく変わるため、割合そのものより、急な増え方と、ほかのチャネルが同じ日に減っていないかを確認するほうが役に立ちます。'),
   ],
   related=['analytics/utm-parameter-guide','analytics/ga4-unassigned-traffic','analytics/ga4-china-bot-traffic-spike'],
 ),
 dict(file='a2.html', cat='ai-katsuyo', tpl='column/ai-katsuyo/copilot-internal-files-overshared/index.html', slug='chatgpt-excel-not-reading',
   title='ChatGPTにExcelを読み込めない・一部しか読まない原因',
   h1='ChatGPTにExcelを読み込めない・<br/>一部しか読まない原因',
   desc='ChatGPTにExcelを読み込めない、読み込めても一部の行しか分析しない、数字が合わないときの原因と対処。ファイルの大きさや回数の上限、プラン・設定、結合セルや複数の表などExcelの作りの問題を症状別に切り分け、読みやすいExcelに整える手順と、数字の検証方法、社内データを渡す前の注意点を解説します。',
   tags=['AI活用','ChatGPT','Excel'],
   faq=[
    ('ChatGPTで読み込めるExcelの大きさに上限はありますか？','あります。OpenAIのヘルプでは、CSVやスプレッドシートのファイルサイズの上限は、1行あたりの大きさにもよりますが約50MBとされています。上限内でも、数式が多い、表が複雑といった理由で全体を分析できないことがあります。'),
    ('無料プランでもExcelをアップロードできますか？','できます。ただしOpenAIのヘルプでは、無料プランのファイルのアップロードは1日3ファイルまでとされています。上限に達した場合は、表示された時刻まで待ってから試してください。'),
    ('読み込めたのに、最初のシートしか見てくれません。','シート名を指定して「〇〇シートを使って」と頼むか、分析に使うシートだけを残したファイルを渡してください。1つのシートに複数の表がある場合も、表ごとにシートやファイルを分けると読み取りが安定します。'),
    ('ChatGPTが出した合計がExcelと合いません。なぜですか？','小計や合計の行まで1件のデータとして数えている、「円」や「-」が混ざった列が数値として扱われていない、といった原因が多いです。読み込んだ行数と列名を一覧にしてもらい、Excel側の行数や合計と照らし合わせて確かめてください。'),
    ('会社の顧客リストをChatGPTに渡しても大丈夫ですか？','社内のルールと、使っているプランのデータの扱いを確認してから判断してください。分析に不要な氏名や連絡先の列は、渡す前に消すか記号に置き換えるのが安全です。個別の判断が必要な場合は、弁護士等の専門家にご確認ください。'),
   ],
   related=['ai-katsuyo/chatgpt-pdf-not-reading','ai-katsuyo/chatgpt-csv-mojibake','ai-katsuyo/chatgpt-calculation-errors-business'],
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
