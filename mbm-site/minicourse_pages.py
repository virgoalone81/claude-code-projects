"""Get Heard and Paid minicourse pages in the book-funnel brand (mbb: obsidian, cream, gold, Fraunces + Montserrat).

- sales.html     -> /get-heard-and-paid-course (page 47204397), one Raw HTML block
- co-top.html    -> /get-heard-and-paid-97 checkout, top section block (replaces the old ticker block)
- co-get.html    -> checkout, "what you get" block above the form
- co-how.html    -> checkout, "how it works" block
- co-secure.html -> checkout, secure-payment badge under the pay button
- welcome.html   -> /get-heard-and-paid-97-welcome (page 47204400)

Prices: every "today's price" sits in <span data-price>$497</span> or .tk-price, so the 72-hour sale block
(coupon72.js, appended to the first block of the sales page and checkout) can show $97 while it runs and
fall back to $497 on its own. #ghpTicker is the regular price strip; the sale block hides it while it runs.
Copy: PASTOR, one response line at the end, fourth-grade words, no banned words (checked at build).
"""
import os, re, html, json
from books import CSS, FONT_LINK, JS, E, SITE
from offers import OCSS, prog
from post_pages import FOOT

CO = "/get-heard-and-paid-97?utm_source=website&utm_medium=sales-page&utm_campaign=paid-course&utm_content="
COURSE = SITE + "/school/course/get-heard-and-paid"
VIDEO = "https://d1yei2z3i6k35z.cloudfront.net/8133091/6b1f2522abe799.98205916_MBM-01-minicourse-29s-web.mp4"
POSTER = "https://d1yei2z3i6k35z.cloudfront.net/8133091/6aff81d8a47fe9.40129411_MBM-01-signup-poster.jpg"
P = '<span data-price>$497</span>'

