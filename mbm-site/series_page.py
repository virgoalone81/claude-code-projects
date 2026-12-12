"""Series hub (/series, page 46280545) in the new brand. This is the "what's next" page the books send readers to.

Same items, same order, same links. Words come from the current page. Changes:
  - every "free" taken out ("Free tools" -> "Tools for every book", "Save my free seat" -> "Save my seat",
    "Join the Partner Program free" -> "Join the Partner Program at no cost", and so on)
  - tool names match the guide pages rebuilt Dec 11 ("Independent Artist Ownership Audit" -> "Ownership Audit")
  - "Learn the independent way." -> "Pick One And Start Today." (the line under it, moved up)
  - "Get Heard and Paid as an Independent Artist" -> "Get Heard and Paid"
  - "Free starter kit" (retired) -> the Growth Diagnostic, same link (/master-starter-kit now serves it)
  - "turn the skill into income" -> "finish more work"; "assets that pay you more than once" -> "assets that work
    for you more than once" (no money talk); "ear training" -> "how to train your ear"
  - "Articles for independent artists" -> "Articles for artists"
"""
import os, re, html
from books import CSS, FONT_LINK, JS, E, SITE, BOOKS

TOOLS = [
    ("six", "$100 Home Studio Starter Checklist", "You don't need more gear. You need a plan.", "Get my checklist", "/six-figure-free-guide"),
    ("ps", "Producer Fundamentals Cheat Sheet", "Know what the notes are doing.", "Get my cheat sheet", "/producer-secrets-free-guide"),
    ("radio", "Radio Ready Scorecard", "Find the weak link before you promote.", "Get my scorecard", "/radio-ready-free-guide"),
    ("mega", "Music Marketing Quick Plan", "Know what your next post is supposed to sell.", "Get my quick plan", "/mega-manual-free-guide"),
    ("ht", "Music Pricing + Dream Buyer Worksheet", "Stop lowering your price before anybody asks.", "Get my worksheet", "/high-ticket-free-guide"),
    ("surviving", "Ownership Audit", "Find out what you actually own.", "Get my audit", "/surviving-free-guide"),
]
START = [
    ("Minicourse", "Get Heard and Paid", "Seven short modules, all open on day one. Go from songs sitting on your hard drive to your one-page plan in 7 days or less.", "See the minicourse", "/get-heard-and-paid-course"),
    ("Online class", "Radio-Ready Masterclass", "Make songs good enough for radio from home, and keep every right to what you create.", "Save my seat", "/masterclass"),
    ("Growth Diagnostic", "Find the problem to fix first", "Six problems. Six books. The Growth Diagnostic shows you which one is holding your music back right now.", "Get the Growth Diagnostic", "/master-starter-kit"),
]
SERIES = [
    ("1. Build", "six", "Stop shopping for gear. Build a working home studio with what you have, finish songs and finish more work.", "/home-recording-blueprint-book", "/six-figure-paperback"),
    ("2. Create", "ps", "Notes, chords, keys and scales in plain language, and how to train your ear. Know why the music works, not just where to click.", "/producer-secrets-book", "/producer-secrets-paperback"),
    ("3. Get heard", "radio", "Find your exact listener, build real relationships and write the hook that reaches them.", "/radio-ready-book", "/radio-ready-paperback"),
    ("4. Market", "mega", "Stop posting and hoping. Build one clear message and an offer people understand, with 15 sales letters to learn from.", "/music-marketing-book", "/mega-manual-paperback"),
    ("5. Get paid", "ht", "Build a signature sound, set a real price, find your first ten buyers and follow a 30-day action plan.", "/high-ticket-music-book", "/high-ticket-paperback"),
    ("6. Own it", "surviving", "Own your work, understand the business, build your network and build a career you control without a label.", "/survive-music-business-book", "/surviving-paperback"),
]
HELP = [
    ("One on one with me", "Breakthrough Session", "One 60-minute call. You leave with a written 30-day plan built around your music, your faith and your real life.", "Book my Breakthrough Session", "/breakthrough-page"),
    ("Case study", "See a real coaching call", "A gospel rapper and chef came to me with a gift and no plan. Read the 7 breakthroughs, watch the recorded calls and use every one for yourself.", "Send me the case study", "/case-study-optin"),
    ("Exclusive instrumentals", "HOT BEATS", "One beat. One owner. When you buy a beat, it comes off the site, so nobody else can ever use it.", "Hear the beats", "/hot-beats"),
]
CREATORS = [
    ("The system", "The Overworked Creator System", "Turn your songs, books and products into assets that work for you more than once. No team. No burnout.", "See the system", "/overworked-creator-system"),
    ("The blueprint", "The Solo Creator Business Blueprint", "The exact system I use to sell my books, coaching and courses from one place. Two ready-made funnels included.", "See the blueprint", "/solo-creator-blueprint"),
    ("Earn with me", "Share the books. Get paid.", "Join the Partner Program at no cost. Share the books, courses and sessions with your own link. When someone buys, 70% of that sale is yours.", "Make me a partner", "/partners"),
]
LEARN = [
    ("YouTube", "Music Biz Manifesto on YouTube", "New lessons on home recording, marketing and the business of music.", "Watch on YouTube", "https://youtube.com/@MusicBizManifesto"),
    ("The blog", "Articles for artists", "How to get heard and get paid without a label, one article at a time.", "Read the blog", "/blogs"),
]

