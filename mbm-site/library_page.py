"""Complete Digital Library order page (/library, page 45238002) in the new brand.

Block 1 (above the native order form) and block 2 (below it: secure banner + footer).
Words come from the current page. Changes: "Every problem in your Starter Kit" -> "Every area
in your Growth Diagnostic"; "keeps independent artists stuck" -> "holds a music business back";
"ear training" -> "how to train your ear"; "turn the skill into income" -> "finish more work";
"High-Ticket Music Biz Secrets" -> full title. Prices unchanged: $47, $119.94, $19.99 each.
"""
import os, re, html
from books import CSS, FONT_LINK, JS, E, SITE, BOOKS, form_css

ITEMS = [
    ("Build", "six", "Stop shopping for gear. Build a working home studio with what you have, finish songs and finish more work."),
    ("Create", "ps", "Notes, chords, keys and scales in plain language, and how to train your ear. Know why the music works, not just where to click."),
    ("Get heard", "radio", "Find your exact listener, build real relationships, and write the hook that reaches them."),
    ("Market", "mega", "Stop posting and hoping. Build one clear message and an offer people understand, with 15 sales letters to learn from."),
    ("Get paid", "ht", "Build a signature sound, set a real price, find your first ten buyers, and follow a 30-day action plan."),
    ("Own it", "surviving", "Own your work, understand the business, build your network, and build a career you control without a label."),
]
FAQ = [
    ("What format are the books?", "Digital PDF files. Read them on your phone, tablet or computer."),
    ("How do I get them?", "Right after checkout you get access to all six, and a copy of the download links goes to your email."),
    ("I already bought one of the books. Is this still for me?", "Yes. At $47 for all six, the other five still cost less here than buying them one at a time."),
    ("Can I get a refund?", "These are digital products, so all sales are final except where the law requires otherwise. Read the Terms before you buy."),
]
LCSS = """
.mbb .strike{font-family:Fraunces,Georgia,serif;font-size:30px;color:#7A7059;text-decoration:line-through;margin-right:12px}
.mbb .now{font-family:Fraunces,Georgia,serif;font-size:46px;color:var(--gold)}
.mbb .save{display:inline-block;margin-left:12px;background:rgba(212,175,55,.15);color:var(--gold);border:1px solid rgba(212,175,55,.4);border-radius:999px;padding:4px 12px;font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;vertical-align:middle}
.mbb .six{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;max-width:1040px;margin:34px auto 0;text-align:left}
.mbb .six div{background:#fff;border:1px solid #EDE4D1;border-radius:8px;padding:24px;box-shadow:0 10px 30px rgba(60,40,10,.06)}
.mbb .six img{max-width:110px;margin:0 auto 14px;filter:drop-shadow(0 14px 20px rgba(60,40,10,.25))}
.mbb .six small{font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:#98917E;font-weight:600}
.mbb .six h4{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:20px;color:var(--ink);margin:4px 0 6px}
.mbb .six p{font-size:14.5px!important;color:var(--ink2)}
.mbb .six em{font-style:normal;font-size:12.5px;color:#98917E}
.mbb .steps{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;max-width:940px;margin:30px auto 0;text-align:left}
.mbb .steps div{background:#fff;border:1px solid #EDE4D1;border-radius:6px;padding:24px 24px 20px}
.mbb .steps b{display:block;font-family:Fraunces,Georgia,serif;font-size:30px;color:#B8923D;line-height:1;margin-bottom:10px}
.mbb .steps h4{font-weight:700;font-size:16px;color:var(--ink);margin:0 0 6px}
.mbb .steps p{font-size:15px!important;margin:0;color:var(--ink2)}
@media (max-width:900px){.mbb .six,.mbb .steps{grid-template-columns:1fr}}
"""