MCSS = r"""
.mbb .strip{display:flex;justify-content:center;align-items:baseline;gap:14px;flex-wrap:wrap;padding:12px 16px;border-bottom:1px solid rgba(212,175,55,.25);background:#0C0A06}
.mbb .strip .tk-label{margin:0;font-size:11px;font-weight:700;letter-spacing:.26em;text-transform:uppercase;color:#D4AF37}
.mbb .strip .tk-price{margin:0;font-family:Fraunces,Georgia,serif;font-weight:700;font-size:24px;color:#F3E2A6}
.mbb .strip .tk-quote{margin:0;font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:#98917E}
.mbb .vv{position:relative;width:100%;max-width:340px;aspect-ratio:9/16;margin:34px auto 0;border-radius:16px;overflow:hidden;background:#0B0B0B;border:1px solid rgba(212,175,55,.6);box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 0 6px rgba(212,175,55,.06)}
.mbb .vv video{display:block;width:100%;height:100%;object-fit:cover}
.mbb .vv .play{position:absolute;left:50%;bottom:18px;transform:translateX(-50%);display:inline-flex;align-items:center;gap:10px;border:0;border-radius:999px;background:linear-gradient(110deg,#9A7623,#F3E2A6 50%,#B8923D);color:#231A03;font:800 12.5px/1 Montserrat,Arial,sans-serif;letter-spacing:.2em;text-transform:uppercase;padding:13px 22px 13px 18px;cursor:pointer;box-shadow:0 10px 24px rgba(0,0,0,.45);white-space:nowrap}
.mbb .vv .play i{display:block;border-style:solid;border-width:7px 0 7px 12px;border-color:transparent transparent transparent #231A03}
.mbb .vv.on .play{display:none}
.mbb .heroact{margin:30px auto 0;max-width:460px}
.mbb .heroact .btn{display:block;width:100%}
.mbb .heroact small,.mbb .under{display:block;text-align:center;color:#98917E;font-size:12.5px;margin-top:10px}
.mbb .light .under{color:#8C846F}
.mbb .pull{border-left:3px solid #B8923D;background:#fff;padding:20px 24px;border-radius:0 6px 6px 0;margin:26px 0;box-shadow:0 10px 30px rgba(60,40,10,.06)}
.mbb .pull p{margin:0;font-family:Fraunces,Georgia,serif;font-weight:600;font-size:21px;line-height:1.35;color:var(--ink)!important}
.mbb .bonus{max-width:620px;margin:30px auto 0;text-align:left;border:1px solid rgba(212,175,55,.45);border-radius:8px;padding:22px 24px;background:linear-gradient(180deg,rgba(212,175,55,.10),rgba(212,175,55,.02))}
.mbb .bonus .tag{display:inline-block;font-size:10.5px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#231A03;background:linear-gradient(110deg,#B8923D,#F3E2A6 55%,#D4AF37);border-radius:30px;padding:6px 12px;margin-bottom:10px}
.mbb .bonus h3{margin:0 0 4px;font-family:Fraunces,Georgia,serif;font-weight:650;font-size:22px;color:var(--cream)}
.mbb .bonus p{margin:0;color:#CFC5AB;font-size:15px}
.mbb .stack{width:100%;max-width:620px;margin:34px auto 0;border-collapse:collapse;text-align:left;font-size:15px}
.mbb .stack td{padding:13px 16px;border-bottom:1px solid rgba(212,175,55,.18);color:#CFC5AB}
.mbb .stack td:last-child{text-align:right;white-space:nowrap;color:var(--cream);font-weight:600}
.mbb .stack tr.tot td{color:var(--cream);font-weight:700;border-top:1px solid rgba(212,175,55,.45)}
.mbb .stack tr.pay td{color:#D4AF37;font-weight:800;font-size:17px;border-bottom:0}
.mbb .stack tr.pay td:last-child{color:#F3E2A6}
.mbb .stack small{display:block;color:#98917E;font-size:12px;font-weight:500}
.mbb .proof{text-align:left;display:grid;grid-template-columns:1.15fr .85fr;gap:28px;align-items:start;margin-top:30px}
.mbb .quote{background:#fff;border-radius:8px;padding:28px 30px;box-shadow:0 10px 30px rgba(60,40,10,.06);border-top:3px solid var(--gold2)}
.mbb .quote .st{color:var(--gold2);letter-spacing:3px;margin-bottom:10px}
.mbb .quote p{font-family:Fraunces,Georgia,serif;font-style:italic;font-weight:600;font-size:19px!important;line-height:1.45;color:var(--ink)!important;margin:0 0 14px}
.mbb .quote small{font-size:11.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--gold2);font-weight:700}
.mbb .creds{list-style:none;margin:0;padding:0}
.mbb .creds li{padding:14px 0 14px 30px;position:relative;border-bottom:1px solid #E3D6BC;color:var(--ink);font-weight:600;font-size:15.5px}
.mbb .creds li:before{content:"";position:absolute;left:4px;top:21px;width:10px;height:10px;border:1px solid #B8923D;transform:rotate(45deg)}
.mbb .ps{max-width:720px;margin:0 auto;text-align:left}
.mbb .ps p{color:#CFC5AB;font-size:17px}
.mbb .ps b{color:#D4AF37}
.mbb .steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:28px;text-align:left}
.mbb .steps>div{background:#fff;border-radius:8px;padding:22px 22px;box-shadow:0 10px 30px rgba(60,40,10,.06);border-top:3px solid #E6DCC6}
.mbb .steps b{display:block;font-family:Fraunces,Georgia,serif;font-size:28px;color:#B8923D;line-height:1;margin-bottom:8px}
.mbb .steps h4{margin:0 0 6px;font-size:16px;color:var(--ink)}
.mbb .steps p{margin:0;font-size:14.5px!important}
.mbb .cohero{background:radial-gradient(900px 360px at 50% -10%,rgba(212,175,55,.16),transparent 62%),var(--dark);padding:30px 0 40px;text-align:center}
.mbb .cohero h1{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:clamp(28px,4.4vw,44px);line-height:1.12;color:var(--cream);max-width:820px;margin:14px auto 12px}
.mbb .cohero .sub{color:#CFC5AB;font-size:17px;max-width:640px;margin:0 auto}
.mbb .coget{background:var(--cream2);color:var(--ink);padding:34px 24px 10px;border-radius:8px}
.mbb .coget h3{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:22px;color:var(--ink);margin:0 0 12px}
.mbb .coget ul{list-style:none;margin:0;padding:0}
.mbb .coget li{position:relative;padding:8px 0 8px 28px;color:var(--ink2);font-size:15.5px;line-height:1.5}
.mbb .coget li:before{content:"✓";position:absolute;left:2px;top:8px;color:#9A7623;font-weight:800}
.mbb .coget p{color:var(--ink2);font-size:15.5px}
.mbb .coget p b{color:var(--ink)}
.mbb .secure{display:flex;gap:14px;align-items:center;max-width:520px;margin:16px auto 0;padding:14px 18px;border:1px solid rgba(212,175,55,.55);border-radius:8px;background:#100D08;color:#CFC5AB;font-size:13.5px;text-align:left}
.mbb .secure svg{flex:0 0 34px}
.mbb .secure b{display:block;color:#F3E2A6;letter-spacing:.14em;text-transform:uppercase;font-size:12px;margin-bottom:2px}
@media (max-width:820px){.mbb .proof{grid-template-columns:1fr}.mbb .steps{grid-template-columns:1fr}}
"""

