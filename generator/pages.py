def svc_cards(pre):
    return '<div class="svc-grid">'+''.join(f'<a class="svc-c" href="{pre}services/{s["slug"]}/"><div class="svc-ph">{img(s["ph"],pre,sizes="(max-width:760px) 92vw, 46vw")}</div><p class="kick">Service</p><h3>{s["name"]}</h3><p>{s["lead"]}</p><span class="go">See how it works →</span></a>' for s in SERVICES)+'</div>'
HOME_FAQ=[
 ("What does Dock On! do?","Dock On! protects and restores dock pilings in Northeast Florida with UV-resistant HDPE piling wraps and concrete SnapJackets."),
 ("What is the difference between a piling wrap and a SnapJacket?","A piling wrap is a protective HDPE barrier for pilings. A SnapJacket is a PVC jacket secured around an existing piling and filled with concrete, which repairs existing damage."),
 ("Where is Dock On! located?","Dock On! is at 450 State Rd 13 N, St Johns, FL 32259, and serves Northeast Florida."),
 ("How do I get a quote?","Call (904) 826-9179 or send the quote request form, and we'll arrange an assessment of your dock pilings."),
]
def ba_section(pre,idp="ba1"):
    return f'''<section class="sec ba-sec"><div class="wrap ba-g"><div class="ba-c">{sec_h("Before &amp; after","Drag to see the difference","Drag the handle across the piling to compare it before and after.")}<p>Marine growth and damaged wood at the waterline are easy to miss from the dock. Wrapping and jacketing happen in place, around the existing piling.</p><div class="ctas"><a class="btn glow" href="{pre}gallery/">See our work</a><a class="btn ghost" href="{pre}contact/#quote">Request a quote</a></div></div><div class="ba-w">{ba(pre,"ba27before","ba27after",idp)}</div></div></section>'''
