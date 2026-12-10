import re, json, os, sys
ROOT = os.path.expanduser('~/mnt/corp-site')
DATE = '2026-12-10'
DATE_JP = '2026年12月10日'

def title_of(rel):
    t = open(os.path.join(ROOT, 'column', rel, 'index.html'), encoding='utf-8').read()
    m = re.search(r'<title>(.*?)</title>', t)
    return m.group(1).replace(' | LnX合同会社', '').replace(' | LnX', '').strip()

def build(d):
    tpl = open(os.path.join(ROOT, 'column', d['template'], 'index.html'), encoding='utf-8').read()
    url = f"https://lnx.co.jp/column/{d['cat']}/{d['slug']}/"
    full = d['title'] + ' | LnX合同会社'
    desc = d['desc']
    # head meta block
    i0 = tpl.index('<title>'); i1 = tpl.index('<meta content="width=device-width')
    head = f'''<title>{full}</title>
<!-- SEO: canonical / OGP -->
<link rel="canonical" href="{url}"/>
<meta property="og:type" content="article"/>
<meta property="og:title" content="{full}"/>
<meta property="og:description" content="{desc}"/>
<meta property="og:url" content="{url}"/>
<meta property="og:image" content="https://lnx.co.jp/assets/img/ogp.webp"/>
<meta property="og:site_name" content="LnX合同会社"/>
<meta property="og:locale" content="ja_JP"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:title" content="{full}"/>
<meta name="twitter:description" content="{desc}"/>
<meta name="twitter:image" content="https://lnx.co.jp/assets/img/ogp.webp"/>
<meta content="{desc}" name="description"/>
'''
    tpl = tpl[:i0] + head + tpl[i1:]
    # JSON-LD
    j0 = tpl.index('<script type="application/ld+json">'); j1 = tpl.index('</head>')
    art = {"@context": "https://schema.org", "@type": "Article", "headline": d['title'], "description": desc, "url": url,
           "datePublished": DATE, "dateModified": DATE,
           "author": {"@type": "Organization", "name": "LnX合同会社", "url": "https://lnx.co.jp"},
           "publisher": {"@type": "Organization", "name": "LnX合同会社", "url": "https://lnx.co.jp", "logo": {"@type": "ImageObject", "url": "https://lnx.co.jp/assets/img/logo.webp"}},
           "mainEntityOfPage": {"@type": "WebPage", "@id": url}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "TOP", "item": "https://lnx.co.jp/"},
        {"@type": "ListItem", "position": 2, "name": "コラム", "item": "https://lnx.co.jp/column/"},
        {"@type": "ListItem", "position": 3, "name": d['catname'], "item": f"https://lnx.co.jp/column/{d['cat']}/"},
        {"@type": "ListItem", "position": 4, "name": d['title'], "item": url}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d['faq']]}
    ld = ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False, indent=2) + '</script>' for x in (art, bc, faq))
    tpl = tpl[:j0] + ld + '\n' + tpl[j1:]
    # hero
    h0 = tpl.index('<section class="article-hero">'); h1 = tpl.index('</section>', h0) + len('</section>')
    tags = ''.join(f'<span class="article-hero__tag">{t}</span>' for t in d['tags'])
    hero = f'''<section class="article-hero">
<div class="article-wrap">
<nav class="article-breadcrumb" aria-label="パンくずリスト">
<a href="../../../">TOP</a>
<span class="sep">/</span>
<a href="../../../column/">コラム</a>
<span class="sep">/</span>
<a href="../../../column/{d['cat']}/">{d['catname']}</a>
<span class="sep">/</span>
<span class="cur">{d['title']}</span>
</nav>
<p class="article-hero__kicker"><span></span>{d['catname']}</p>
<h1 class="article-hero__title">{d['h1']}</h1>
<div class="article-hero__meta">
<time datetime="{DATE}">{DATE_JP}</time>
{tags}
</div>
</div>
</section>'''
    tpl = tpl[:h0] + hero + tpl[h1:]
    # body
    b0 = tpl.index('<article class="article-body">'); b1 = tpl.index('</aside>') + len('</aside>')
    toc = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in d['toc'])
    lead = ''.join(f'<li>{x}</li>' for x in d['lead'])
    faqhtml = '\n'.join(f'<details class="article-faq__item"><summary><span class="faq-q-badge">Q</span>{q}</summary><div class="article-faq__body"><p>{a}</p></div></details>' for q, a in d['faq'])
    rel = '\n'.join(f'<li style="border: 1px solid rgba(15,23,42,.08); border-radius: 12px; padding: 14px 16px; background: rgba(255,255,255,.96);"><a href="https://lnx.co.jp/column/{r}/" style="font-size: 14px; font-weight: 700; color: rgba(15,23,42,.80); text-decoration: none;">→ {title_of(r)}</a></li>' for r in d['related'])
    lab, ctitle, href, btn = d['cta']
    body = f'''<article class="article-body">
<div class="lead-box">
<p class="lead-box__title">この記事でわかること</p>
<ul>
{lead}
</ul>
</div>
{d['intro']}
<div class="highlight-card highlight-card--success">
<p><strong>結論：</strong>{d['conclusion']}</p>
</div>
<nav aria-label="目次" class="toc">
<p class="toc__title">目次</p>
<ol>
{toc}
</ol>
</nav>
{d['body']}
<h2 id="lnx-view">LnXの見解</h2>
{d['lnx']}

<div class="article-cta">
<p class="article-cta__label">{lab}</p>
<div class="article-cta__title">{ctitle}</div>
<a class="article-cta__btn" href="{href}">{btn}</a>
</div>

<h2 id="faq">よくある質問</h2>
<div class="article-faq">
{faqhtml}
</div>
<!-- 関連記事 -->
<div style="border-top: 1px solid rgba(15,23,42,.10); padding-top: 32px; margin-top: 40px;">
<p style="font-size: 13px; font-weight: 800; letter-spacing: .12em; color: var(--soft); margin-bottom: 14px;">関連記事</p>
<ul style="display: grid; gap: 10px; padding: 0; list-style: none; margin: 0;">
{rel}
</ul>
</div>
<!-- 著者 -->
<div class="article-author">
<div class="article-author__icon">🧑‍💻</div>
<div>
<p class="article-author__name">LnX合同会社 編集部</p>
<p class="article-author__bio">中小企業向けのWeb集客・広告運用・SNS運用・AI活用を一気通貫で支援。現場の実務知見をもとに、実践的な情報を発信しています。</p>
</div>
</div>
</article>
</main>
<!-- サイドバー -->
<aside class="article-sidebar">
<div class="sidebar-card sidebar-toc">
<p class="sidebar-card__title">目次</p>
<ol>
{toc}
</ol>
</div>
</aside>'''
    tpl = tpl[:b0] + body + tpl[b1:]
    outdir = os.path.join(ROOT, 'column', d['cat'], d['slug'])
    os.makedirs(outdir, exist_ok=True)
    open(os.path.join(outdir, 'index.html'), 'w', encoding='utf-8').write(tpl)
    print('wrote', outdir)

exec(open(sys.argv[1], encoding='utf-8').read())