LOCK = ('<svg viewBox="0 0 34 34" width="34" height="34" aria-hidden="true"><defs><linearGradient id="lk" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#9A7623"/><stop offset=".5" stop-color="#F3E2A6"/><stop offset="1" stop-color="#B8923D"/></linearGradient></defs>'
        '<rect x="6" y="15" width="22" height="16" rx="3" fill="url(#lk)"/><path d="M11 15v-4a6 6 0 0 1 12 0v4" fill="none" stroke="url(#lk)" stroke-width="2.6"/>'
        '<circle cx="17" cy="22" r="2.4" fill="#100D08"/><rect x="16" y="23" width="2" height="4" fill="#100D08"/></svg>')

MODULES = [
    ("Own what you make", "Know what a label takes, and protect your songs before they go out.", ""),
    ("Record at a high level at home", "Map your recording chain, record a clean vocal and finish your mix.", ""),
    ("Finish songs that sound finished", "Fix the weak pillar, build chords on purpose and land the hook early.",
     "Inside: all 10 HOT BEATS Vol. X beats, the companion guide and the license."),
    ("Release on purpose", "Name your listener, release with a plan and promote without fake plays.", ""),
    ("Get on the radio", "Score your song, pick the stations that can say yes and send a clean pitch.", ""),
    ("Get paid", "Pick your income streams, set a real price and build your first offer.", ""),
    ("Your one-page plan", "Pull it all into one page you put to work the day you finish.", ""),
]

GETS = [
    ("All 7 modules, open the minute you join", ""),
    ("A video, an audio talk and a one-page summary for every module", "Learn on your phone, in the car or on a break"),
    ("24 written lessons", "Each one has one action step and a way to check your work"),
    ("A one-page plan you build as you go", "Done in 7 days or less"),
    ("Every update I add", "At no extra cost"),
    ("Finish all 7, and you earn PRO by your name in my artist community", "Plus a 15-minute call with me to put your plan to work"),
]

