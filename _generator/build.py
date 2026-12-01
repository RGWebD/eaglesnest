#!/usr/bin/env python3
"""Generator for The Eagle's Nest Banquet Hall site (RGWebD). Writes ../site."""
import json, shutil, html, re
from pathlib import Path
from PIL import Image
from icons import I
from data import *
from photos import P as PH, LOOKS
GEN=Path(__file__).parent; OUT=GEN.parent/'site'; BR=GEN.parent/'brand'
e=lambda s: html.escape(str(s),quote=True)
OUT.mkdir(parents=True,exist_ok=True)
for p in OUT.iterdir():
    if p.name=='.git': continue
    shutil.rmtree(p) if p.is_dir() else p.unlink()
AS=OUT/'assets'; shutil.copytree(GEN/'assets'/'img',AS/'img')
for f in ['eaglesnest-lockup-light.svg','eaglesnest-lockup-dark.svg','eaglesnest-stacked-light.svg','eaglesnest-stacked-dark.svg','eaglesnest-eagle-dark.svg','eaglesnest-eagle-light.svg','eaglesnest-favicon.svg']: shutil.copy(BR/f,AS/f)
shutil.copy(BR/'png/favicon.ico',OUT/'favicon.ico'); shutil.copy(BR/'png/fav-180.png',OUT/'apple-touch-icon.png')
shutil.copy(BR/'png/fav-32.png',AS/'favicon-32.png'); shutil.copy(BR/'png/fav-512.png',AS/'favicon-512.png')
shutil.copy(GEN/'src/styles.css',AS/'styles.css'); shutil.copy(GEN/'src/script.js',AS/'script.js')
ALT={s:a for i,s,l,a in PH}; LOOKOF={s:l for i,s,l,a in PH}
LKNAME={k:n for k,n,d,c1,c2 in LOOKS}; LKNAME['hall']='The hall'
def img(slug,sizes='(max-width:700px) 92vw, 50vw',eager=False,cls='',alt=None):
    W,H=Image.open(AS/'img'/f'{slug}-960.webp').size; w2,h2=Image.open(AS/'img'/f'{slug}-560.webp').size
    ss=f'assets/img/{slug}-560.webp {w2}w, assets/img/{slug}-960.webp {W}w' if w2<W else f'assets/img/{slug}-960.webp {W}w'
    ld='fetchpriority="high" ' if eager else 'loading="lazy" '
    c=f' class="{cls}"' if cls else ''
    return f'<img src="assets/img/{slug}-960.webp" srcset="{ss}" sizes="{sizes}" width="{W}" height="{H}" alt="{e(alt if alt is not None else ALT[slug])}" {ld}decoding="async"{c}>'
NAV=[('weddings.html','Weddings'),('celebrations.html','Celebrations'),('the-hall.html','The Hall'),('gallery.html','Gallery'),('reviews.html','Reviews'),('faq.html','FAQ')]
def btn_call(cls='',label=None): return f'<a class="btn call {cls}" href="{TEL}">{I["phone"]}<span>{label or PHONE}</span></a>'
def btn_inq(cls='',label='Send an inquiry',q=''): return f'<a class="btn inq {cls}" href="inquire.html{q}">{I["mail"]}<span>{label}</span></a>'
def stars(r=RATING,cls=''):
    pct=float(r)/5*100
    return f'<span class="stars {cls}" role="img" aria-label="Rated {r} out of 5"><span class="s-bg">{I["star"]*5}</span><span class="s-fg" style="width:{pct:.0f}%">{I["star"]*5}</span></span>'
