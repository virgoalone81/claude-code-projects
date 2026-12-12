"""After-purchase pages for the six book funnels, in the new brand.

- <book>-access: e-book order thank-you. Keeps the native download button (it sits between
  the two blocks). Next step: the paperback, then a short line to the Breakthrough Session.
- <book>-thanks: paperback order thank-you. Next step: the Breakthrough Session, then the
  Complete Library.
Lead Funnels rule for thank-you pages: deliver first, then the next step. No "free", no
"independent", no "Musicoach". Prices are the ones already on the site.
"""
import os, re, html
from books import CSS, FONT_LINK, JS, E, SITE, BOOKS
from guide_pages import GUIDES

GUIDE_PATH = {k: BOOKS[k]["guide_path"] for k in BOOKS}
GUIDE_NAME = {k: GUIDES[k]["guide"] for k in GUIDES if k in BOOKS}

PCSS = """
.mbb .steps{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;max-width:940px;margin:30px auto 0;text-align:left}
.mbb .steps div{background:#fff;border:1px solid #EDE4D1;border-radius:6px;padding:24px 24px 20px;box-shadow:0 10px 30px rgba(60,40,10,.05)}
.mbb .steps b{display:block;font-family:Fraunces,Georgia,serif;font-size:30px;color:#B8923D;line-height:1;margin-bottom:10px}
.mbb .steps h4{font-weight:700;font-size:16px;color:var(--ink);margin:0 0 6px}
.mbb .steps p{font-size:15px!important;margin:0;color:var(--ink2)}
.mbb .offer{max-width:780px;margin:34px auto 0;display:grid;grid-template-columns:170px 1fr;gap:28px;align-items:center;text-align:left;background:#fff;border:1px solid #EDE4D1;border-radius:8px;padding:26px 30px;box-shadow:0 14px 34px rgba(60,40,10,.06)}
.mbb .offer img{width:100%;filter:drop-shadow(0 18px 24px rgba(60,40,10,.25))}
.mbb .offer h3{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:26px;color:var(--ink);margin:0 0 8px}
.mbb .offer p{font-size:15.5px!important;color:var(--ink2)}
.mbb .smallnext{max-width:720px;margin:26px auto 0;text-align:center;font-size:15.5px;color:var(--ink2)}
.mbb .smallnext a{color:#9A7623;text-decoration:underline;font-weight:600}
@media (max-width:820px){.mbb .steps{grid-template-columns:1fr}.mbb .offer{grid-template-columns:1fr;text-align:center}.mbb .offer img{max-width:150px;margin:0 auto}}
"""

FOOT = f"""<div class="foot"><div class="brand">Music Biz Manifesto <i>· Terrance Wilburn</i></div>
<p>Educational information only. No earnings or results are guaranteed. Digital sales are final. Published by VIRGO 81 LLC.</p>
<a href="{SITE}/terms">Terms</a>·<a href="{SITE}/privacy">Privacy</a>·<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a></div>"""


def access_top(key):
    b = BOOKS[key]
    return f"""{FONT_LINK}<style>{CSS}{PCSS}</style>{button_css("__BTNID__")}<div class="mbb">
<div class="top">Music Biz Manifesto <i>· {E(b['title'])}</i></div>
<section class="hero"><div class="w">
<p class="kick rv" style="color:#D4AF37">Purchase complete · Your e-book is ready</p>
<h1 class="rv">Good. <span class="gi">Now Use It.</span></h1>
<p class="sub rv" data-d="1">Your {E(b['title'])} order is confirmed. Tap the button below to download it. I also emailed you the link so you can get back to it later.</p>
<p class="pos rv" data-d="2">Added the audiobook, the minicourse or the Planner? Your login arrives in a separate email.</p>
</div></section></div>{JS}"""