def top():
    six = "".join(f'<div class="rv"><img src="{BOOKS[k]["cover"]}" alt="{E(BOOKS[k]["title"])}"><small>{E(cat)}</small>'
                  f'<h4>{E(BOOKS[k]["title"])}</h4><p>{E(line)}</p><em>$19.99 sold separately</em></div>' for cat, k, line in ITEMS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in FAQ)
    return f"""{FONT_LINK}<style>{CSS}{LCSS}</style>{form_css("__FORMROW__")}<div class="mbb">
<div class="top">Music Biz Manifesto <i>· The Complete Digital Library</i></div>
<section class="hero"><div class="w">
<p class="kick rv" style="color:#D4AF37">Six books. One system.</p>
<h1 class="rv">Own The <span class="gi">Whole Playbook.</span></h1>
<p class="sub rv" data-d="1">All six Music Biz Manifesto books in one download. Recording, production, getting heard, marketing, pricing and ownership. Every area in your Growth Diagnostic, covered.</p>
<p class="rv" data-d="2" style="margin:26px 0 18px"><span class="strike">$119.94</span><span class="now">$47</span><span class="save">Save $72</span></p>
<a class="btn rv" href="#mbf-order">Get all six books<small>Instant digital download · read on your phone, tablet or computer</small></a>
</div></section>
<section class="light"><div class="w center">
<p class="kick rv">What you get</p><h2 class="rv">Six Books. <span class="gi">Six Problems Solved.</span></h2>
<p class="rv" style="max-width:640px;margin:0 auto">Each book fixes one limit that holds a music business back. Together, they cover the whole career.</p>
<div class="six">{six}</div>
<p class="rv" style="margin:30px 0 16px">All six books bought one at a time: <b>$119.94</b>. Here: <b>$47</b>.</p>
<a class="btn rv" href="#mbf-order">Get the Complete Library<small>$47 · instant download</small></a>
</div></section>
<section class="light2"><div class="w center">
<p class="kick rv">How to use it</p><h2 class="rv">Read In This Order</h2>
<p class="rv" style="max-width:600px;margin:0 auto">The books build on each other. Follow this path and you won't skip a step.</p>
<div class="steps"><div class="rv"><b>01</b><h4>Make it</h4><p>The Six-Figure Home Recording Blueprint and 12 Producer Secrets. Build the studio. Learn the fundamentals. Finish the work.</p></div>
<div class="rv"><b>02</b><h4>Get it heard</h4><p>The Radio Ready Report and The Mega Manual on Music Marketing. Find your listener and market to them on purpose.</p></div>
<div class="rv"><b>03</b><h4>Own and get paid</h4><p>High-Ticket Music Business Secrets and Surviving the Music Business. Price it right and keep control of what you build.</p></div></div>
<p class="kick rv" style="margin-top:50px">Questions</p><h2 class="rv">Before You Buy</h2>
<div class="faq rv">{faq}</div>
</div></section>
<section class="order" id="mbf-order"><div class="n"><p class="kick">Complete Digital Library · $47</p>
<h2>Get All Six Books Right Now.</h2>
<p>Enter your details below. You'll have all six books in a few minutes.</p></div></section>
</div>{JS}"""


def bottom():
    return f"""{FONT_LINK}<style>{CSS}</style><div class="mbb">
<section class="order" style="padding:10px 0 50px;border-top:0"><div class="n">
<div class="secure"><span class="lock"><svg width="16" height="18" viewBox="0 0 16 18" aria-hidden="true"><rect x="1" y="8" width="14" height="9" rx="2" fill="#231A03"/><path d="M4 8V5.5a4 4 0 0 1 8 0V8" fill="none" stroke="#231A03" stroke-width="2"/></svg></span><div><b>YOUR PAYMENT IS SECURE</b><span>SSL-encrypted checkout. Your card details go straight to Stripe and are never stored on this site.</span></div></div>
</div></section>
<div class="foot"><div class="brand">Music Biz Manifesto <i>· Terrance Wilburn</i></div>
<p>Educational information only. No earnings or results are guaranteed. Digital sales are final. Published by VIRGO 81 LLC.</p>
<a href="{SITE}/terms">Terms</a>·<a href="{SITE}/privacy">Privacy</a>·<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a></div>
</div>{JS}"""


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "library")
    os.makedirs(out, exist_ok=True)
    for name, fn in (("top", top), ("bottom", bottom)):
        h = fn()
        open(os.path.join(out, f"{name}.html"), "w").write(h)
        txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
        print(name, re.findall(r"\b(free|independent|indie|workshop|training|subscribe|musicoach|income)\b", txt, re.I) or "clean")
