import os, json, shutil, html, re, hashlib
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data.py')).read())
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'site'); SRC=os.path.join(HERE,'src')
E=html.escape
V=hashlib.md5(open(SRC+'/styles.css','rb').read()+open(SRC+'/script.js','rb').read()).hexdigest()[:8]
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Barlow:wght@400;500;600;700&family=Barlow+Condensed:wght@500;600;700&display=swap" rel="stylesheet">'
def mark(pre,cls="mark"): return f'<img class="{cls}" src="{pre}img/logo-emblem.svg" alt="" width="48" height="56" decoding="async">'
def img(k,pre,eager=False,sizes="(max-width:760px) 92vw, 50vw",cls=""):
    lz='fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img{" class="+chr(34)+cls+chr(34) if cls else ""} src="{pre}img/{k}-800.webp" srcset="{pre}img/{k}-800.webp 800w, {pre}img/{k}-1600.webp 1600w" sizes="{sizes}" alt="{E(ALT[k])}" {lz} decoding="async">'
def nav(pre,cur):
    links=[("Services","services/"),("Piling Wraps","services/piling-wraps/"),("SnapJackets","services/concrete-snapjackets/"),("Our Work","gallery/"),("Reviews","reviews/"),("About","about/"),("FAQ","faq/"),("Contact","contact/")]
    li=''.join(f'<a href="{pre}{h}"{" aria-current=page" if cur==h else ""}>{t}</a>' for t,h in links)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="meter" aria-hidden="true"><i></i></div>
<header class="hdr"><div class="wrap hdr-in"><a class="brand" href="{pre or "./"}" aria-label="{NAME} home">{mark(pre)}<span><b>DOCK ON!</b><em>Piling Wraps &amp; Repair</em></span></a>
<nav class="nav" aria-label="Main">{li}</nav>
<a class="btn call" href="tel:{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.2 15.2 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="currentColor"/></svg><span>{PHONE}</span></a>
<button class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><i></i><i></i></button></div>
<div id="mnav" class="mnav" hidden>{li}<a class="btn call" href="tel:{TEL}">Call {PHONE}</a></div></header>'''
def foot(pre):
    so=' · '.join(f'<a href="{u}" rel="noopener">{k}</a>' for k,u in SOCIAL.items())
    return f'''<footer class="foot"><div class="wrapline" aria-hidden="true"></div><div class="wrap fgrid">
<div><a class="brand big" href="{pre or "./"}"><img class="flogo" src="{pre}img/logo-full.svg" alt="Dock On! logo" width="150" height="155" loading="lazy"></a><p>Veteran-owned dock piling protection and restoration in Northeast Florida: piling wraps and concrete SnapJackets.</p><p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>{ADDR}</p><p class="soc">{so}</p></div>
<div><h2>Services</h2><ul><li><a href="{pre}services/">All services</a></li><li><a href="{pre}services/piling-wraps/">Piling wraps</a></li><li><a href="{pre}services/concrete-snapjackets/">Concrete SnapJackets</a></li><li><a href="{pre}gallery/">Our work</a></li></ul></div>
<div><h2>Company</h2><ul><li><a href="{pre}about/">About</a></li><li><a href="{pre}reviews/">Reviews</a></li><li><a href="{pre}faq/">FAQ</a></li><li><a href="{pre}contact/">Contact</a></li><li><a href="{pre}contact/#quote">Request a quote</a></li></ul></div>
<div><h2>Hours</h2><ul class="hrs"><li><span>Every day</span><span>Open 24 hours</span></li></ul><p>Call or text {PHONE}</p></div></div>
<div class="tidefoot" aria-hidden="true"><svg viewBox="0 0 1440 80" preserveAspectRatio="none"><path d="M0 40 Q 90 10 180 40 T 360 40 T 540 40 T 720 40 T 900 40 T 1080 40 T 1260 40 T 1440 40 V80 H0Z"/></svg></div>
<p class="wrap fine">© {NAME} · Design preview by RGWebD · <span class="egg-hint">Psst: type <kbd>wrap</kbd></span></p></footer>
<nav class="mbar" aria-label="Quick contact"><a href="tel:{TEL}">Call</a><a href="sms:{TEL}">Text</a><a href="{pre}contact/#quote" class="q">Get a quote</a></nav>'''
def ld_biz(pre):
    return {"@context":"https://schema.org","@type":["HomeAndConstructionBusiness","LocalBusiness"],"@id":BASE+"#biz","name":NAME,"url":BASE,"telephone":"+1-904-826-9179","email":EMAIL,
     "image":BASE+"img/underdock-1600.webp","logo":BASE+"img/logo-full.svg","description":"Veteran-owned dock piling protection and restoration in Northeast Florida, installing piling wraps and concrete SnapJackets.",
     "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},
     "areaServed":"Northeast Florida",
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:59"}],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":RCOUNT},
     "review":[{"@type":"Review","author":{"@type":"Person","name":n},"reviewBody":t,"reviewRating":{"@type":"Rating","ratingValue":5}} for n,w,t,_ in REVIEWS],
     "sameAs":list(SOCIAL.values())+[GMAPS]}
def faq_ld(faqs): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
def crumbs_ld(items): return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items)]}
PAGES=[]
def page(path,title,desc,body,lds,cur="",ogimg="underdock",home=False):
    depth=path.count('/'); pre='../'*depth
    assert 46<=len(title)<=62,(path,len(title),title); assert 115<=len(desc)<=155,(path,len(desc),desc)
    canon=BASE+path
    ld=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in lds)
    intro='''<div class="intro" hidden aria-hidden="true"><div class="i-wrap"></div><img src="__P__img/logo-full.svg" alt="" width="220" height="228"><p>WRAP 'EM OR LOSE 'EM</p></div>'''.replace('__P__',pre) if home else ''
    h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}img/{ogimg}-1600.webp"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b0b0c"><link rel="icon" href="{pre}img/favicon.svg" type="image/svg+xml">{FONTS}<link rel="stylesheet" href="{pre}styles.css?v={V}">{ld}</head>
<body class="{"home" if home else "inner"}">{intro}{nav(pre,cur)}<main id="main">{body.replace("__P__",pre)}</main>{foot(pre)}<script src="{pre}script.js?v={V}" defer></script></body></html>'''
    PAGES.append((path,h))