SCSS = """
.mbb .jump{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin:30px 0 0}
.mbb .jump a{border:1px solid rgba(212,175,55,.45);color:#E9DDBE;border-radius:999px;padding:9px 18px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;text-decoration:none;transition:background .3s,color .3s}
.mbb .jump a:hover{background:rgba(212,175,55,.15);color:#F7F1E2}
.mbb .grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;max-width:1040px;margin:34px auto 0;text-align:left}
.mbb .grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:22px;max-width:880px;margin:34px auto 0;text-align:left}
.mbb .tile{background:#fff;border:1px solid #EDE4D1;border-radius:8px;padding:26px 26px 24px;box-shadow:0 10px 30px rgba(60,40,10,.06);display:flex;flex-direction:column;transition:transform .35s,box-shadow .35s}
.mbb .tile:hover{transform:translateY(-3px);box-shadow:0 18px 40px rgba(60,40,10,.1)}
.mbb .tile img{max-width:92px;margin:0 auto 16px;display:block;filter:drop-shadow(0 14px 20px rgba(60,40,10,.25))}
.mbb .tile small{font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:#98917E;font-weight:700}
.mbb .tile h4{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:20px;color:var(--ink);margin:6px 0 8px;line-height:1.25}
.mbb .tile p{font-size:15px!important;color:var(--ink2);margin:0 0 18px;flex:1}
.mbb .tile .go{display:inline-block;align-self:flex-start;color:#9A7623;font-weight:800;font-size:12px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none;border-bottom:2px solid rgba(212,175,55,.5);padding-bottom:3px}
.mbb .tile .go:after{content:" \\2192"}
.mbb .tile.dk{background:#15120C;border-color:#2B2416}
.mbb .tile.dk h4{color:#F7F1E2}.mbb .tile.dk p{color:#CFC5AB}.mbb .tile.dk .go{color:#D4AF37}
.mbb .bk{display:grid;grid-template-columns:90px 1fr auto;gap:24px;align-items:center;max-width:940px;margin:0 auto;padding:22px 0;border-top:1px solid #E7DCC4;text-align:left}
.mbb .bk:first-of-type{border-top:0}
.mbb .bk img{width:90px;filter:drop-shadow(0 12px 18px rgba(60,40,10,.22))}
.mbb .bk small{font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:#98917E;font-weight:700}
.mbb .bk h4{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:21px;color:var(--ink);margin:4px 0 6px}
.mbb .bk p{font-size:15px!important;color:var(--ink2);margin:0}
.mbb .bk .two{display:flex;flex-direction:column;gap:8px;min-width:170px}
.mbb .bk .two a{display:block;text-align:center;border-radius:4px;padding:11px 16px;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;font-weight:800;text-decoration:none}
.mbb .bk .two a.e{background:linear-gradient(110deg,#9A7623 0%,#D4AF37 35%,#F3E2A6 60%,#D4AF37 80%,#9A7623 100%);color:#231A03}
.mbb .bk .two a.p{border:1px solid #CDB98A;color:#6B5418}
.mbb .bkl{margin-top:40px}
@media (max-width:900px){.mbb .grid3,.mbb .grid2{grid-template-columns:1fr}}
@media (max-width:700px){.mbb .bk{grid-template-columns:70px 1fr;gap:16px}.mbb .bk img{width:70px}.mbb .bk .two{grid-column:1/-1;flex-direction:row}.mbb .bk .two a{flex:1;white-space:nowrap;letter-spacing:.08em;padding:12px 8px;font-size:11px}}
"""


def href(h):
    return h if h.startswith("http") else SITE + h


def tile(kick, title, line, btn, link, img=None, dark=False):
    ext = ' target="_blank" rel="noopener"' if link.startswith("http") else ""
    pic = f'<img src="{img[0]}" alt="{E(img[1])}">' if img else ""
    return (f'<div class="tile rv{" dk" if dark else ""}">{pic}<small>{E(kick)}</small><h4>{E(title)}</h4>'
            f'<p>{E(line)}</p><a class="go" href="{href(link)}"{ext}>{E(btn)}</a></div>')