FAQ = [
    ("Is this a subscription?", "No. It's one payment, and it never charges again. The minicourse is yours to keep, with every update I add."),
    ("How long does it take?", "As fast as you want. All 7 modules open the minute you join. Move fast, and you can finish in under 24 hours. Or take the full 7 days, one module a day."),
    ("Do I need a label, a team or expensive gear?", "No. The minicourse is built for artists working from home with what they already have."),
    ("How do artists get paid?", "Artists get paid seven main ways: streams, shows, sync placements in TV, film, ads and games, songwriting and publishing royalties, services like producing and mixing, merch, and teaching. Streams mostly help people find you. Offers pay you. Module 6 shows you how to pick your two income streams, set a real price, build your first paid offer and send it to the five places on your list."),
    ("How do I make money from my music without a label?", "Own your music before you release it, release it with a plan, and put a priced offer in front of the people who buy it. When they buy, you get paid. Get Heard and Paid walks you through all 7 moves, from protecting your songs in Module 1 to sending your first paid offer in Module 6."),
    ("How do I get my music heard?", "Name the one listener your music is for, set your release date at least 3 weeks out with a pre-save link, show up where that listener already spends time, and pitch the radio stations that can say yes. Modules 4 and 5 walk you through each step."),
    ("Can my song get on the radio without a label?", "Yes. College, community and internet stations play artists without a label. Score your song first, build a list of 10 stations in your genre that can say yes, and send a short, clean pitch. Module 5 shows you how."),
    ("How do artists get paid from Spotify and Apple Music streams?", "Each stream pays a small fraction of a cent, shared between the owner of the recording and the songwriters and publishers. That's why streaming works best as a way for people to find you, not as your income plan. Register your songs with a performing rights organization so the songwriting side reaches you, then lead with offers that pay more per sale."),
    ("Do I have to pay for everything myself?", "You need less than you think. You can record radio-ready songs at home with what you already have, release through a distributor and promote without paying for fake plays. Module 2 shows you how to set up a home studio with the gear you already own."),
    ("Who teaches Get Heard and Paid?", "Terrance Wilburn: artist, producer and engineer, author of 15 books, and valedictorian of Full Sail University's music business program. In 2009, he worked studio sessions at King of Crunk Studios."),
    ("Who is this for?", "Singers, rappers, songwriters and producers, 18 and older, who are ready to run their music like a business."),
    ("Can I get a refund?", "All sales are final, so ask me anything before you buy: info@musicbizmanifesto.com."),
]

QUOTE = ("I went from stuck and unsure to writing, creating, and confidently sharing my music in just weeks! Terrance's insights "
         "gave me the lightbulb moment I needed to finally see the path forward and make my dream a reality!")

VID_JS = """<script>(function(){var v=document.querySelector('.mbb .vv');if(!v)return;var b=v.querySelector('.play'),m=v.querySelector('video');
b.addEventListener('click',function(){v.classList.add('on');m.setAttribute('controls','');m.play()});
m.addEventListener('ended',function(){v.classList.remove('on');m.removeAttribute('controls')})})();</script>"""


def gi(a, b):
    return f'{E(a)}<span class="gi">{E(b)}</span>'


def cta(where, label="Get the minicourse for "):
    return f'<a class="btn" data-cta="{where}" href="{CO}{where}">{E(label)}{P}</a>'


def strip():
    return ('<div class="strip" id="ghpTicker"><p class="tk-label">Get Heard and Paid &middot; Price now</p>'
            '<p class="tk-price">$497</p><p class="tk-quote">One payment &middot; Yours to keep</p></div>')


def faq_ld():
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}, ensure_ascii=False)