def sec_h(k,t,sub=""): return f'<div class="sh"><p class="kick">{k}</p><h2>{t}</h2>{f"<p class=lede>{sub}</p>" if sub else ""}</div>'
def frame(keys,pre,label="Dock piling photos",big=False):
    sl=''.join(f'<div class="fs{" on" if i==0 else ""}">{img(k,pre,eager=(i==0 and big),sizes="(max-width:760px) 92vw, 46vw")}</div>' for i,k in enumerate(keys))
    ar=lambda d,p,l: f'<button type="button" class="f-b" data-fnav="{d}" aria-label="{l}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{p}" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button>'
    ctl=f'<div class="f-ctl">{ar(-1,"M15 5l-7 7 7 7","Previous photo")}<div class="f-nails" aria-hidden="true">{"".join("<i></i>" for _ in keys)}</div>{ar(1,"M9 5l7 7-7 7","Next photo")}</div>' if len(keys)>1 else ''
    nails=''.join(f'<i style="top:{t}%"></i>' for t in (8,24,40,56,72,88))
    return f'<div class="frame{" big" if big else ""}" data-frame role="region" aria-roledescription="carousel" aria-label="{E(label)}"><div class="p-top" aria-hidden="true"><i></i><i></i><i></i></div><div class="p-col"><span class="p-seam l" aria-hidden="true">{nails}</span><div class="f-win">{sl}<div class="f-sheen" aria-hidden="true"></div><div class="f-water" aria-hidden="true"></div></div><span class="p-seam r" aria-hidden="true">{nails}</span></div>{ctl}</div>'
def faq_block(faqs):
    return '<div class="faqs">'+''.join(f'<details class="fq"><summary><h3>{E(q)}</h3><span aria-hidden="true"></span></summary><p>{E(a)}</p></details>' for q,a in faqs)+'</div>'
def stars(): return '<span class="stars" aria-hidden="true"><span>★★★★★</span><span style="width:100%">★★★★★</span></span>'
def review_cards(rs):
    return '<div class="rv-grid">'+''.join(f'<figure class="rv"><blockquote class="rq"><p>{E(t)}</p></blockquote><figcaption><b>{E(n)}</b><span>Google review · {w}</span></figcaption></figure>' for n,w,t,_ in rs)+'</div>'
def quote_form(pre,sel=""):
    opts=''.join(f'<option{" selected" if s["slug"]==sel else ""}>{s["name"]}</option>' for s in SERVICES)+'<option>Not sure, need an assessment</option>'
    return f'''<form class="qf" id="quote" data-quote novalidate><div class="qf-h"><p class="kick">Request a quote</p><h2>Tell us about your dock</h2><p>Send your details and it opens a ready-to-send email to Dock On! Prefer to talk? Call <a href="tel:{TEL}">{PHONE}</a>.</p></div>
<label>Your name<input name="name" autocomplete="name" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
<label>Service<select name="service">{opts}</select></label>
<label>Dock city<input name="city" autocomplete="address-level2" placeholder="e.g. St Johns"></label>
<label class="wide">About your pilings<textarea name="msg" rows="4" placeholder="Number of pilings, what you've noticed, questions…"></textarea></label>
<div class="qf-b wide"><button class="btn glow" type="submit" data-via="mail">Email my quote request</button><button class="btn ghost" type="submit" data-via="sms">Text it instead</button></div><p class="qf-note wide" aria-live="polite"></p></form>'''
def cta(pre,t,sub):
    return f'''<section class="cta"><div class="cta-water" aria-hidden="true"></div><div class="wrap cta-in"><img class="cta-logo" src="{pre}img/logo-emblem.svg" alt="" width="90" height="105" loading="lazy"><p class="kick">Wrap 'em or lose 'em</p><h2>{t}</h2><p>{sub}</p><div class="ctas"><a class="btn glow xl" href="{pre}contact/#quote">Request a quote</a><a class="btn ghost xl" href="tel:{TEL}">Call {PHONE}</a></div></div></section>'''
