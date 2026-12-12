"""Opt-in thank-you pages in the new brand (deliver first, then one next step).

Lead Funnels rule: keep the promise right on the page, then one next step.
Words come from each page's current copy; only the design and banned words change.
"""
import os, re, html
from books import CSS, FONT_LINK, JS, E, SITE, BOOKS

INBOX = """<div class="inbox rv"><h3>Do this now, or you could miss my emails</h3>
<p>My next emails help you put this to work. Inboxes hide new senders, so take 30 seconds:</p>
<ol><li>Find my email from <b>Terrance Wilburn</b> (info@musicbizmanifesto.com). Check Promotions, Updates, Spam or Junk.</li>
<li>Move it to your main inbox. Gmail: drag it to Primary. In Spam or Junk: open it and tap "Not spam."</li>
<li>Add <b>info@musicbizmanifesto.com</b> to your contacts.</li>
<li>Reply with one word: where it landed, Primary, Promotions or Spam. Your reply tells your inbox my emails belong with you.</li></ol></div>"""

OCSS = """
.mbb .inbox{max-width:720px;margin:30px auto 0;text-align:left;background:rgba(212,175,55,.06);border:1px solid rgba(212,175,55,.3);border-radius:8px;padding:24px 28px}
.mbb .inbox h3{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:22px;color:var(--cream);margin:0 0 8px}
.mbb .inbox p,.mbb .inbox li{color:#CFC5AB;font-size:15.5px}.mbb .inbox ol{margin:10px 0 0 20px;padding:0}.mbb .inbox li{margin:0 0 8px}.mbb .inbox b{color:var(--cream)}
.mbb .win{max-width:720px;margin:26px auto 0;border-left:3px solid var(--gold);padding:14px 0 14px 22px;text-align:left;color:var(--cream);font-size:17px}
.mbb .offer{max-width:780px;margin:30px auto 0;display:grid;grid-template-columns:170px 1fr;gap:28px;align-items:center;text-align:left;background:#fff;border:1px solid #EDE4D1;border-radius:8px;padding:26px 30px;box-shadow:0 14px 34px rgba(60,40,10,.06)}
.mbb .offer img{width:100%;filter:drop-shadow(0 18px 24px rgba(60,40,10,.25))}
.mbb .offer h3{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:26px;color:var(--ink);margin:0 0 8px}
.mbb .offer p{font-size:15.5px!important;color:var(--ink2)}
@media (max-width:820px){.mbb .offer{grid-template-columns:1fr;text-align:center}.mbb .offer img{max-width:150px;margin:0 auto}}
"""

FOOT = f"""<div class="foot"><div class="brand">Music Biz Manifesto <i>· Terrance Wilburn</i></div>
<p>Educational information only. No earnings or results are guaranteed. Published by VIRGO 81 LLC.</p>
<a href="{SITE}/terms">Terms</a>·<a href="{SITE}/privacy">Privacy</a>·<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a></div>"""

PAGES = {
    "release-mistakes-thanks": dict(
        bar="The 7 Biggest Mistakes Before a Release", kick="You're in · Your guide is ready",
        h1=("Open It Now. ", "Start With Mistake #1."),
        sub="I also sent it to your inbox.",
        pdf="https://d1yei2z3i6k35z.cloudfront.net/8133091/6b1bf035b4edd7.60568974_MBM-The-7-Biggest-Release-Mistakes.pdf",
        pdf_label="Download the guide",
        win="Your next step: open the guide to Mistake #1 and run the ownership audit on your next song tonight. The only mistake that matters tonight is the first one.",
        offer=dict(book="surviving", h="Want The Whole Ownership Playbook Tonight?",
                   p="Mistake #1 shows you the 4 pieces of paperwork. Surviving the Music Business walks you through masters, publishing, splits and the paperwork that keeps your music in your name. Digital edition. Instant download. $19.99.",
                   href="/surviving-checkout", label="Get the e-book", small="$19.99 · instant download")),
}