def sales():
    mods = '<ol class="mods">' + "".join(
        f'<li class="rv"><div><b>{E(t)}</b><span>{E(d)}</span>'
        + (f'<span style="display:block;color:#9A7623;font-weight:600;margin-top:4px">{E(x)}</span>' if x else "")
        + '</div></li>' for t, d, x in MODULES) + "</ol>"
    gets = "".join(f'<li>{E(a)}{f"<small>{E(b)}</small>" if b else ""}</li>' for a, b in GETS)
    faqs = "".join(f'<details class="rv"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in FAQ)
    return f"""<!-- MBM MINICOURSE SALES PAGE START -->{FONT_LINK}<style>{CSS}{OCSS}{MCSS}</style>
<script type="application/ld+json">{faq_ld()}</script>
<div class="mbb">
{strip()}
<section class="ohero"><div class="w">
<span class="okick rv">The Get Heard and Paid minicourse</span>
<h1 class="rv">{gi("Get Heard And Paid ", "Without A Label.")}</h1>
<p class="sub rv" data-d="1">A 7-module minicourse built for speed. All 7 modules open on day one, so you go from songs on your hard drive to your one-page plan in 7 days or less. How fast depends on how bad you want it.</p>
<div class="vv rv" data-d="2"><video playsinline preload="none" poster="{POSTER}" aria-label="Get Heard and Paid, from Terrance Wilburn"><source src="{VIDEO}" type="video/mp4"></video><button class="play" type="button" aria-label="Play the video"><i></i>Play &middot; 0:29</button></div>
<div class="heroact rv">{cta("top")}<small>One payment. It never charges again.</small></div>
</div></section>

<section class="light"><div class="n">
<p class="kick rv">You make the music</p>
<h2 class="rv">{gi("You Want It Heard. ", "You Want It To Pay You.")}</h2>
<p class="rv">You already do the hard part. You write, you record, you finish songs. You're serious about this.</p>
<p class="rv">What's left is the business side: who owns your songs, where the money moves, and how to set a price you can say out loud.</p>
<div class="pull rv"><p>Talent gets you heard. The business side gets you paid.</p></div>
<p class="rv">Every month you run your music without a plan, <b>the songs sit, the price sits, and somebody slower than you moves first.</b></p>
<p class="rv">In 2009, I worked studio sessions at King of Crunk Studios. My name isn't in the album credits. Module 1 makes sure that never happens to you.</p>
<p class="rv">I've paid over $140,000 in college tuition to learn how this business works, plus tens of thousands of dollars and thousands of hours putting it into practice. This minicourse hands you the part that pays.</p>
</div></section>

<section class="light2"><div class="n">
<p class="kick rv">Inside the minicourse</p>
<h2 class="rv">{gi("Seven Modules. ", "One Move Each.")}</h2>
<p class="rv">Every module ends with one action. You don't read about the business. You run it.</p>
{mods}
</div></section>

<section class="darks"><div class="n center">
<p class="kick rv" style="color:#D4AF37">What you get</p>
<h2 class="rv">{gi("Everything Opens ", "The Minute You Join.")}</h2>
<ul class="get rv">{gets}</ul>
<div class="bonus rv"><span class="tag">Bonus, inside Module 3</span><h3>HOT BEATS Vol. X</h3><p>All 10 beats, the companion guide and the license. Potentially a $2,970 value.</p></div>
<table class="stack rv"><tbody>
<tr><td>The Get Heard and Paid minicourse, 7 modules</td><td>$497</td></tr>
<tr><td>Bonus: HOT BEATS Vol. X</td><td>$2,970</td></tr>
<tr><td>Finish all 7: PRO in my artist community</td><td>$97</td></tr>
<tr><td>Finish all 7: a 15-minute call with me</td><td>$125</td></tr>
<tr class="tot"><td>Total potential value</td><td>$3,689</td></tr>
<tr class="pay"><td>You pay<small>One payment. Yours to keep.</small></td><td>{P}</td></tr>
</tbody></table>
<div class="heroact rv">{cta("stack")}<small>One payment. It never charges again.</small></div>
</div></section>

<section class="light"><div class="w">
<div class="center"><p class="kick rv">Picture it</p><h2 class="rv">{gi("Twenty-Four Hours ", "From Now.")}</h2></div>
<div class="future rv" style="max-width:760px;margin:20px auto 0;background:#fff;border-left-color:#B8923D;box-shadow:0 10px 30px rgba(60,40,10,.06)"><p style="color:var(--ink)">You opened Module 1 last night. Your songs are protected. Your next release has a date and a pre-save link. You know which stations can say yes, and you have a price you can say without apologizing.</p><small style="color:#9A7623">Move that fast, and your plan is in your hands tomorrow</small></div>
<div class="proof">
<div class="quote rv"><div class="st">★★★★★</div><p>“{E(QUOTE)}”</p><small>Serita</small></div>
<div class="rv"><p style="margin-top:0">I'm Terrance Wilburn: artist, producer and engineer.</p><ul class="creds"><li>Author of 15 books</li><li>Studio sessions at King of Crunk Studios, 2009</li><li>Guest on Speak Yo Mind Radio</li><li>Valedictorian, Full Sail University music business</li></ul></div>
</div>
<div class="heroact rv" style="max-width:460px">{cta("picture")}<small class="under">Or picture next month looking just like this one.</small></div>
</div></section>

<section class="light2"><div class="n">
<div class="center"><p class="kick rv">Questions artists ask</p><h2 class="rv">{gi("Before You ", "Join.")}</h2></div>
<div class="faq">{faqs}</div>
</div></section>

<section class="darks"><div class="w">
<div class="ps">
<p class="rv"><b>P.S.</b> All 7 modules open on day one. Finish in 7 days or less, and you have your one-page plan to get heard and paid without a label.</p>
<p class="rv"><b>P.P.S.</b> One payment gets you all 7 modules and all 10 HOT BEATS Vol. X beats. It's yours to keep, with every update I add.</p>
</div>
<div class="price rv"><span class="now tk-price">$497</span><span class="terms">One payment &middot; Yours to keep</span></div>
<p class="resp rv">Click the gold button. All 7 modules open the minute you pay.</p>
<div class="heroact" style="margin-top:6px">{cta("ps")}</div>
</div></section>
{FOOT}
</div>{JS}{VID_JS}
<!-- MBM MINICOURSE SALES PAGE END -->"""


def co_top():
    return f"""<!-- MBM MINICOURSE CHECKOUT TOP -->{FONT_LINK}<style>{CSS}{OCSS}{MCSS}
html,body{{background:#FBF8F1}}
</style><div class="mbb">
{strip()}
<section class="cohero"><div class="w">
<span class="okick">Get Heard and Paid &middot; Checkout</span>
<h1>{gi("Your Minicourse Opens ", "The Minute You Pay.")}</h1>
<p class="sub">All 7 modules, every lesson and HOT BEATS Vol. X. One payment of {P}, and it's yours to keep.</p>
</div></section></div>{JS}"""


def co_get():
    gets = "".join(f'<li>{E(a)}{(" · " + E(b)) if b else ""}</li>' for a, b in [
        ("All 7 modules, open the minute you pay", ""),
        ("A video, an audio talk and a one-page summary for every module", ""),
        ("24 written lessons, each with one action step and a way to check your work", ""),
        ("Your one-page plan, built as you go, in 7 days or less", ""),
        ("Bonus: all 10 HOT BEATS Vol. X beats, the companion guide and the license, inside Module 3", "potentially a $2,970 value"),
        ("Every update I add, at no extra cost", "")])
    return f"""<div class="mbb" style="background:transparent"><div class="coget"><h3>What you get</h3><ul>{gets}</ul></div></div>"""


def co_how():
    return f"""<div class="mbb" style="background:transparent"><div class="coget" style="padding-top:18px;padding-bottom:18px">
<h3>How it works</h3>
<p><b>Today, {P} one time:</b> all 7 modules open the minute you pay, and the minicourse is yours to keep, with every update I add. It never charges again.</p>
<p><b>Finish all 7 modules:</b> you earn PRO by your name in my artist community ($97 value) and a 15-minute call with me ($125 value). You bring your one-page plan, and I show you how to put it to work right away.</p>
<p style="font-size:13.5px;color:#8C846F">All sales are final. Questions first? Email <a href="mailto:info@musicbizmanifesto.com" style="color:#9A7623;text-decoration:underline">info@musicbizmanifesto.com</a>.</p>
</div></div>"""


def co_secure():
    return f"""<div class="mbb" style="background:transparent"><div class="secure">{LOCK}<div><b>Your payment is secure</b>SSL-encrypted checkout. Your card details go straight to Stripe and are never stored on this site.</div></div></div>"""


def welcome():
    return f"""<!-- MBM MINICOURSE WELCOME -->{FONT_LINK}<style>{CSS}{OCSS}{MCSS}</style><div class="mbb">
{prog(["Order complete", "Minicourse unlocked", "Open Module 1"], 2)}
<section class="ohero"><div class="w">
<span class="okick rv">You're in</span>
<h1 class="rv">{gi("The Minicourse Is Yours. ", "Open It Tonight.")}</h1>
<p class="sub rv" data-d="1">Get Heard and Paid is open for you right now, and it stays open, with every update I add. Your bonus, all 10 HOT BEATS Vol. X beats, is inside Module 3.</p>
<div class="heroact rv"><a class="btn" href="{COURSE}">Open the minicourse</a><small>Log in with the email you used at checkout.</small></div>
</div></section>
<section class="light"><div class="w">
<div class="center"><p class="kick rv">How to get in</p><h2 class="rv">{gi("Three Steps. ", "Two Minutes.")}</h2></div>
<div class="steps">
<div class="rv"><b>01</b><h4>New here?</h4><p>Open your email and look for your course login from Terrance Wilburn (info@musicbizmanifesto.com). Tap the link and create your password. Not in your inbox? Check Promotions or Spam.</p></div>
<div class="rv"><b>02</b><h4>Already have a password?</h4><p>Log in with the same email you used at checkout.</p></div>
<div class="rv"><b>03</b><h4>Forgot your password?</h4><p>Tap "Forgot password" on the login page and set a new one in a minute.</p></div>
</div></div></section>
<section class="darks"><div class="n center">
<p class="kick rv" style="color:#D4AF37">Finish all 7 modules</p>
<h2 class="rv">{gi("Earn PRO. ", "Get On A Call With Me.")}</h2>
<p class="rv">I love fast action takers. Finish all 7 modules, and you earn PRO by your name in my artist community and a 15-minute call with me. You bring your one-page plan, and I show you how to put it to work right away.</p>
<div class="future rv"><p>Seven days from now: your one-page plan in your hands and your next release mapped out.</p><small>Picture it</small></div>
<div class="ps" style="margin-top:34px">
<p class="rv"><b>P.S.</b> How fast you get there is up to how bad you want it. Open your first module tonight.</p>
<p class="rv"><b>P.P.S.</b> Module 3 holds all 10 HOT BEATS Vol. X beats, the companion guide and the license. They're yours to use.</p>
</div>
<p class="resp rv">Click the gold button and open Module 1.</p>
<div class="heroact" style="margin-top:6px"><a class="btn" href="{COURSE}">Open my first module</a></div>
</div></section>
{FOOT}
</div>{JS}"""


def prog_bar():
    return ('<div class="prog"><span class="done"><i style="font-style:normal">Order complete</i></span>'
            '<span class="done"><i style="font-style:normal">Minicourse unlocked</i></span><span class="now"><i style="font-style:normal">Open Module 1</i></span></div>')


BAD = re.compile(r"\b(free|independent|indie|workshop|training|subscribe|musicoach|paypal)\b", re.I)


def build():
    return {"sales": sales(), "co-top": co_top(), "co-get": co_get(), "co-how": co_how(), "co-secure": co_secure(), "welcome": welcome()}


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "minicourse")
    os.makedirs(out, exist_ok=True)
    for k, h in build().items():
        open(os.path.join(out, k + ".html"), "w").write(h)
        txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
        if BAD.search(txt):
            print("WORDS", k, BAD.findall(txt))
        print(k, len(h))