def phero(pre,kick,h1,answer,ph,extra="",keys=None):
    return f'''<section class="ph"><div class="ph-sky" aria-hidden="true"><canvas class="bubbles" aria-hidden="true"></canvas></div><div class="wrap ph-g"><div class="ph-c"><p class="kick">{kick}</p><h1>{h1}</h1><p class="answer speak">{answer}</p><div class="ctas"><a class="btn glow" href="{pre}contact/#quote">Request a quote</a><a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a></div>{extra}</div><div class="ph-p">{frame(keys or [ph],pre)}</div></div></section>'''
def bc(items,pre):
    return '<nav class="bc wrap" aria-label="Breadcrumb">'+' / '.join([f'<a href="{pre or "./"}">Home</a>']+[f'<a href="{pre}{u}">{n}</a>' if i<len(items)-1 else f'<span aria-current="page">{n}</span>' for i,(n,u) in enumerate(items)])+'</nav>'
def speak_ld(url,name): return {"@context":"https://schema.org","@type":"WebPage","name":name,"url":BASE+url,"speakable":{"@type":"SpeakableSpecification","cssSelector":[".speak","h1"]}}
def ba(pre,before,after,idp):
    return f'''<div class="ba" data-ba><div class="ba-after">{img(after,pre,sizes="(max-width:760px) 92vw, 40vw")}</div><div class="ba-before">{img(before,pre,sizes="(max-width:760px) 92vw, 40vw")}</div><div class="ba-line" aria-hidden="true"><span></span></div><label class="sr" for="{idp}">Drag to compare the piling before and after</label><input id="{idp}" class="ba-range" type="range" min="0" max="100" value="50" aria-label="Compare before and after"></div>'''
exec(open(os.path.join(HERE,'pages.py')).read()); exec(open(os.path.join(HERE,'pages_b.py')).read())
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
for path,h in PAGES:
    fp=os.path.join(OUT,path,'index.html') if path and not path.endswith('.html') else os.path.join(OUT,path or 'index.html')
    os.makedirs(os.path.dirname(fp),exist_ok=True); open(fp,'w').write(h)
shutil.copytree(os.path.join(HERE,'img'),os.path.join(OUT,'img'))
shutil.copy(SRC+'/styles.css',OUT); shutil.copy(SRC+'/script.js',OUT)
urls=[p for p,_ in PAGES if p!='404.html']
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{u}</loc></url>' for u in urls)+'</urlset>')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
open(OUT+'/.nojekyll','w').write('')
llms=f"""# {NAME}
> {NAME} is a veteran-owned dock piling protection and restoration business in Northeast Florida, installing UV-resistant HDPE piling wraps and concrete SnapJackets.

- Phone: {PHONE}
- Email: {EMAIL}
- Address: {ADDR}
- Mailing address: {POBOX}
- Hours: Open 24 hours
- Google rating: {RATING} from {RCOUNT} reviews
- Service area: Northeast Florida

## Services
""" + "\n".join(f"- [{s['name']}]({BASE}services/{s['slug']}/): {s['lead']}" for s in SERVICES) + f"\n\n## Pages\n- [Services]({BASE}services/)\n- [About]({BASE}about/)\n- [Our work]({BASE}gallery/)\n- [Reviews]({BASE}reviews/)\n- [FAQ]({BASE}faq/)\n- [Contact and quotes]({BASE}contact/)\n"
open(OUT+'/llms.txt','w').write(llms)
# checks
bad=re.compile(r'per their|from their site|their website|according to|please confirm|call to confirm|index\.html"|dockonpilingwraps\.com',re.I)
for path,h in PAGES:
    body=re.sub(r'<script type="application/ld\+json">.*?</script>','',h,flags=re.S)
    m=bad.search(body)
    assert not m,(path,m.group(0))
    assert body.count('<h1')==1,(path,'h1')
    txt=re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style|header|footer|nav)\b.*?</\1>','',body,flags=re.S))
    wc=len(txt.split())
    if path!='404.html': assert wc>=300,(path,wc)
    assert 'figcaption' not in body or 'rv' in body
print('built',len(PAGES),'pages v',V)
