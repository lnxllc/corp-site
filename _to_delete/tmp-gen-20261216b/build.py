import json, re, sys, os, html
base = sys.argv[1]  # corp-site root
gen = os.path.dirname(os.path.abspath(__file__))
slug = 'mid-career-recruitment-ad-strategy'
url = f'https://lnx.co.jp/column/advertising/{slug}/'
date = '2026-12-16'
title = '中途採用の広告戦略｜母数と採用人数から媒体を選ぶ'
h1a = '中途採用の広告戦略'
h1b = '欲しい人の母数と採用したい人数から、顕在層だけで足りるかを決める'
headline = f'{h1a}｜{h1b}'
desc = ('中途採用で応募が来ないときに、どの手段を使うかを「エリア・年齢・スキルで絞った欲しい人の母数」「採用したい人数」「競合の強さ」から決める考え方。'
        '求人媒体や人材紹介で会える顕在層だけで足りるかの見積もり方、看護・介護と営業職を例にした潜在層への広げ方と費用・面談数の試算、受け皿の設計までを、LnXの商談で出た数字をもとに整理します。')

faqs = [
 ('中途採用で広告を使うべきかどうか、どう判断すればいいですか？',
  'エリア・年齢・スキルや資格で絞った欲しい人の母数、採用したい人数、同じ人を取り合う競合の強さの3つを見積もって判断します。母数が大きく、採用したい人数が少なく、競合も強くなければ、求人媒体や人材紹介でいま転職先を探している人（顕在層）を取れば足ります。母数が小さい、採用したい人数が多い、競合が強い、のどれかに当てはまる場合は、Instagram広告などでまだ転職を考えていない人（潜在層）にも届ける必要があります。'),
 ('看護師や介護職の採用にもInstagram広告は使えますか？',
  '使えます。看護職・介護職は資格が必要で通勤できる範囲も限られるため、母数が小さく、病院・施設・人材紹介会社との取り合いになりやすい職種です。求人媒体で応募が来ない場合は、探している人が少ないことが原因と考え、Instagram広告でまだ転職を考えていない人に届けます。LnXが福祉施設のご相談でお出しした試算は、手数料込みで月30万〜35万円、月10面談前後、3か月で約30面談でした。'),
 ('営業職の中途採用で、年齢を絞って広告を出せますか？',
  '労働者の募集・採用で年齢を制限することは法令で原則禁止されており、Metaも国や地域によって求人広告の絞り込みを制限しています。また、設定した範囲の外にも配信が広がる仕組みがあるため、年齢を絞っても対象外の年代から応募が来ることがあります。配信の設定で絞るより、画像と文面で仕事内容・働き方・年収の伸び方をはっきり伝え、合う人が反応する形にするのが有効です。'),
 ('人材紹介をやめて広告に切り替えるべきですか？',
  'やめる必要はありません。人材紹介は顕在層に会う手段として残し、母数が小さい、紹介が少ない、辞退が多いといった不足分を、広告で潜在層から補う形が現実的です。面談何件で1人入社するかが分かれば、紹介手数料と広告で1人採用する費用を並べて比べられます。'),
 ('広告の効果は何か月で判断すればいいですか？',
  '3か月を目安にしています。Meta広告は配信先の学習に2〜3週間かかり、登録から面談までにも日数がかかるため、1か月目や直近の週は面談の数が少なく見えます。LINE登録の単価、登録から面談に進む割合、面談単価、面談から入社に進む割合の順に、結果が出そろった期間の数字で判断してください。'),
]
related = [
 ('https://lnx.co.jp/column/advertising/recruitment-ads-interview-cost/', '採用広告の面談単価｜紹介・イベントと比べる目安'),
 ('https://lnx.co.jp/column/advertising/recruitment-instagram-ads/', '採用のInstagram広告｜費用の目安と始め方'),
 ('https://lnx.co.jp/column/advertising/recruit-hr-ads/', '人材・採用領域の広告運用｜求職者集客の設計'),
 ('https://lnx.co.jp/column/lp-improvement/recruitment-lp-improvement/', '採用・人材系LPの改善ポイント｜応募数を増やす設計'),
]
LI = '<li style="border: 1px solid rgba(15,23,42,.08); border-radius: 12px; padding: 14px 16px; background: rgba(255,255,255,.96);"><a href="{u}" style="font-size: 14px; font-weight: 700; color: rgba(15,23,42,.80); text-decoration: none;">→ {t}</a></li>'

