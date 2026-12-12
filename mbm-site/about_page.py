"""About page (/about, page 46501731) in the new brand.

Words and links come from the current page. Changes:
  - "independent artists" -> "artists, producers and songwriters" (banned word; home page wording)
  - "Get Heard and Paid as an Independent Artist" -> "Get Heard and Paid" (same as the textbook pages)
  - FAQ "Is there a free way to start?" -> "Where do I start?"; Starter Kit (retired) -> Growth Diagnostic
  - "free review copy" -> "review copy at no charge"
  - "who want to earn from their music" -> "who want to build a music business" (no money talk)
  - Last updated: November 2026 -> December 2026
Writes out/about/page.html (one block) and out/about/faq.json (the same FAQ, for the page's schema).
"""
import os, re, html, json
from books import CSS, FONT_LINK, JS, E, SITE, BOOKS

LEAD = ("The Music Biz Manifesto is a six-book series and textbook by music producer and engineer Terrance Wilburn. "
        "It teaches artists, producers and songwriters to make, market and sell their music without a label. "
        "The Textbook Edition puts all six books in one volume, with a 15-week course guide and a classroom workbook.")
AUTHOR = ("Terrance Wilburn is a music producer, engineer and author of The Music Biz Manifesto, a six-book series and "
          "textbook that teaches artists, producers and songwriters to make, market and sell their music without a label.")
FACTS = [
    ("Author", "Terrance Wilburn"),
    ("Series", "The Music Biz Manifesto, 6 books"),
    ("Textbook", "The Music Biz Manifesto: Textbook Edition, November 2026, 498 pages"),
    ("Formats", "e-book now; hardcover (ISBN 979-8-14-033084-2) coming to Amazon"),
    ("Publisher", "VIRGO 81 LLC"),
    ("Minicourse", "Get Heard and Paid, 7 modules, all open on day one"),
    ("For teachers", "a 15-week course guide, graded projects, a 4-point rubric and a classroom workbook"),
    ("Based in", "Central Florida"),
    ("Contact", '<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a>'),
    ("Last updated", "December 2026"),
]
SIX = [
    ("six", "build a home studio for almost nothing"),
    ("ps", "music theory the producer's way, from intervals to modes"),
    ("radio", "how radio and the industry decide who gets heard"),
    ("mega", "15 sales letters and four reports on selling your music"),
    ("ht", "set a real price and find your first ten buyers"),
    ("surviving", "own your masters, your rights and your career"),
]
A = lambda href, text: f'<a href="{href}" target="_blank" rel="noopener">{text}</a>'
CREDS = [
    f"B.S. in Music Business, Full Sail University, class valedictorian, May 2023 ({A('https://vimeo.com/826905983#t=35m16s', 'watch Full Sail announce it at 35:16')})",
    f"First engineer assistant at King of Crunk Studios on Lil Jon's album <i>Crunk Rock</i>, 2009 ({A('https://www.youtube.com/shorts/vlG0M2lglPI', 'watch the studio footage')})",
    f"Author of 15 published books ({A('https://www.amazon.com/stores/author/B07B9J82SH', 'Amazon author page')}, {A('https://www.goodreads.com/author/show/17828380.Terrance_Wilburn', 'Goodreads')})",
    f"Interviewed on {A('https://creators.spotify.com/pod/profile/mzhiphop/episodes/Surviving-The-Music-Business-e317b77', 'Speak Yo Mind Radio, episode 545 (April 7, 2025)')} about <i>Surviving the Music Business</i>",
    f"Teaches artists on YouTube at {A('https://www.youtube.com/@MusicBizManifesto', '@MusicBizManifesto')}",
]
FAQ = [
    ("What is The Music Biz Manifesto?", "A six-book series and textbook by Terrance Wilburn on making, marketing and selling music without a label. Each book solves one problem: build, create, get heard, market, get paid and own it."),
    ("Who is it for?", "Artists, producers and songwriters who want to build a music business without a label, and teachers of music business classes."),
    ("What's in the Textbook Edition?", "All six books in order, an overview of the seven-part system, a 15-week course guide, a 90-day roadmap and a classroom workbook."),
    ("Can I teach a class with it?", "Yes. It has a week-by-week schedule, graded projects, a 4-point rubric and discussion questions for each book. Instructors can email info@musicbizmanifesto.com for a review copy at no charge."),
    ("Where do I start?", "Take the Growth Diagnostic on the home page, musicbizmanifesto.com. The 7-module minicourse, Get Heard and Paid, is at musicbizmanifesto.com/get-heard-and-paid-course."),
    ("What is the refund policy?", "All sales are final. There are no refunds."),
]
NAV = [("Home", "/"), ("Textbook", "/manifesto"), ("Minicourse", "/get-heard-and-paid-course"), ("Blog", "/blogs"), ("FAQ", "/faq")]