def header(cur):
    items=''.join(f'<a href="{f}"'+(' aria-current="page"' if f==cur else '')+f'>{t}</a>' for f,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="sash" aria-hidden="true"><i></i></div>
<header class="hdr"><div class="wrap"><a class="brand" href="index.html" aria-label="{e(SHORT)} home"><img class="b-lt" src="assets/eaglesnest-lockup-light.svg" width="236" height="85" alt="The Eagle's Nest"><img class="b-dk" src="assets/eaglesnest-lockup-dark.svg" width="236" height="85" alt="" loading="lazy"></a>
<nav class="nav" aria-label="Main">{items}</nav><div class="hdr-cta">{btn_call("sm ghost")}{btn_inq("sm","Inquire")}</div>
<button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile" aria-hidden="true"><a href="index.html">Home</a>{"".join(f'<a href="{f}">{t}</a>' for f,t in NAV)}<a href="inquire.html">Inquire</a><div class="ctas">{btn_call("lt")}{btn_inq("lt ghost")}</div><p class="m-addr">{I["pin"]}<span>{ADDR1}, {CITY}, {REGION} {ZIP}</span></p></nav>'''
def footer():
    pages=''.join(f'<li><a href="{f}">{t}</a></li>' for f,t in [('index.html','Home')]+NAV+[('inquire.html','Inquire')])
    return f'''<footer class="ftr"><div class="skirt top" aria-hidden="true"></div><div class="wrap"><div class="ftr-grid">
<div class="ftr-brand"><img src="assets/eaglesnest-stacked-dark.svg" width="180" height="180" alt="The Eagle's Nest" loading="lazy"><p>A banquet hall in Jacksonville’s Arlington area for weddings, receptions and every kind of celebration, dressed in your colors.</p><p class="soc"><a href="{FB}" target="_blank" rel="noopener" aria-label="The Eagle's Nest on Facebook">{I["fb"]}</a></p></div>
<div><h4>Explore</h4><ul>{pages}</ul></div>
<div><h4>Events</h4><ul>{"".join(f"<li>{x}</li>" for x in EVENTS)}</ul></div>
<div><h4>Visit</h4><ul><li><a href="{DIRS}" target="_blank" rel="noopener">{ADDR1}<br>{CITY}, {REGION} {ZIP}</a></li><li><a href="{TEL}">{PHONE}</a></li><li><a href="inquire.html">Send an inquiry</a></li><li>{stars(cls="sm")} {RATING} on Google · {RCOUNT} reviews</li></ul></div>
</div><div class="legal"><p>© 2026 {e(NAME)} · {ADDR1}, {CITY}, {REGION} {ZIP} · {PHONE}</p><p class="egg-hint">Raise a glass: type <kbd>cheers</kbd> anywhere on this page.</p></div></div></footer>
<div class="mbar">{btn_call("","Call")}{btn_inq("ghost","Inquire")}</div>
<a class="pill" href="https://github.com/RGWebD" target="_blank" rel="noopener">Design preview by RGWebD<button type="button" aria-label="Hide preview label">{I["x"]}</button></a>'''
def skirt(cls=''): return f'<div class="skirt {cls}" aria-hidden="true"></div>'
def tent(label,sub='',cls=''): return f'<div class="tent {cls}"><span class="t-k">{label}</span>{f"<span class=t-s>{sub}</span>" if sub else ""}</div>'
def cta(h='Save <em>the date.</em>',p='Tell us your date, your guest count and the look you’re dreaming of. We’ll take it from there.',kick='Your night at the Nest'):
    return f'''<section class="cta" aria-labelledby="cta-h"><div class="cta-word" aria-hidden="true">CELEBRATE</div><div class="sparkle" aria-hidden="true"></div><div class="wrap"><div class="std" data-r><div class="std-card"><p class="std-k">Save the date</p><div class="std-cal" aria-hidden="true"><span class="std-m" data-month>Month</span><span class="std-d">?</span><span class="std-y">Your celebration</span></div><img src="assets/eaglesnest-eagle-dark.svg" alt="" width="60" height="60" class="std-e"></div></div>
<div data-r style="--d:.12s"><p class="kick">{kick}</p><h2 id="cta-h" class="split-h">{h}</h2><p class="lead">{p}</p><div class="btns">{btn_call("xl")}{btn_inq("ghost lt")}</div><p class="cta-addr">{I["pin"]}<span>{ADDR1}, {CITY}, {REGION} {ZIP} · <a href="{DIRS}" target="_blank" rel="noopener">Directions</a></span></p></div></div></section>'''
def phero(kick,h1,sr,lead,crumb,slug,tag,extra=''):
    return f'''<section class="phero"><div class="sparkle" aria-hidden="true"></div><div class="wrap"><div class="ph-copy"><p class="crumbs"><a href="index.html">Home</a> <span aria-hidden="true">›</span> {crumb}</p><p class="kick">{kick}</p><h1 class="split-h">{h1}<span class="sr"> {sr}</span></h1><p class="lead">{lead}</p><div class="btns">{btn_call()}{btn_inq("ghost")}</div>{extra}</div>
<figure class="ph-frame"><div class="arch{" logo" if not slug else ""}">{img(slug,"(max-width:900px) 80vw, 40vw",eager=True) if slug else '<img src="assets/eaglesnest-stacked-light.svg" alt="The Eagle\'s Nest logo" width="600" height="600" fetchpriority="high">'}</div>{tent(tag[0],tag[1],"ph-tent")}</figure></div></section>{skirt()}'''
def venue_ld():
    return {'@context':'https://schema.org','@type':['EventVenue','LocalBusiness'],'@id':BASE+'#venue','name':NAME,'alternateName':["The Eagles Nest Banquet Hall","The Eagle's Nest"],
      'description':'An indoor banquet hall and ballroom in the Arlington area of Jacksonville, Florida, for weddings, receptions, birthdays, baby showers, graduations, family reunions and community gatherings. DJ booth, on-site kitchen, outside food allowed, large free parking lot, wheelchair accessible.',
      'url':BASE,'logo':BASE+'assets/favicon-512.png','image':[BASE+'assets/og-image.jpg',BASE+'assets/img/hall-empty-960.webp'],'telephone':'+1-904-414-0582',
      'address':{'@type':'PostalAddress','streetAddress':ADDR1,'addressLocality':CITY,'addressRegion':REGION,'postalCode':ZIP,'addressCountry':'US'},
      'geo':{'@type':'GeoCoordinates','latitude':LAT,'longitude':LNG},'hasMap':GMAPS,'sameAs':[FB],
      'aggregateRating':{'@type':'AggregateRating','ratingValue':RATING,'reviewCount':RCOUNT,'bestRating':'5'},
      'paymentAccepted':'Credit card, debit card','isAccessibleForFree':False,
      'amenityFeature':[{'@type':'LocationFeatureSpecification','name':n,'value':True} for n in ['Indoor ballroom','DJ booth','On-site kitchen','Outside food allowed','Free parking lot','Wheelchair-accessible entrance','Wheelchair-accessible parking','Wheelchair-accessible restroom']],
      'event':None}
def bc_ld(items): return {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':BASE+u} for i,(n,u) in enumerate([('Home','')]+items)]}
PAGES=[]
def page(fname,title,desc,body,cur=None,ld=(),intro=False):
    canon=BASE+('' if fname=='index.html' else fname)
    v=venue_ld(); v.pop('event')
    lds=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in [v]+list(ld))
    introh='''<div class="veil" hidden aria-hidden="true"><div class="v-drape l"></div><div class="v-drape r"></div><div class="v-glow"></div><img class="v-logo" src="assets/eaglesnest-stacked-dark.svg" alt="" width="260" height="260"><button class="v-skip" type="button" tabindex="-1">Skip</button></div>''' if intro else ''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}"><meta name="robots" content="index,follow"><meta name="theme-color" content="#1C1214">