tpl = open(os.path.join(base, 'column/advertising/recruitment-ads-interview-cost/index.html'), encoding='utf-8').read()
body = open(os.path.join(gen, 'body.html'), encoding='utf-8').read()

faq_html = '\n'.join(f'''<details class="article-faq__item">
<summary>
<span class="faq-q-badge">Q</span>
              {q}
            </summary>
<div class="article-faq__body">
<p>{a}</p>
</div>
</details>''' for q, a in faqs)
body = body.replace('FAQ_ITEMS', faq_html).replace('RELATED_ITEMS', ''.join(LI.format(u=u, t=t) for u, t in related))

# ---- head ----
old_title = re.search(r'<title>(.*?)</title>', tpl).group(1)
t = tpl.replace(f'<title>{old_title}</title>', f'<title>{title} | LnX合同会社</title>', 1)
old_url = 'https://lnx.co.jp/column/advertising/recruitment-ads-interview-cost/'
old_ogt = re.search(r'<meta property="og:title" content="(.*?)"/>', t).group(1)
t = t.replace(old_ogt, f'{title}｜LnX合同会社')
old_desc = re.search(r'<meta property="og:description" content="(.*?)"/>', t).group(1)
t = t.replace(old_desc, desc)
# JSON-LD
blocks = re.findall(r'(<script type="application/ld\+json">)(.*?)(</script>)', t, re.S)
for pre, js, post in blocks:
    o = json.loads(js)
    if o['@type'] == 'Article':
        o.update(headline=headline, description=desc, url=url, datePublished=date, dateModified=date)
        o['mainEntityOfPage']['@id'] = url
    elif o['@type'] == 'BreadcrumbList':
        o['itemListElement'][3].update(name=headline, item=url)
    elif o['@type'] == 'FAQPage':
        o['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]
    t = t.replace(pre + js + post, pre + json.dumps(o, ensure_ascii=False, indent=2) + post, 1)
t = t.replace(old_url, url)
# ---- hero ----
old_bc = re.search(r'<span class="cur">(.*?)</span>', t).group(1)
t = t.replace(f'<span class="cur">{old_bc}</span>', f'<span class="cur">{headline}</span>', 1)
t = re.sub(r'<h1 class="article-hero__title">.*?</h1>', f'<h1 class="article-hero__title">{h1a}<br/>{h1b}</h1>', t, count=1, flags=re.S)
t = t.replace('<time datetime="2026-12-07">2026年12月7日</time>', '<time datetime="2026-12-16">2026年12月16日</time>', 1)
t = t.replace('<span class="article-hero__tag">Meta広告</span>', '<span class="article-hero__tag">中途採用</span>', 1)
# ---- body ----
s = t.index('<article class="article-body">') + len('<article class="article-body">')
e = t.index('</article>')
t = t[:s] + '\n' + body + t[e:]
# ---- sidebar toc ----
toc = re.search(r'<nav aria-label="目次" class="toc">.*?<ol>(.*?)</ol>', body, re.S).group(1)
items = ''.join(x.strip() for x in toc.strip().split('\n'))
t = re.sub(r'(<div class="sidebar-card sidebar-toc">\s*<p class="sidebar-card__title">目次</p>\s*<ol>\n).*?(\n</ol>)', lambda m: m.group(1) + items + m.group(2), t, count=1, flags=re.S)
assert 'recruitment-ads-interview-cost/"/>' not in t
out = os.path.join(base, f'column/advertising/{slug}')
os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(t)
print('written', len(t))