def page(key):
    p = PAGES[key]
    o = p["offer"]
    b = BOOKS[o["book"]]
    return f"""{FONT_LINK}<style>{CSS}{OCSS}</style><div class="mbb">
<div class="top">Music Biz Manifesto <i>· {E(p['bar'])}</i></div>
<section class="hero"><div class="w">
<p class="kick rv" style="color:#D4AF37">{E(p['kick'])}</p>
<h1 class="rv">{E(p['h1'][0])}<span class="gi">{E(p['h1'][1])}</span></h1>
<p class="sub rv" data-d="1">{E(p['sub'])}</p>
<p class="rv" data-d="2" style="margin-top:26px"><a class="btn" href="{p['pdf']}" target="_blank" rel="noopener">{E(p['pdf_label'])}<small>PDF · opens in a new tab</small></a></p>
<p class="win rv">{E(p['win'])}</p>
{INBOX}
</div></section>
<section class="light" style="padding-top:60px"><div class="w center">
<p class="kick rv">Your next step</p>
<div class="offer rv"><div><img src="{b['cover']}" alt="{E(b['title'])} by Terrance Wilburn"></div>
<div><h3>{E(o['h'])}</h3><p>{E(o['p'])}</p><a class="btn" href="{SITE}{o['href']}">{E(o['label'])}<small>{E(o['small'])}</small></a></div></div>
</div></section>
{FOOT}</div>{JS}"""


STEPS_CSS = """
.mbb .steps{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;max-width:940px;margin:30px auto 0;text-align:left}
.mbb .steps div{background:#fff;border:1px solid #EDE4D1;border-radius:6px;padding:24px 24px 20px;box-shadow:0 10px 30px rgba(60,40,10,.05)}
.mbb .steps b{display:block;font-family:Fraunces,Georgia,serif;font-size:30px;color:#B8923D;line-height:1;margin-bottom:10px}
.mbb .steps h4{font-weight:700;font-size:16px;color:var(--ink);margin:0 0 6px}
.mbb .steps p{font-size:15px!important;margin:0;color:var(--ink2)}
@media (max-width:820px){.mbb .steps{grid-template-columns:1fr}}
"""


def library_ty():
    return f"""{FONT_LINK}<style>{CSS}{OCSS}{STEPS_CSS}</style><div class="mbb">
<div class="top">Music Biz Manifesto <i>· The Complete Library</i></div>
<section class="hero"><div class="w">
<p class="kick rv" style="color:#D4AF37">Order confirmed</p>
<h1 class="rv">Your Complete Library <span class="gi">Is Ready.</span></h1>
<p class="sub rv" data-d="1">Thank you for your order. Your receipt and your login are in your email now. All six books are waiting for you.</p>
<p class="rv" data-d="2" style="margin-top:26px"><a class="btn" href="{SITE}/school/course/library">Open my library<small>Use the email and password from your login email</small></a></p>
</div></section>
<section class="light" style="padding-top:60px"><div class="w center">
<p class="kick rv">Three steps</p><h2 class="rv">Start Tonight</h2>
<div class="steps"><div class="rv"><b>01</b><h4>Check your email for your login</h4><p>Your login to the library is in your inbox. Check spam or promotions if you don't see it.</p></div>
<div class="rv"><b>02</b><h4>Download all six books</h4><p>Each book has its own lesson with a download button. Save them to your phone or computer.</p></div>
<div class="rv"><b>03</b><h4>Read them in order</h4><p>Start with The Six-Figure Home Recording Blueprint and 12 Producer Secrets. Then The Radio Ready Report and The Mega Manual. Finish with High-Ticket Music Business Secrets and Surviving the Music Business.</p></div></div>
<div class="offer rv" style="grid-template-columns:1fr"><div><h3>Want Help Putting This To Work?</h3>
<p>In one 60-minute Breakthrough Session, we look at your music, your assets and where you're stuck. Within 48 hours, you get a written plan with clear steps for your next 30 days.</p>
<a class="btn" href="{SITE}/book-your-session">Book my Breakthrough Session<small>Private, one-on-one with Terrance Wilburn</small></a></div></div>
</div></section>
<section class="darks" style="padding:44px 0 10px"><div class="n center"><p class="rv" style="margin:0">Questions about your order? Email <a href="mailto:info@musicbizmanifesto.com" style="color:#D4AF37;text-decoration:underline">info@musicbizmanifesto.com</a></p></div></section>
{FOOT}</div>{JS}"""


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "optin")
    os.makedirs(out, exist_ok=True)
    for k in PAGES:
        h = page(k)
        open(os.path.join(out, f"{k}.html"), "w").write(h)
        txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
        print(k, re.findall(r"\b(free|independent|indie|workshop|training|subscribe|musicoach)\b", txt, re.I) or "clean")
    h = library_ty()
    open(os.path.join(out, "library-thank-you.html"), "w").write(h)
    txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
    print("library-thank-you", re.findall(r"\b(free|independent|indie|workshop|training|subscribe|musicoach)\b", txt, re.I) or "clean")