<meta property="og:type" content="website"><meta property="og:site_name" content="{e(NAME)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}assets/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{BASE}assets/og-image.jpg">
<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="assets/eaglesnest-favicon.svg"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Jost:wght@400;500;600&family=Pinyon+Script&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">{lds}</head><body class="{fname[:-5]}">{introh}{header(cur)}<main id="main">{body}</main>{footer()}<script src="assets/script.js" defer></script></body></html>'''
def add(fname,title,desc,body,**k): PAGES.append((fname,title,desc,body,k))
# ---------- HOME
HERO_PH={'winter':'winter-candelabra','purple':'purple-long-table','blackgold':'black-gold-chargers','redteal':'red-teal-table','teal':'teal-candles','navy':'navy-place-settings','playful':'rainbow-table'}
PICK_PH={'winter':['winter-tables','winter-feathers'],'purple':['purple-gold-tables','purple-head-table'],'blackgold':['black-gold-room','black-gold-feathers'],'redteal':['red-teal-room','red-teal-setting'],'teal':['teal-room','teal-rose'],'navy':['navy-head-table','navy-florals'],'playful':['rainbow-room','barbie-house']}
def table_prop():
    chairs=''.join(f'<i class="tp-chair" style="--a:{k*45}deg"></i>' for k in range(8))
    plates=''.join(f'<i class="tp-plate" style="--a:{k*45}deg"></i>' for k in range(8))
    slides=''.join(f'<figure class="tp-slide{" on" if n==0 else ""}" data-k="{k}">{img(HERO_PH[k],"(max-width:700px) 60vw, 330px",eager=(n==0),alt=ALT[HERO_PH[k]])}</figure>' for n,(k,nm,d,c1,c2) in enumerate(LOOKS))
    sw=''.join(f'<button type="button" role="tab" class="sw" id="sw-{k}" aria-selected="{"true" if n==0 else "false"}" tabindex="{0 if n==0 else -1}" data-k="{k}" data-n="{n+1:02d}" data-name="{e(nm)}" data-c1="{c1}" data-c2="{c2}" style="--c1:{c1};--c2:{c2}"><span class="sw-chip" aria-hidden="true"></span><span class="sw-l">{e(nm)}</span></button>' for n,(k,nm,d,c1,c2) in enumerate(LOOKS))
    k0,n0,d0,c10,c20=LOOKS[0]
    return f'''<div class="tp" role="region" aria-roledescription="carousel" aria-label="Looks we have dressed the hall in" style="--c1:{c10};--c2:{c20}">
<div class="tp-stage"><div class="tp-table">{chairs}<div class="tp-linen"><div class="tp-skirt"></div>{plates}<div class="tp-center">{slides}</div></div></div>
<div class="tent tp-tent" aria-live="polite"><span class="t-k">Table <b data-tn>01</b></span><span class="t-s" data-tl>{e(n0)}</span></div></div>
<div class="tp-sw" role="tablist" aria-label="Choose a color story">{sw}</div></div>'''
def looks_picker():
    tabs=''.join(f'<button type="button" role="tab" id="lk-{k}" aria-controls="lp-{k}" aria-selected="{"true" if n==0 else "false"}" tabindex="{0 if n==0 else -1}" style="--c1:{c1};--c2:{c2}"><span class="sw-chip" aria-hidden="true"></span>{e(nm)}</button>' for n,(k,nm,d,c1,c2) in enumerate(LOOKS))
    pans=''.join(f'''<div class="lp-pan" role="tabpanel" id="lp-{k}" aria-labelledby="lk-{k}"{" hidden" if n else ""}><div class="lp-ph"><figure class="lp-a">{img(PICK_PH[k][0],"(max-width:800px) 90vw, 46vw")}</figure><figure class="lp-b">{img(PICK_PH[k][1],"(max-width:800px) 60vw, 26vw")}</figure></div>
<div class="lp-tx"><p class="kick">Color story {n+1:02d}</p><h3>{e(nm)}</h3><p>{e(d)}.</p><div class="lp-swatch" aria-hidden="true"><i style="background:{c1}"></i><i style="background:{c2}"></i><i></i></div><a class="btn inq" href="inquire.html?look={k}">{I["mail"]}<span>Ask about this look</span></a><a class="tlink" href="gallery.html#{k}">See every {e(nm)} photo {I["arrow"]}</a></div></div>''' for n,(k,nm,d,c1,c2) in enumerate(LOOKS))
    return f'<div class="lp"><div class="lp-tabs" role="tablist" aria-label="Color stories">{tabs}</div>{pans}</div>'
def guestbook(revs=REVIEWS):
    ents=''.join(f'<blockquote class="gb-e" data-r style="--d:{i*.1:.1f}s"><p>“{e(q)}”</p><footer><span class="gb-sig">A Google reviewer</span><span class="gb-src">{I["google"]} Google review</span></footer></blockquote>' for i,(q,k) in enumerate(revs))
    return f'''<div class="gb"><div class="gb-spine" aria-hidden="true"></div><div class="gb-l"><p class="kick">The guest book</p><h2 class="split-h">Signed by <em>our guests.</em></h2><div class="gb-score"><b>{RATING}</b><div>{stars()}<span>{RCOUNT} Google reviews</span></div></div><a class="tlink" href="{GMAPS}" target="_blank" rel="noopener">Read them all on Google {I["arrow"]}</a></div><div class="gb-r">{ents}</div></div>'''