def process_strip(pre):
    st=[("Inspect","Inspection starts with probing to assess the condition of the pilings.","st1"),
        ("Clean","High-pressure power washing removes marine hard growth and marine borers down to sea level.","damaged"),
        ("Wrap or jacket","A black HDPE wrap with an interior barrier layer, or a snap-on PVC SnapJacket filled with concrete.","st2"),
        ("Protect","The finished piling is sealed against water and marine organisms, with no maintenance or inspections required for the wrap.","st3")]
    li=''.join(f'<li class="st" style="--i:{i}"><div class="st-ph">{img(p,pre,sizes="(max-width:760px) 92vw, 24vw")}</div><span class="st-n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i,(t,d,p) in enumerate(st))
    return f'<section class="sec steps">{sec_h("The process","How does a piling get protected?","Every job starts with an inspection and ends with a piling sealed against the water.")}<div class="wrap"><div class="st-rail" aria-hidden="true"><i></i></div><ol class="st-list">{li}</ol></div></section>'
home_body=f'''<section class="hero"><div class="h-sky" aria-hidden="true"></div><canvas class="bubbles" aria-hidden="true"></canvas><div class="h-water" aria-hidden="true"></div>
<div class="wrap h-g"><div class="h-c"><p class="kick">Veteran-owned · Northeast Florida</p>
<h1><span class="sr">Dock On! Piling Wraps &amp; Repair: dock piling wraps and concrete SnapJackets in Northeast Florida</span><span class="h1v" aria-hidden="true"><span class="w">Wrap 'em</span> <span class="w or">or</span> <span class="w">lose 'em.</span></span></h1>
<p class="answer speak">Dock On! Piling Wraps &amp; Repair is a veteran-owned dock piling protection and restoration specialist serving Northeast Florida. We install UV-resistant HDPE piling wraps and concrete SnapJackets to preserve, protect and maximize the longevity of your dock.</p>
<div class="ctas"><a class="btn glow xl" href="contact/#quote">Request a quote</a><a class="btn ghost xl" href="tel:{TEL}">Call {PHONE}</a></div>
<a class="trust" href="reviews/"><span class="tr-r">{RATING}</span>{stars()}<span>{RCOUNT} Google reviews</span><span class="live">Open 24 hours</span></a></div>
<div class="h-p">{frame(["underdock","bluewraps","riverpiling","corridor","bridgewhite"],"",big=True,label="Dock pilings protected by Dock On!")}</div></div>
<div class="hero-wave" aria-hidden="true"><svg viewBox="0 0 1440 90" preserveAspectRatio="none"><path d="M0 50 Q 120 10 240 50 T 480 50 T 720 50 T 960 50 T 1200 50 T 1440 50 V90 H0Z"/></svg></div></section>
<div class="marq" aria-hidden="true"><div>{"".join(f"<span>{x}</span>" for x in ["Piling wraps","Concrete SnapJackets","Veteran owned","Northeast Florida","Wrap 'em or lose 'em"]*2)}</div></div>
<section class="sec intro-sec"><div class="wrap two"><div>{sec_h("Our mission","What is Dock On!?")}<p class="lede">At Dock On! our mission is to safeguard your investment and ensure the longevity of your dock.</p><p>Our Piling Wraps and Concrete SnapJackets provide a customized solution to protect and repair your dock piles. Whether preventing or addressing existing damage, our tailored approach meets your specific needs, preserving the health and longevity of your dock.</p><div class="ctas"><a class="btn glow" href="about/">About Dock On!</a><a class="btn ghost" href="services/">Our services</a></div></div>
<div class="stack-ph">{img("crew","",sizes="(max-width:760px) 92vw, 40vw",cls="tall")}{img("barnacle","",sizes="(max-width:760px) 60vw, 24vw",cls="small")}</div></div></section>
<section class="sec svc">{sec_h("Services","Which piling solution does your dock need?","Two ways to protect and restore dock pilings, chosen after an inspection.")}<div class="wrap">{svc_cards("")}</div></section>
{ba_section("")}
{process_strip("")}
<section class="sec why"><div class="wrap two"><div class="stack-ph">{img("pilingpair","",sizes="(max-width:760px) 92vw, 40vw",cls="tall")}</div><div>{sec_h("Why wrap","Why protect your dock pilings?")}<ul class="inc"><li><span class="inc-dot" aria-hidden="true"></span>Marine boring organisms attack wood pilings at and below the waterline.</li><li><span class="inc-dot" aria-hidden="true"></span>Our HDPE piling wraps avoid toxic treatments and require no maintenance.</li><li><span class="inc-dot" aria-hidden="true"></span>Wrapping extends the lifespan of your dock piles by 20-30 years.</li><li><span class="inc-dot" aria-hidden="true"></span>SnapJackets repair damaged pilings without costly pole replacements.</li></ul><div class="ctas"><a class="btn glow" href="services/piling-wraps/">Piling wraps</a><a class="btn ghost" href="services/concrete-snapjackets/">SnapJackets</a></div></div></div></section>
<section class="sec rv-sec"><div class="wrap">{sec_h("From the dock","What do dock owners say?")}<p class="lede">{RATING} stars on Google from {RCOUNT} reviews.</p>{review_cards(REVIEWS[:3])}<div class="ctas c"><a class="btn ghost" href="reviews/">Read more reviews</a></div></div></section>
<section class="sec qsec"><div class="wrap">{quote_form("")}</div></section>
<section class="sec"><div class="wrap">{sec_h("Quick answers","Common questions")}{faq_block(HOME_FAQ)}</div></section>
{cta("","Protect your pilings before the water does.","Call Dock On! or request a quote to arrange an assessment.")}'''
page("","Dock On! Piling Wraps & Repair | Veteran-Owned, NE Florida","Veteran-owned dock piling wraps and concrete SnapJackets in Northeast Florida. Protect and restore your dock pilings. Call (904) 826-9179 for a quote.",home_body,[ld_biz(""),faq_ld(HOME_FAQ),speak_ld("","Dock On! Piling Wraps & Repair")],home=True)

# service pages
for s in SERVICES:
    pre='../../'
    steps=''.join(f'<li class="ps"><span class="ps-n">{i+1:02d}</span><div><h3>{E(t)}</h3><p>{E(d)}</p></div></li>' for i,(t,d) in enumerate(s["steps"]))
    ben=''.join(f'<li><span class="inc-dot" aria-hidden="true"></span>{E(x)}</li>' for x in s["benefits"])
    other=[o for o in SERVICES if o is not s][0]
    keys={"piling-wraps":["underdock","riverpiling","bluewraps","wrapblack"],"concrete-snapjackets":["whitewraps","bridgewhite","whitedock"]}[s["slug"]]
    extra_ba = f'<section class="sec ba-sec"><div class="wrap ba-g"><div class="ba-c">{sec_h("Before &amp; after","See a piling before and after","Drag the handle to compare.")}<p>Damaged and growth-covered pilings can be restored and protected in place. Drag to compare the same piling before and after.</p></div><div class="ba-w">{ba(pre,"ba31before","ba31after","bas")}</div></div></section>' if s["slug"]=="concrete-snapjackets" else f'<section class="sec ba-sec"><div class="wrap ba-g"><div class="ba-c">{sec_h("Before &amp; after","See a piling before and after","Drag the handle to compare.")}<p>Wrapping covers the piling with a smooth black barrier. Drag to compare the same piling before and after.</p></div><div class="ba-w">{ba(pre,"ba27before","ba27after","bas")}</div></div></section>'
    body=bc([("Services","services/"),(s["name"],f'services/{s["slug"]}/')],pre)+phero(pre,"Services · "+s["short"],f'{s["name"]} in Northeast Florida',s["answer"],s["ph"],keys=keys)+f'''
<section class="sec"><div class="wrap two"><div>{sec_h("Step by step",f"How are {s['name'].lower()} installed?")}<ol class="plist">{steps}</ol></div>
<aside class="spec"><p class="kick">Key benefits</p><h3>{s["name"]} benefits</h3><ul class="inc">{ben}</ul><a class="btn glow" href="{pre}contact/#quote">Request a quote</a></aside></div></section>
{extra_ba}
<section class="sec"><div class="wrap">{sec_h("Questions",f"{s['name']} FAQ")}{faq_block(s["faq"])}</div></section>
<section class="sec"><div class="wrap">{sec_h("Also from Dock On!","Other services")}<div class="rel"><a class="rel-c" href="{pre}services/{other["slug"]}/"><span class="kick">Service</span><b>{other["name"]}</b></a><a class="rel-c" href="{pre}services/"><span class="kick">Overview</span><b>All services</b></a><a class="rel-c" href="{pre}gallery/"><span class="kick">Photos</span><b>Our work</b></a></div></div></section>
{cta(pre,"Ready to protect your dock?","Call Dock On! or request a quote to arrange an assessment.")}'''
    t=f'{s["name"]} in Northeast Florida | Dock On! Piling Wraps'
    if s["slug"]=="concrete-snapjackets": t="Concrete SnapJackets for Dock Pilings | Dock On!, NE Florida"
    d={"piling-wraps":"UV-resistant HDPE piling wraps from Dock On! shield dock pilings from marine borers. See our 7-step process, benefits and FAQs. Call (904) 826-9179.",
       "concrete-snapjackets":"Concrete SnapJackets from Dock On! repair and protect damaged dock pilings in Northeast Florida. See the process, benefits and FAQs. Call (904) 826-9179."}[s["slug"]]
    page(f'services/{s["slug"]}/',t,d,body,[ld_biz(pre),{"@context":"https://schema.org","@type":"Service","name":s["name"],"provider":{"@id":BASE+"#biz"},"areaServed":"Northeast Florida","description":s["answer"]},faq_ld(s["faq"]),crumbs_ld([("Home",""),("Services","services/"),(s["name"],f'services/{s["slug"]}/')]),speak_ld(f'services/{s["slug"]}/',s["name"])],cur=f'services/{s["slug"]}/',ogimg=s["ph"])

# services hub
pre='../'
HUB_FAQ=[("What services does Dock On! offer?","Dock On! installs piling wraps and concrete SnapJackets for dock pilings in Northeast Florida."),
 ("How do you decide between a wrap and a SnapJacket?","Every job starts with an inspection, beginning with probing to assess the condition of the pilings. Contact us to arrange an assessment."),
 ("Do you serve all of Northeast Florida?","Dock On! specializes in safeguarding docks in Northeast Florida."),("Do piling wraps need maintenance?","Manufactured pile wraps typically maintain integrity for approximately 10-15 years without requiring maintenance or inspections.")]
body=bc([("Services","services/")],pre)+phero(pre,"Services","Dock piling protection and repair services","Dock On! provides piling wraps and concrete SnapJackets for docks in Northeast Florida, protecting sound pilings and repairing damaged ones.",'bluewraps',keys=["bluewraps","whitewraps","underdock"])+f'''
<section class="sec">{sec_h("Our services","What can Dock On! do for your dock?")}<div class="wrap">{svc_cards(pre)}</div></section>
<section class="sec"><div class="wrap two"><div>{sec_h("Choosing","Wrap or SnapJacket?")}<p>Piling wraps offer advanced protection for docks with UV resistant HDPE pile wrap that shields against marine boring organisms and safeguards piling integrity. It avoids toxic treatments and requires no maintenance, providing a long-lasting barrier against the elements.</p><p>The SnapJacket offers a durable and cost-effective solution for preserving and repairing damaged dock pilings. The PVC jacket is secured around the existing pilings and filled with concrete, repairing existing damage, providing protection against marine organisms and preventing future replacements.</p><p>Both start the same way: an inspection, beginning with probing to assess the condition of the pilings, followed by high-pressure power washing to remove marine hard growth.</p></div><div class="stack-ph">{img("damaged",pre,sizes="(max-width:760px) 92vw, 40vw",cls="tall")}</div></div></section>
<section class="sec"><div class="wrap">{sec_h("Questions","Services FAQ")}{faq_block(HUB_FAQ)}</div></section>
{cta(pre,"Not sure which one your pilings need?","Request an assessment and we'll take a look.")}'''
page("services/",'Dock Piling Services: Wraps & SnapJackets | Dock On!',"Dock On! installs HDPE piling wraps and concrete SnapJackets for docks in Northeast Florida. Compare both services and request an assessment today.",body,[ld_biz(pre),faq_ld(HUB_FAQ),crumbs_ld([("Home",""),("Services","services/")]),speak_ld("services/","Services")],cur="services/",ogimg="bluewraps")