def head(kick, h2, sub=None):
    s = f'<p class="rv" style="max-width:640px;margin:0 auto">{E(sub)}</p>' if sub else ""
    return f'<p class="kick rv">{E(kick)}</p><h2 class="rv">{h2}</h2>{s}'


def page():
    tools = "".join(tile(BOOKS[k]["title"], t, l, b, h, (BOOKS[k]["cover"], BOOKS[k]["title"])) for k, t, l, b, h in TOOLS)
    start = "".join(tile(*x, dark=True) for x in START)
    books = "".join(
        f'<div class="bk rv"><img src="{BOOKS[k]["cover"]}" alt="{E(BOOKS[k]["title"])}"><div><small>{E(n)}</small>'
        f'<h4>{E(BOOKS[k]["title"])}</h4><p>{E(line)}</p></div><div class="two"><a class="e" href="{href(eb)}">Get the e-book</a>'
        f'<a class="p" href="{href(pb)}">Get the paperback</a></div></div>' for n, k, line, eb, pb in SERIES)
    lib = (tile("All six books", "The Complete Digital Library", "All six books in one download. Read on your phone, tablet or computer.", "Get all six books", "/library")
           + tile("The textbook", "The Music Biz Manifesto: Textbook Edition", "All six books in one textbook, plus a Classroom Workbook with room to write. Built for music business classes.", "Get the textbook", "/manifesto"))
    helps = "".join(tile(*x) for x in HELP)
    creators = "".join(tile(*x) for x in CREATORS)
    learn = "".join(tile(*x) for x in LEARN)
    return f"""{FONT_LINK}<style>{CSS}{SCSS}</style><div class="mbb">
<div class="top">Music Biz Manifesto <i>· Everything in one place</i></div>
<section class="hero"><div class="w">
<p class="kick rv" style="color:#D4AF37">You read the book. Here is what's next.</p>
<h1 class="rv">Everything I Built <span class="gi">For You.</span></h1>
<p class="sub rv" data-d="1">Tools for every book, a 7-day minicourse, all six books and real help with your music. Pick what fits where you are today and start there.</p>
<nav class="jump rv" data-d="2"><a href="#tools">The tool for your book</a><a href="#start">Minicourse</a><a href="#books">All six books</a><a href="#help">Help with your music</a></nav>
</div></section>
<section class="light" id="tools"><div class="w center">
{head("Tools for every book", 'Get The Tool <span class="gi">For Your Book.</span>', "Every book has a tool that puts it to work. Find your book and grab yours.")}
<div class="grid3">{tools}</div>
</div></section>
<section class="darks" id="start"><div class="w center">
<p class="kick rv" style="color:#D4AF37">Start here</p><h2 class="rv" style="color:#F7F1E2">Pick One And <span class="gi">Start Today.</span></h2>
<div class="grid3">{start}</div>
</div></section>
<section class="light2" id="books"><div class="w center">
{head("The series", 'Read The <span class="gi">Whole Series.</span>', "Six books. Six problems solved. Read them in this order.")}
<div class="grid2">{lib}</div>
<div class="bkl">{books}</div>
</div></section>
<section class="light" id="help"><div class="w center">
{head("Get help", 'Get Help <span class="gi">With Your Music.</span>', "Need a plan, proof or a beat? Start here.")}
<div class="grid3">{helps}</div>
</div></section>
<section class="light2"><div class="w center">
{head("For creators", 'Do You Run <span class="gi">Everything Yourself?</span>', "These are for the musician, author or coach who does every job alone.")}
<div class="grid3">{creators}</div>
</div></section>
<section class="light"><div class="w center">
{head("Keep learning", 'Learn With Me <span class="gi">Every Week.</span>')}
<div class="grid2">{learn}</div>
</div></section>
<section class="darks" style="padding:44px 0 10px"><div class="n center"><p class="rv" style="margin:0">Questions? Email me at <a href="mailto:info@musicbizmanifesto.com" style="color:#D4AF37;text-decoration:underline">info@musicbizmanifesto.com</a></p></div></section>
<div class="foot"><div class="brand">Music Biz Manifesto <i>· Terrance Wilburn</i></div>
<p>Educational information only. No earnings or results are guaranteed. Published by VIRGO 81 LLC.</p>
<a href="{SITE}/terms">Terms</a>·<a href="{SITE}/privacy">Privacy</a>·<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a></div>
</div>{JS}"""


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "series")
    os.makedirs(out, exist_ok=True)
    h = page()
    open(os.path.join(out, "page.html"), "w").write(h)
    txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
    print(len(h), re.findall(r"\b(free|independent|indie|workshop|training|subscribe|musicoach|income|starter kit)\b", txt, re.I) or "clean")