def seating():
    st=''.join(f'<li class="seat-st" data-r style="--d:{i*.08:.2f}s"><div class="seat-tb"><span>{i+1}</span></div><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i,(t,d) in enumerate(STEPS))
    return f'<div class="seat"><div class="seat-floor" aria-hidden="true"><i class="seat-fill"></i></div><ol class="seat-list">{st}</ol></div>'
def amen_cards(items=AMEN):
    return '<div class="am">'+''.join(f'<div class="am-c" data-r style="--d:{i*.06:.2f}s"><div class="am-plate"><span>{I[ic]}</span></div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i,(ic,t,d) in enumerate(items))+'</div>'
marq=''.join(f'<span>{x}</span><i aria-hidden="true">✦</i>' for x in EVENTS)
hero=f'''<section class="hero"><div class="sparkle" aria-hidden="true"></div><div class="hero-glow" aria-hidden="true"></div><div class="wrap">
<div class="h-copy"><p class="kick">Banquet hall · Arlington, Jacksonville</p>
<h1 class="h1"><span class="h1-a" aria-hidden="true">Dressed in</span><span class="h1-b" aria-hidden="true">your colors.</span><span class="sr">The Eagle's Nest Banquet Hall: an event venue for weddings, receptions and celebrations in Jacksonville, Florida.</span></h1>
<p class="lead">A spacious ballroom for weddings, parties and every kind of gathering. Bring your theme, your people and your menu. We’ll help you dress the hall.</p>
<div class="btns">{btn_call("xl")}{btn_inq("ghost xl","Plan your event")}</div>
<a class="h-trust" href="reviews.html">{stars()}<span><b>{RATING}</b> on Google · {RCOUNT} reviews</span></a></div>
<div class="h-prop">{table_prop()}</div></div></section>
<div class="marq" aria-label="Events we host"><div class="marq-t">{marq*2}</div></div>{skirt("dark")}'''
canvas=f'''<section class="sec"><div class="wrap cv"><div class="cv-tx" data-r><p class="kick">The room</p><h2 class="split-h">One ballroom, <em>endless looks.</em></h2><p class="lead">The hall starts simple: an open floor, warm cream walls and a domed, chandelier-lit ceiling. Then it becomes whatever your night needs, from a royal purple reception to a Winter Wonderland.</p>
<div class="cv-tg" role="group" aria-label="Show the ballroom"><button type="button" aria-pressed="true" data-cv="0">Ready for you</button><button type="button" aria-pressed="false" data-cv="1">Dressed for a party</button></div><a class="tlink" href="the-hall.html">Tour the hall {I["arrow"]}</a></div>
<div class="cv-ph" data-r style="--d:.1s"><figure class="cv-f on">{img("hall-empty","(max-width:900px) 92vw, 52vw")}<figcaption>The ballroom, ready for your décor</figcaption></figure><figure class="cv-f">{img("purple-gold-room","(max-width:900px) 92vw, 52vw")}<figcaption>The same ballroom, dressed in purple and gold</figcaption></figure></div></div></section>'''
teasers=''.join(f'<a class="tz" href="{u}" data-r style="--d:{i*.08:.2f}s"><div class="arch">{img(s,"(max-width:700px) 90vw, 24vw")}</div>{tent(t,sub,"tz-tent")}<span class="tz-go">{I["arrow"]}</span></a>' for i,(u,s,t,sub) in enumerate([('weddings.html','red-aisle','Weddings','Receptions & head tables'),('celebrations.html','winter-thrones','Celebrations','Birthdays, showers & more'),('the-hall.html','entrance-arch','The Hall','Amenities & directions'),('gallery.html','stage-band','Gallery','Every look we’ve set')]))
add('index.html',f"{NAME} | Event Venue in Jacksonville, FL (Arlington)",f"{NAME} is a spacious event hall at {ADDR1} in Jacksonville, FL for weddings, receptions, birthdays, baby showers and gatherings. DJ booth, on-site kitchen, outside food welcome, free parking. Rated {RATING} on Google.",
 hero+canvas+
 f'''<section class="sec alt"><div class="wrap"><div class="head" data-r><p class="kick">What’s on the table</p><h2 class="split-h">Everything your <em>night needs.</em></h2></div>{amen_cards(AMEN[:6])}</div></section>
<section class="sec"><div class="wrap"><div class="head" data-r><p class="kick">Pick your colors</p><h2 class="split-h">Looks we’ve <em>dressed the hall in.</em></h2><p class="lead">Seven color stories from events at the Nest. Find one you love, or bring your own.</p></div>{looks_picker()}</div></section>
<section class="sec ink">{skirt("in")}<div class="wrap"><div class="head" data-r><p class="kick">The seating chart</p><h2 class="split-h">From first call <em>to first dance.</em></h2></div>{seating()}</div></section>
<section class="sec">{skirt("flip")}<div class="wrap">{guestbook()}</div></section>
<section class="sec alt"><div class="wrap"><div class="head" data-r><p class="kick">Find your table</p><h2 class="split-h">Explore <em>the Nest.</em></h2></div><div class="tzs">{teasers}</div></div></section>'''+cta(),
 cur='index.html',intro=True)
# ---------- WEDDINGS
MOMENTS=[('entrance-arch','Arrive','Guests come in through an entrance you can dress with columns, greenery and a runner.'),
('red-aisle','Make your entrance','Long banquet tables can frame an aisle straight to the head table.'),
('purple-head-table','The head table','A stage-set head table puts the two of you at the center of the room.'),
('purple-long-table','Dinner','Bring the caterer you love. The on-site kitchen is ready for them.'),
('purple-candles','The details','Candles, florals, chargers and sashes, in the colors you choose.'),
('teal-stage','The first dance','The DJ booth handles the music; the floor is all yours.')]
tl=''.join(f'<li class="tl-i" data-r><figure class="arch sm">{img(s,"(max-width:800px) 70vw, 300px")}</figure><div><span class="tl-n">{i+1:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for i,(s,t,d) in enumerate(MOMENTS))
row=''.join(f'<figure class="pol" data-r style="--d:{i*.08:.2f}s;--r:{r}deg">{img(s,"(max-width:700px) 80vw, 30vw")}<figcaption>{c}</figcaption></figure>' for i,(s,c,r) in enumerate([('navy-head-table','Navy & greenery','-2'),('navy-florals','Hydrangea florals','1.5'),('purple-gold-tables','Purple & gold','-1')]))
add('weddings.html',f'Wedding & Reception Venue in Jacksonville, FL | {SHORT}',f'Host your wedding reception at {NAME} in Jacksonville: a spacious ballroom, head-table stage, DJ booth, on-site kitchen for your caterer and free parking. Rated {RATING} on Google.',
 phero('Weddings & receptions','Your reception, <em>your way.</em>','Wedding and reception venue in Jacksonville, FL','A ballroom that takes on your colors, a kitchen ready for your caterer and a dance floor waiting for your first song.','Weddings','head-table-white',('Table 02','Weddings'))+
 f'''<section class="sec"><div class="wrap"><div class="head" data-r><p class="kick">Your night at the Nest</p><h2 class="split-h">How the evening <em>can unfold.</em></h2><p class="lead">Every reception is your own. Here’s how couples have used the hall.</p></div><ol class="tl">{tl}</ol></div></section>
<section class="sec alt"><div class="wrap"><div class="head" data-r><p class="kick">Head tables we’ve dressed</p><h2 class="split-h">Set for <em>the guests of honor.</em></h2></div><div class="pols">{row}</div></div></section>
<section class="sec"><div class="wrap"><div class="head" data-r><p class="kick">Good to know</p><h2 class="split-h">Planning <em>made simpler.</em></h2></div>{amen_cards([AMEN[2],AMEN[3],AMEN[1],AMEN[4],AMEN[5],AMEN[6]])}</div></section>'''+cta('Let’s plan <em>your reception.</em>','Share your date, your guest count and your colors, and we’ll talk through your reception at the Nest.'),
 cur='weddings.html',ld=[bc_ld([('Weddings','weddings.html')])])
# ---------- CELEBRATIONS
ET=[('cake','Birthdays','From first birthdays to milestone ones.'),('baby','Baby showers','A room to shower the parents-to-be.'),('grad','Graduations','A big room for a big accomplishment.'),('users','Family reunions','Space for every branch of the family.'),('glass','Retirement parties','Send them off in style.'),('tree','Holiday parties','Trees, drapes and a dance floor.'),('heart','Community gatherings','Room for your whole community.')]
etc=''.join(f'<div class="et" data-r style="--d:{i*.05:.2f}s"><span class="et-ic">{I[ic]}</span><h3>{t}</h3><p>{d}</p></div>' for i,(ic,t,d) in enumerate(ET))+f'<a class="et et-cta" href="inquire.html" data-r style="--d:.35s"><span class="et-ic">{I["spark"]}</span><h3>Something else?</h3><p>Tell us about it. {I["arrow"]}</p></a>'
props=''.join(f'<figure class="pol" data-r style="--d:{i*.06:.2f}s;--r:{r}deg">{img(s,"(max-width:700px) 80vw, 24vw")}<figcaption>{c}</figcaption></figure>' for i,(s,c,r) in enumerate([('barbie-boxes','Life-size photo props','-2'),('barbie-car','A pink convertible cutout','1.5'),('rainbow-room','Rainbow drapes & pom-poms','-1'),('rainbow-backdrop','Color for the little ones','2')]))
ww=''.join(f'<figure class="ww-f ww{i}">{img(s,"(max-width:800px) 45vw, 22vw")}</figure>' for i,s in enumerate(['draped-tunnel','winter-feathers','winter-trees','winter-tables']))
hol=''.join(f'<figure class="pol" data-r style="--d:{i*.06:.2f}s;--r:{r}deg">{img(s,"(max-width:700px) 80vw, 30vw")}<figcaption>{c}</figcaption></figure>' for i,(s,c,r) in enumerate([('holiday-backdrop','A holiday photo backdrop','-1.5'),('black-gold-tables','Black, red & gold','1'),('drink-table','The drink table','-1')]))
add('celebrations.html',f'Birthday, Baby Shower & Party Venue in Jacksonville | {SHORT}',f'Celebrate birthdays, baby showers, graduations, family reunions, retirements and holiday parties at {NAME} in Jacksonville, FL. Themed décor, DJ booth, kitchen, free parking.',
 phero('Celebrations','Every reason <em>to celebrate.</em>','Party and celebration venue in Jacksonville, FL','Birthdays, showers, graduations, reunions, retirements and holiday parties. Bring a theme, and we’ll bring it to life.','Celebrations','winter-thrones',('Table 03','Celebrations'))+
 f'''<section class="sec"><div class="wrap"><div class="head" data-r><p class="kick">On the guest list</p><h2 class="split-h">Parties we <em>love to host.</em></h2></div><div class="ets">{etc}</div></div></section>
<section class="sec ink ww-sec">{skirt("in")}<div class="wrap ww"><div class="ww-tx" data-r><p class="kick">A theme story</p><h2 class="split-h">Winter Wonderland, <em>in May.</em></h2><blockquote class="ww-q">“{e(FBQUOTE)}”<footer>The Eagle’s Nest</footer></blockquote><p>Snow in the Florida spring? The hall can do that: silver, white and royal blue, from the entrance to the centerpieces.</p><a class="btn inq lt" href="inquire.html?look=winter">{I["mail"]}<span>Ask about a themed party</span></a></div><div class="ww-ph" data-r style="--d:.1s">{ww}</div></div></section>
<section class="sec"><div class="wrap"><div class="head" data-r><p class="kick">Photo props & themes</p><h2 class="split-h">Made for <em>the photos.</em></h2></div><div class="pols four">{props}</div></div></section>
<section class="sec alt"><div class="wrap"><div class="head" data-r><p class="kick">Holiday season</p><h2 class="split-h">Deck <em>the hall.</em></h2></div><div class="pols">{hol}</div></div></section>'''+cta('What are we <em>celebrating?</em>','Tell us the occasion, the date and the theme, and let’s start planning.'),
 cur='celebrations.html',ld=[bc_ld([('Celebrations','celebrations.html')])])
# ---------- THE HALL
walk=''.join(f'<li class="wk" data-r><figure>{img(s,"(max-width:800px) 90vw, 44vw")}</figure><div class="wk-tx"><span class="wk-n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div></li>' for i,(s,t,d) in enumerate([
('entrance-arch','The entrance','Dress the doors for your guests: columns, greenery and a runner make the first impression.'),
('draped-tunnel','The walk in','Draping and uplighting can turn the way in into a moment of its own.'),
('red-teal-room','The ballroom','One big open room with a stained concrete floor and cream walls, ready to take on any color.'),
('stage-band','The stage','Room for a head table, a band or a backdrop for the photos.'),
('gold-cake-table','The details','Cake tables, gift tables and backdrops, set where you want them.')]))
add('the-hall.html',f'The Hall & Amenities | {SHORT}, Jacksonville Event Venue',f'Inside {NAME}: an indoor ballroom with DJ booth, on-site kitchen, outside food allowed, a large free parking lot and wheelchair-accessible entrance, parking and restrooms. {ADDR1}, Jacksonville.',
 phero('The hall','A blank canvas, <em>beautifully lit.</em>','The ballroom and amenities at The Eagle’s Nest','An open ballroom under a domed, chandelier-lit ceiling, with the practical things a big night needs.','The Hall','hall-empty',('Table 04','The Hall'))+
 f'''<section class="sec"><div class="wrap"><div class="head" data-r><p class="kick">Walk through</p><h2 class="split-h">From the door <em>to the dance floor.</em></h2></div><ol class="wks">{walk}</ol></div></section>
<section class="sec alt"><div class="wrap"><div class="head" data-r><p class="kick">What’s on the table</p><h2 class="split-h">Amenities, <em>all in one place.</em></h2></div>{amen_cards()}</div></section>
<section class="sec"><div class="wrap visit"><div data-r><p class="kick">Getting here</p><h2 class="split-h">On Lone Star Road, <em>in Arlington.</em></h2><ul class="vl"><li>{I["pin"]}<span><b>{ADDR1}</b><br>{CITY}, {REGION} {ZIP}</span></li><li>{I["parking"]}<span>A large, free parking lot right at the hall</span></li><li>{I["access"]}<span>Wheelchair-accessible entrance, parking and restrooms</span></li><li>{I["phone"]}<span><a href="{TEL}">{PHONE}</a></span></li></ul><div class="btns"><a class="btn" href="{DIRS}" target="_blank" rel="noopener">{I["pin"]}<span>Get directions</span></a>{btn_inq("ghost")}</div></div>
<div class="map" data-r style="--d:.1s"><iframe title="Map to The Eagle's Nest Banquet Hall, 8040 Lone Star Rd" src="{MAPEMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>'''+cta('Come see <em>the hall.</em>','Call to set a time to walk the ballroom and picture your event in it.'),
 cur='the-hall.html',ld=[bc_ld([('The Hall','the-hall.html')])])
# ---------- GALLERY
order=['hall','winter','purple','blackgold','redteal','teal','navy','playful']
items=sorted(PH,key=lambda x:order.index(x[2]))
chips='<button type="button" aria-pressed="true" data-f="all">All <small>'+str(len(PH))+'</small></button>'+''.join(f'<button type="button" aria-pressed="false" data-f="{k}">{e(LKNAME[k])} <small>{sum(1 for p in PH if p[2]==k)}</small></button>' for k in order)
gi=''.join(f'<li class="gi" data-l="{l}"><button type="button" class="gi-b" data-full="assets/img/{s}-960.webp" data-cap="{e(a)}" aria-label="Enlarge: {e(a)}">{img(s,"(max-width:600px) 46vw, (max-width:1000px) 31vw, 23vw")}</button></li>' for i,s,l,a in items)
add('gallery.html',f'Photo Gallery | {SHORT} Banquet Hall, Jacksonville',f'Photos of {NAME} in Jacksonville: the ballroom, head tables, centerpieces and themed setups in purple and gold, black and gold, Winter Wonderland, teal, navy and more.',
 phero('Gallery','The <em>photo table.</em>','Photo gallery of The Eagle’s Nest Banquet Hall',f'{len(PH)} photos of the hall and the looks we’ve set. Filter by color story, then tap a photo to see it larger.','Gallery',None,('Table 05','Gallery'))+
 f'''<section class="sec"><div class="wrap"><div class="gf" role="group" aria-label="Filter photos by color story">{chips}</div><ul class="gal">{gi}</ul></div></section>
<div class="lb" role="dialog" aria-modal="true" aria-label="Photo viewer" hidden><button type="button" class="lb-x" aria-label="Close">{I["x"]}</button><button type="button" class="lb-p" aria-label="Previous photo">{I["left"]}</button><figure><img alt=""><figcaption></figcaption></figure><button type="button" class="lb-n" aria-label="Next photo">{I["right"]}</button></div>'''+cta(),
 cur='gallery.html',ld=[bc_ld([('Gallery','gallery.html')])])
# ---------- REVIEWS
add('reviews.html',f'Reviews | {SHORT} Banquet Hall, Jacksonville ({RATING} on Google)',f'{NAME} is rated {RATING} out of 5 from {RCOUNT} Google reviews. Read what guests say about the space, the staff, the kitchen and the restrooms.',
 phero('Reviews',f'{RATING} stars, <em>{RCOUNT} reviews.</em>',f'Reviews of The Eagle’s Nest Banquet Hall: {RATING} on Google',f'Guests rate The Eagle’s Nest {RATING} out of 5 on Google. Here’s a little of what they wrote.','Reviews','teal-room',('Table 06','Reviews'),f'<a class="h-trust" href="{GMAPS}" target="_blank" rel="noopener">{stars()}<span><b>{RATING}</b> · {RCOUNT} Google reviews</span></a>')+
 f'''<section class="sec"><div class="wrap">{guestbook()}</div></section>
<section class="sec alt"><div class="wrap rv-more" data-r><p class="kick">In our words</p><blockquote class="ww-q dark">“{e(FBQUOTE2)}”<footer>The Eagle’s Nest</footer></blockquote><div class="btns"><a class="btn" href="{GMAPS}" target="_blank" rel="noopener">{I["google"]}<span>Read all {RCOUNT} reviews on Google</span></a><a class="btn ghost" href="{FB}" target="_blank" rel="noopener">{I["fb"]}<span>Follow us on Facebook</span></a></div></div></section>'''+cta('Join <em>the guest book.</em>'),
 cur='reviews.html',ld=[bc_ld([('Reviews','reviews.html')])])
# ---------- FAQ
fq=''.join(f'<details data-r><summary>{e(q)}<span class="fq-i" aria-hidden="true"></span></summary><div><p>{e(a)}</p></div></details>' for q,a in FAQ)
add('faq.html',f'FAQ | {SHORT} Banquet Hall, Jacksonville, FL',f'Answers about {NAME}: events hosted, outside food and the on-site kitchen, DJ booth, parking, accessibility, themed décor, payment and how to ask about dates and pricing.',
 phero('FAQ','Questions, <em>answered.</em>','Frequently asked questions about The Eagle’s Nest','Food, music, parking, décor and more. Don’t see yours? Give us a call.','FAQ','teal-rose',('Table 07','FAQ'))+
 f'<section class="sec"><div class="wrap narrow"><div class="faq">{fq}</div></div></section>'+cta(),
 cur='faq.html',ld=[bc_ld([('FAQ','faq.html')]),{'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in FAQ]}])
# ---------- INQUIRE
evopts=''.join(f'<option>{x}</option>' for x in EVENTS)+'<option>Something else</option>'
lkopts=''.join(f'<option value="{k}">{e(n)}</option>' for k,n,d,c1,c2 in LOOKS)+'<option value="own">My own theme</option><option value="unsure">Not sure yet</option>'
form=f'''<form class="rsvp" id="inq" novalidate><div class="rsvp-top"><img src="assets/eaglesnest-eagle-light.svg" alt="" width="56" height="56"><div><p class="std-k">The favor of a reply</p><h2>Event inquiry</h2></div></div>
<div class="fg"><label>Your name<input id="f-name" name="name" autocomplete="name" required></label><label>Phone<input id="f-phone" name="phone" type="tel" autocomplete="tel" required></label></div>
<div class="fg"><label>What are we celebrating?<select id="f-ev">{evopts}</select></label><label>Event date<input id="f-date" type="date"></label></div>
<div class="fg"><label>About how many guests?<input id="f-guests" type="number" min="1" inputmode="numeric" placeholder="e.g. 120"></label><label>Your look<select id="f-look">{lkopts}</select></label></div>
<label>Anything else?<textarea id="f-notes" rows="3" placeholder="Theme ideas, timing, catering plans…"></textarea></label>
<p class="err" role="alert" hidden></p><button class="btn xl" type="submit">{I["spark"]}<span>Write my inquiry</span></button>
<div class="out" hidden><p class="out-h">Your inquiry is ready. Send it the way you like:</p><textarea id="f-out" rows="7" readonly aria-label="Your inquiry text"></textarea><div class="btns">{btn_call("","Call "+PHONE)}<button type="button" class="btn ghost" data-copy>{I["copy"]}<span>Copy text</span></button><a class="btn ghost" href="{MSGR}" target="_blank" rel="noopener">{I["msg"]}<span>Message on Facebook</span></a></div></div></form>'''
add('inquire.html',f'Inquire | Book {SHORT} Banquet Hall in Jacksonville',f'Ask about dates and pricing at {NAME}, {ADDR1}, Jacksonville, FL. Call {PHONE} or write an inquiry with your event, date, guest count and colors.',
 phero('Inquire','Let’s plan <em>your event.</em>','Event inquiry for The Eagle’s Nest Banquet Hall',f'Call {PHONE}, or fill in the card below and we’ll turn it into a message you can send.','Inquire','red-teal-table',('Table 08','Inquire'))+
 f'''<section class="sec"><div class="wrap inq-g"><div data-r>{form}</div><aside class="inq-side" data-r style="--d:.1s"><div class="tent big"><span class="t-k">Call the hall</span><a class="t-s" href="{TEL}">{PHONE}</a></div><ul class="vl"><li>{I["pin"]}<span><b>{ADDR1}</b><br>{CITY}, {REGION} {ZIP}<br><a href="{DIRS}" target="_blank" rel="noopener">Get directions</a></span></li><li>{I["fb"]}<span><a href="{FB}" target="_blank" rel="noopener">The Eagle’s Nest on Facebook</a></span></li><li>{I["card"]}<span>Credit and debit cards accepted</span></li></ul><div class="map sm"><iframe title="Map to The Eagle's Nest Banquet Hall" src="{MAPEMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></aside></div></section>''',
 cur='inquire.html',ld=[bc_ld([('Inquire','inquire.html')])])
# ---------- 404
add('404.html',f'Page not found | {SHORT}','This page isn’t on the seating chart.',
 f'''<section class="nf"><div class="sparkle" aria-hidden="true"></div><div class="wrap"><div class="tent big nf-t"><span class="t-k">Table</span><span class="t-s">404</span></div><h1 class="split-h">This seat isn’t on <em>the seating chart.</em></h1><p class="lead">The page you were looking for has moved or never existed. Let’s find your table.</p><div class="btns"><a class="btn" href="index.html">{I["home"]}<span>Back to the hall</span></a>{btn_inq("ghost")}</div></div></section>''')
# ---------- OG image
from PIL import ImageDraw, ImageFilter
import cairosvg, io
og=Image.new('RGB',(1200,630),'#1C1214')
ph=Image.open(GEN.parent/'raw2'/'092.img').convert('RGB'); ph=ph.resize((540,720)).crop((0,45,540,675))
og.paste(ph,(660,0))
mask=Image.linear_gradient('L').rotate(90).resize((200,630)); 
fade=Image.new('RGB',(200,630),'#1C1214'); og.paste(fade,(660,0),mask.transpose(Image.FLIP_LEFT_RIGHT))
lg=Image.open(io.BytesIO(cairosvg.svg2png(url=str(BR/'eaglesnest-stacked-dark.svg'),output_width=470))).convert('RGBA')
og.paste(lg,(110,80),lg); og.save(AS/'og-image.jpg',quality=86)
# ---------- write
def absu(h):
    return re.sub(r'(href|src|srcset)="(?!https?:|tel:|mailto:|sms:|#|data:)([^"]+)"',lambda m:m.group(1)+'="'+(', '.join('/eaglesnest/'+x.strip() for x in m.group(2).split(',')) if m.group(1)=='srcset' else '/eaglesnest/'+m.group(2))+'"',h)
for fname,title,desc,body,k in PAGES:
    h=page(fname,title,desc,body,**k)
    if fname=='404.html':
        h=absu(h).replace('<meta name="robots" content="index,follow">','<meta name="robots" content="noindex">')
        h=re.sub(r'<script type="application/ld\+json">.*?</script>','',h)
    (OUT/fname).write_text(h,encoding='utf-8')
(OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if f=="index.html" else f}</loc><lastmod>2026-11-30</lastmod><priority>{"1.0" if f=="index.html" else "0.8"}</priority></url>' for f,*_ in PAGES if f!='404.html')+'</urlset>\n')
llms=[f'# {NAME}','',f'> {DESC} An indoor banquet hall and ballroom in the Arlington area of Jacksonville, Florida.','',
 '## Key facts',f'- Address: {ADDR1}, {CITY}, {REGION} {ZIP}',f'- Phone: {PHONE}',f'- Google rating: {RATING} out of 5 from {RCOUNT} reviews',
 '- Events: '+', '.join(EVENTS),'- Amenities: indoor ballroom, DJ booth, on-site kitchen, outside food allowed, large free parking lot, wheelchair-accessible entrance, parking and restrooms, credit and debit cards accepted',
 '- Themed décor: color stories photographed at the hall include Winter Wonderland, Royal Purple & Gold, Black & Gold, Red & Teal, Teal & Silver, Navy & Greenery, and bright children\'s party themes',
 '- Pricing, capacity and availability: by inquiry (call or use the inquiry page)',f'- Facebook: {FB}','','## Pages']+[f'- [{t.split(" | ")[0]}]({BASE}{"" if f=="index.html" else f}): {d}' for f,t,d,b,k in PAGES if f!='404.html']
(OUT/'llms.txt').write_text('\n'.join(llms)+'\n')
(OUT/'.nojekyll').write_text('')
(OUT/'README.md').write_text(f'# {NAME}\n\nWebsite by RGWebD. Generated by `_generator/build.py`.\n')
g=OUT/'_generator'; g.mkdir()
for f in ['build.py','data.py','icons.py','photos.py']: shutil.copy(GEN/f,g/f)
shutil.copytree(GEN/'src',g/'src')
bad=[]
for f in OUT.rglob('*.html'):
    if f.name=='404.html': continue
    for v in re.findall(r'(?:href|src)="([^"]+)"',f.read_text()):
        if re.match(r'(https?:|tel:|mailto:|sms:|#|data:)',v): continue
        t=(f.parent/v.split('#')[0].split('?')[0]).resolve()
        if not t.exists(): bad.append((f.name,v))
print('broken internal links:',bad[:10] if bad else 0)
txt=' '.join(re.sub('<[^>]+>',' ',(OUT/f).read_text()) for f,*_ in PAGES)
hed=re.findall(r'per their|from their site|their website|according to|please confirm|call to confirm|unconfirmed|premier|guarantee|\{[A-Z_]+\}',txt,re.I)
print('hedges/banned:',hed or 0)
print('pages',len(PAGES),'->',OUT)