def access_after(key):
    b = BOOKS[key]
    return f"""{FONT_LINK}<style>{CSS}{PCSS}</style><div class="mbb">
<section class="light" style="padding-top:60px"><div class="w center">
<p class="kick rv">Do this before you close the tab</p>
<h2 class="rv">Three Moves. <span class="gi">Tonight.</span></h2>
<div class="steps"><div class="rv"><b>01</b><h4>Download it</h4><p>Don't trust yourself to come back later. Put the file where you actually read.</p></div>
<div class="rv"><b>02</b><h4>Pick one problem</h4><p>Don't try to fix everything tonight. Pick the pressure point that made you buy.</p></div>
<div class="rv"><b>03</b><h4>Take one move</h4><p>Read until you find the next action. Then stop reading and do it.</p></div></div>
<div class="offer rv"><div><img src="{b['cover']}" alt="{E(b['title'])} paperback"></div>
<div><h3>Want It On Paper Too?</h3><p>A real {b['size']} paperback of {E(b['title'])} for your desk, your shelf or your studio. $29.95 plus $9.99 U.S. shipping and handling.</p>
<a class="btn" href="{SITE}{b['pb_path']}">Get the paperback<small>Mailed to your door</small></a></div></div>
<p class="smallnext rv">Want help putting this to work in your business? <a href="{SITE}/breakthrough-page">Book a Breakthrough Session.</a></p>
</div></section>
<section class="darks" style="padding:44px 0 10px"><div class="n center"><p class="rv" style="margin:0">Questions about your order? Email <a href="mailto:info@musicbizmanifesto.com" style="color:#D4AF37;text-decoration:underline">info@musicbizmanifesto.com</a></p></div></section>
{FOOT}</div>{JS}"""


def thanks_page(key):
    b = BOOKS[key]
    gname, gpath = GUIDE_NAME[key], GUIDE_PATH[key]
    return f"""{FONT_LINK}<style>{CSS}{PCSS}</style><div class="mbb">
<div class="top">Music Biz Manifesto <i>· {E(b['title'])}</i></div>
<section class="hero"><div class="w">
<p class="kick rv" style="color:#D4AF37">Order confirmed</p>
<h1 class="rv">Your Copy Of {E(b['title'])} <span class="gi">Is On The Way.</span></h1>
<p class="sub rv" data-d="1">Thank you for your order. A receipt is in your email now. Here's what happens next.</p>
</div></section>
<section class="light" style="padding-top:56px"><div class="w center">
<div class="steps"><div class="rv"><b>01</b><h4>We pack and ship your book</h4><p>Your paperback is packed and mailed to the address you entered. You'll get an email when it ships.</p></div>
<div class="rv"><b>02</b><h4>Check your email for logins</h4><p>Added the audiobook, the minicourse or the Planner? Your logins are in your inbox. Check spam or promotions if you don't see them.</p></div>
<div class="rv"><b>03</b><h4>Start before the book arrives</h4><p>Get <a href="{SITE}{gpath}" style="color:#9A7623;text-decoration:underline">{E(gname)}</a> and use it while your book is in the mail.</p></div></div>
<div class="offer rv" style="grid-template-columns:1fr"><div><h3>Want Help Putting This To Work?</h3>
<p>In one 60-minute Breakthrough Session, we look at your music, your assets and where you're stuck. Within 48 hours, you get a written plan with clear steps for your next 30 days.</p>
<a class="btn" href="{SITE}/breakthrough-page">Book my Breakthrough Session<small>Private, one-on-one with Terrance Wilburn</small></a></div></div>
<p class="smallnext rv">Want all six books in one download? <a href="{SITE}/library">See the Complete Library.</a></p>
</div></section>
<section class="darks" style="padding:44px 0 10px"><div class="n center"><p class="rv" style="margin:0">Questions about your order? Email <a href="mailto:info@musicbizmanifesto.com" style="color:#D4AF37;text-decoration:underline">info@musicbizmanifesto.com</a></p></div></section>
{FOOT}</div>{JS}"""


def button_css(btn_id):
    b = "#" + btn_id
    return f"""<style>{b}{{background:linear-gradient(110deg,#9A7623 0%,#D4AF37 35%,#F3E2A6 60%,#D4AF37 80%,#9A7623 100%)!important;color:#231A03!important;border:0!important;border-radius:4px!important;box-shadow:0 14px 34px rgba(212,175,55,.22)!important;width:100%!important;max-width:420px!important;margin:0 auto!important;padding:18px 24px!important;box-sizing:border-box!important;display:block!important}}
{b} *{{color:#231A03!important;font-family:Montserrat,Arial,sans-serif!important;font-weight:800!important;letter-spacing:.12em!important;text-transform:uppercase!important;font-size:15px!important}}</style>"""


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "post")
    os.makedirs(out, exist_ok=True)
    bad = re.compile(r"\b(free|independent|indie|workshop|training|subscribe|musicoach)\b", re.I)
    for k in BOOKS:
        for name, fn in (("access-top", access_top), ("access-after", access_after), ("thanks", thanks_page)):
            h = fn(k)
            open(os.path.join(out, f"{k}-{name}.html"), "w").write(h)
            txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
            if bad.search(txt):
                print("WORDS", k, name, bad.findall(txt))
        print(k, "ok")