ACSS = """
.mbb .facts{max-width:820px;margin:30px auto 0;text-align:left;background:#fff;border:1px solid #EDE4D1;border-radius:8px;box-shadow:0 10px 30px rgba(60,40,10,.06);overflow:hidden}
.mbb .facts div{display:grid;grid-template-columns:190px 1fr;gap:18px;padding:14px 26px;border-top:1px solid #F0E8D6;font-size:15.5px;color:var(--ink2)}
.mbb .facts div:first-child{border-top:0}.mbb .facts div:nth-child(even){background:#FCFAF4}
.mbb .facts b{font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:#98917E;font-weight:700;padding-top:3px}
.mbb .facts a,.mbb .cred a,.mbb .find a{color:#9A7623;text-decoration:underline;text-underline-offset:3px}
.mbb .bks{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;max-width:1040px;margin:34px auto 0;text-align:left}
.mbb .bks div{background:#fff;border:1px solid #EDE4D1;border-radius:8px;padding:24px;box-shadow:0 10px 30px rgba(60,40,10,.06)}
.mbb .bks img{max-width:96px;margin:0 auto 14px;display:block;filter:drop-shadow(0 14px 20px rgba(60,40,10,.25))}
.mbb .bks h4{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:19px;color:var(--ink);margin:0 0 6px;text-align:center}
.mbb .bks p{font-size:14.5px!important;color:var(--ink2);text-align:center;margin:0}
.mbb .cred{max-width:760px;margin:26px auto 0;padding:0;list-style:none;text-align:left}
.mbb .cred li{position:relative;padding:14px 0 14px 34px;border-top:1px solid #E7DCC4;font-size:16px;color:var(--ink2);line-height:1.55}
.mbb .cred li:first-child{border-top:0}
.mbb .cred li:before{content:"";position:absolute;left:4px;top:22px;width:12px;height:12px;border-radius:50%;background:linear-gradient(135deg,#9A7623,#F3E2A6)}
.mbb .find{max-width:760px;margin:20px auto 0;font-size:16px;color:var(--ink2)}
.mbb .nav{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 22px;margin:0 0 22px}
.mbb .nav a{color:#D4AF37;font-size:12px;letter-spacing:.18em;text-transform:uppercase;font-weight:700;text-decoration:none}
@media (max-width:900px){.mbb .bks{grid-template-columns:1fr 1fr}}
@media (max-width:620px){.mbb .bks{grid-template-columns:1fr}.mbb .facts div{grid-template-columns:1fr;gap:4px;padding:14px 20px}}
"""


def page():
    facts = "".join(f"<div><b>{k}</b><span>{v if k == 'Contact' else E(v)}</span></div>" for k, v in FACTS)
    bks = "".join(f'<div class="rv"><img src="{BOOKS[k]["cover"]}" alt="{E(BOOKS[k]["title"])} by Terrance Wilburn">'
                  f'<h4>{E(BOOKS[k]["title"])}</h4><p>{E(line)}</p></div>' for k, line in SIX)
    creds = "".join(f'<li class="rv">{c}</li>' for c in CREDS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in FAQ)
    nav = "".join(f'<a href="{SITE}{h}">{t}</a>' for t, h in NAV)
    return f"""{FONT_LINK}<style>{CSS}{ACSS}</style><div class="mbb">
<div class="top">Music Biz Manifesto <i>· About</i></div>
<section class="hero"><div class="w">
<p class="kick rv" style="color:#D4AF37">About</p>
<h1 class="rv">About Terrance Wilburn and <span class="gi">The Music Biz Manifesto</span></h1>
<p class="sub rv" data-d="1">{E(LEAD)}</p>
<p class="rv" data-d="2" style="margin-top:28px"><a class="btn" href="{SITE}/manifesto">See the textbook edition<small>All six books in one volume</small></a></p>
</div></section>
<section class="light"><div class="w center">
<p class="kick rv">At a glance</p><h2 class="rv">Quick Facts</h2>
<div class="facts rv">{facts}</div>
</div></section>
<section class="light2"><div class="w center">
<p class="kick rv">The series</p><h2 class="rv">The Six Books</h2>
<div class="bks">{bks}</div>
</div></section>
<section class="light"><div class="w center">
<p class="kick rv">The author</p><h2 class="rv">About The Author</h2>
<p class="rv" style="max-width:760px;margin:0 auto">{E(AUTHOR)}</p>
<ul class="cred">{creds}</ul>
<p class="find rv">Find the books on {A('https://www.amazon.com/dp/B0FHVRQ4YH', 'Amazon')} and the lessons on {A('https://www.youtube.com/@MusicBizManifesto', 'YouTube')}.</p>
</div></section>
<section class="light2"><div class="w center">
<p class="kick rv">FAQ</p><h2 class="rv">Questions People Ask</h2>
<div class="faq rv">{faq}</div>
</div></section>
<section class="darks"><div class="n center">
<p class="kick rv" style="color:#D4AF37">Your next step</p>
<h2 class="rv" style="color:#F7F1E2">Start With <span class="gi">The Minicourse</span></h2>
<p class="rv">Seven short modules, all open on day one. Go from songs sitting on your hard drive to your one-page plan in 7 days or less.</p>
<a class="btn rv" href="{SITE}/get-heard-and-paid-course">See the minicourse<small>Get Heard and Paid · 7 modules</small></a>
</div></section>
<section class="darks" style="padding:30px 0 10px"><div class="n center"><nav class="nav rv">{nav}</nav>
<p class="rv" style="margin:0">Questions? Email <a href="mailto:info@musicbizmanifesto.com" style="color:#D4AF37;text-decoration:underline">info@musicbizmanifesto.com</a></p></div></section>
<div class="foot"><div class="brand">Music Biz Manifesto <i>· Terrance Wilburn</i></div>
<p>Educational information only. No earnings or results are guaranteed. Published by VIRGO 81 LLC.</p>
<a href="{SITE}/terms">Terms</a>·<a href="{SITE}/privacy">Privacy</a>·<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a></div>
</div>{JS}"""


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "about")
    os.makedirs(out, exist_ok=True)
    h = page()
    open(os.path.join(out, "page.html"), "w").write(h)
    json.dump({"person": AUTHOR, "faq": FAQ}, open(os.path.join(out, "faq.json"), "w"), indent=1)
    txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
    print(len(h), re.findall(r"\b(free|independent|indie|workshop|training|subscribe|musicoach|income|starter kit)\b", txt, re.I) or "clean")
