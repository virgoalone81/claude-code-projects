"""The Music Biz Manifesto: Textbook Edition sales page (/manifesto, page 46447278).

Three blocks around the page's two native "GET THE TEXTBOOK E-BOOK  $97" buttons (they go to
the next step, the checkout; kept as they are, restyled gold). Words come from the current page;
changes: no "free" (Free Toolkit -> the Toolkit; the course line is out: the minicourse has been paid since Dec 2), no "Musicoach", the Full Sail tuition
source moved under the bottom button (his citation rule), P.P.S. added from the page's own teacher
line (his P.S. -> P.P.S. rule). The old exit box (it offered the retired Starter Kit) is gone.
A third button (to the checkout, the page's next step) sits at the end, with the source under it. Price unchanged: $97.
"""
import os, re, html
from books import CSS, FONT_LINK, JS, E, SITE

COVER = "https://d1yei2z3i6k35z.cloudfront.net/8133091/6aed9c1c9aebc7.78020258_music-biz-manifesto-textbook-edition-cover-2026.jpg"

XCSS = """
.mbb .tb{max-width:260px;margin:30px auto 0;filter:drop-shadow(0 30px 40px rgba(0,0,0,.55));animation:mbbFloat 7s ease-in-out infinite}
.mbb .price{text-align:center;color:#CFC5AB;font-size:15px;margin:24px auto 18px;max-width:560px}
.mbb .price b{color:var(--gold);font-family:Fraunces,Georgia,serif;font-size:28px;display:block}
.mbb .pain li,.mbb .gl li{position:relative;padding:0 0 12px 30px;color:var(--ink2);font-size:16.5px;line-height:1.55;list-style:none}
.mbb .pain,.mbb .gl{padding:0;margin:18px 0 22px}
.mbb .pain li:before{content:"✕";position:absolute;left:0;color:#B6AC95;font-weight:800}
.mbb .gl li:before{content:"✓";position:absolute;left:0;color:#9A7623;font-weight:800}
.mbb .yn{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:26px 0}
.mbb .yn div{background:#fff;border-radius:6px;padding:22px 24px;box-shadow:0 10px 30px rgba(60,40,10,.06);border-top:3px solid #E6DCC6;color:var(--ink2);font-size:15.5px}
.mbb .yn div.y{border-top-color:var(--gold2)}.mbb .yn b{display:block;color:var(--ink);letter-spacing:.2em;font-size:12px;margin-bottom:6px}
.mbb .cite{font-size:11px;color:#7E7660;margin-top:18px}
.mbb .cite a{color:#9C937B;text-decoration:underline}
@media (max-width:820px){.mbb .yn{grid-template-columns:1fr}}
"""


def btn_css(ids):
    sel = ",".join("#" + i for i in ids)
    sel_in = ",".join("#" + i + " *" for i in ids)
    return f"""<style>{sel}{{background:linear-gradient(110deg,#9A7623 0%,#D4AF37 35%,#F3E2A6 60%,#D4AF37 80%,#9A7623 100%)!important;color:#231A03!important;border:0!important;border-radius:4px!important;box-shadow:0 14px 34px rgba(212,175,55,.22)!important;width:100%!important;max-width:440px!important;margin:8px auto 44px!important;padding:18px 24px!important;box-sizing:border-box!important;display:block!important}}
{sel_in}{{color:#231A03!important;font-family:Montserrat,Arial,sans-serif!important;font-weight:800!important;letter-spacing:.12em!important;text-transform:uppercase!important;font-size:15px!important}}</style>"""


def top():
    return f"""{FONT_LINK}<style>{CSS}{XCSS}</style>{btn_css(['__B1__', '__B2__'])}<div class="mbb">
<div class="top">Music Biz Manifesto <i>· Textbook Edition</i></div>
<section class="hero"><div class="w">
<p class="kick rv" style="color:#D4AF37">For artists, producers and teachers who value a real music business education</p>
<h1 class="rv">A Music Business Degree Can Cost $65,000. <span class="gi">This Textbook Is The Shortcut.</span></h1>
<p class="sub rv" data-d="1">You already know education is what turns music into a career. The question is what it should cost and how long it should take. The Music Biz Manifesto: Textbook Edition puts the working system in one book: all six books of the Music Biz Manifesto series, complete and in order, with a course guide and a classroom workbook. Read it tonight. Use it this week.</p>
<img class="tb rv" data-d="2" src="{COVER}" alt="The Music Biz Manifesto: Textbook Edition by Terrance Wilburn">
<p class="pos rv">The expensive mistake: learning the music business one paid mistake at a time. Another release, another promo package, another opportunity, with no system behind it. You can keep paying for that mistake in time, confidence, money and unfinished momentum, or you can learn the whole system once, in order.</p>
<p class="price rv"><b>$97</b>Textbook Edition e-book · instant download after purchase · nearly 500 pages · read it on your phone, tablet or computer</p>
</div></section></div>{JS}"""


def middle():
    books = [
        ("Book 1, The Six-Figure Home Recording Blueprint", "build a working home studio with what you have and finish songs."),
        ("Book 2, 12 Producer Secrets", "notes, chords, keys and scales in plain language, and how to train your ear."),
        ("Book 3, The Radio Ready Report", "find your exact listener and write the hook that reaches them."),
        ("Book 4, The Mega Manual on Music Marketing", "one clear message, an offer people understand and 15 sales letters to learn from."),
        ("Book 5, High-Ticket Music Business Secrets", "set a real price, find your first ten buyers and follow a 30-day action plan."),
        ("Book 6, Surviving the Music Business", "own your work and build a career you control without a label."),
    ]
    bl = "".join(f'<li class="rv"><b>{E(a)}:</b> {E(b)}</li>' for a, b in books)
    return f"""{FONT_LINK}<style>{CSS}{XCSS}</style><div class="mbb">
<section class="light"><div class="n">
<p class="kick rv">If any of this feels familiar, pay attention</p>
<h2 class="rv">The Pain Is Not Random.</h2>
<ul class="pain"><li class="rv">You want a real music business education, but a degree costs more than you can spend.</li>
<li class="rv">You have paid for releases, promo and opportunities, and you are still guessing what works.</li>
<li class="rv">You teach music, and your textbooks were written for a record industry that no longer exists.</li></ul>
<div class="pq rv">The most expensive education is the one you pay for <span>one mistake at a time.</span></div>
<p class="rv"><b>What this textbook helps you fix:</b> learn the music business as one system, in the order a career is actually built: make it, master it, get heard, market it, get paid and own it.</p>
<ul class="gl">{bl}</ul>
</div></section>
<section class="light2"><div class="n">
<p class="kick rv">Built for the classroom</p>
<h2 class="rv">Ready For A Music Business Or Music Marketing Class</h2>
<ul class="gl"><li class="rv"><b>A 15-week course guide:</b> learning outcomes, a week-by-week schedule and discussion questions for every book.</li>
<li class="rv"><b>Projects and a rubric:</b> three graded projects and a capstone, scored on four points: specific, done, honest and on time.</li>
<li class="rv"><b>A 20-page Classroom Workbook:</b> every exercise with room to write, plus a 90-day checklist students date as they finish.</li></ul>
<p class="rv">Teachers and schools: for course adoption and bulk orders, email <a href="mailto:info@musicbizmanifesto.com" style="color:#9A7623;text-decoration:underline">info@musicbizmanifesto.com</a>.</p>
<p class="kick rv" style="margin-top:34px">The decision</p>
<p class="rv">You can keep paying for your music business education one mistake at a time, or you can learn the whole system once, in order.</p>
<div class="yn"><div class="y rv"><b>YES</b>Get the textbook now, work one book at a time, and make your next release with a plan.</div>
<div class="rv"><b>NOT YET</b>Keep the problem. Keep the current process. Keep paying the cost of not addressing it. The decision is still yours.</div></div>
</div></section></div>{JS}"""


def bottom():
    return f"""{FONT_LINK}<style>{CSS}{XCSS}</style><div class="mbb">
<section class="darks final"><div class="n">
<p class="kick rv" style="color:#D4AF37">Get the Textbook Edition</p>
<h2 class="rv">$97. One Payment. <span class="gi">The Whole System, In Order.</span></h2>
<p class="rv">Instant download after purchase. No income or fame promise, just the whole system, in order, built around the problems these six books were written to solve.</p>
<ul style="display:block"><li class="rv">All six Music Biz Manifesto books, complete and in order</li>
<li class="rv">Start Here: the whole system in seven parts</li>
<li class="rv">The 15-week course guide, three projects, a capstone and a rubric</li>
<li class="rv">The 20-page Classroom Workbook</li>
<li class="rv">The 90-Day Roadmap, the Toolkit and the one-page review</li></ul>
<p class="kick rv" style="color:#D4AF37;margin-top:30px">The reading guarantee</p>
<p class="rv">Read Part 1. If it doesn't show you one thing you're doing wrong in your next release, stop reading.</p>
<p class="rv">A music business degree can cost $65,000. Mixing, mastering, cover art and promo for one release can cost more than this textbook. This is $97, once.</p>
<p class="kick rv" style="color:#D4AF37;margin-top:30px">Why listen to Terrance</p>
<p class="rv">15 published books, including the six-book Music Biz Manifesto series. First engineer assistant at King of Crunk Studios on Grammy-winning producer Lil Jon's album Crunk Rock (<a href="https://vimeo.com/826905983#t=35m16s" style="color:#D4AF37;text-decoration:underline" target="_blank" rel="noopener">watch the studio footage</a>). B.S. in Music Business from Full Sail University, class valedictorian (<a href="https://www.youtube.com/shorts/vlG0M2lglPI" style="color:#D4AF37;text-decoration:underline" target="_blank" rel="noopener">watch Full Sail announce it</a>). The point is not celebrity. The point is applying what was learned the hard way.</p>
<p class="center rv" style="margin-top:28px"><a class="btn" href="{SITE}/manifesto-checkout">Get the Textbook E-Book · $97<small>Instant download after purchase</small></a></p>
<p class="cite center rv">Source: Full Sail University lists $67,000 in tuition for its online B.S. in Music Business (<a href="https://www.fullsail.edu/admissions/tuition-online" target="_blank" rel="noopener">fullsail.edu</a>, November 2026).</p>
<div class="pps rv"><p><b>P.S.</b> You don't have to spend $65,000 to learn how the music business works. I've personally paid over $140,000 in college tuition to learn what's in this book. Get the Textbook Edition for $97 and read Part 1 tonight.</p>
<p><b>P.P.S.</b> Teaching a class? Email <a href="mailto:info@musicbizmanifesto.com" style="color:#D4AF37;text-decoration:underline">info@musicbizmanifesto.com</a> for course adoption and bulk orders.</p></div>
</div></section>
<div class="foot"><div class="brand">Music Biz Manifesto <i>· Terrance Wilburn</i></div>
<p>Educational information only. No earnings, fame, audience, streaming, publishing, sales or business outcome is guaranteed. Results depend on execution, market conditions, skill, offer, audience and other factors. Published by VIRGO 81 LLC.</p>
<a href="{SITE}/about">About</a>·<a href="{SITE}/terms">Terms</a>·<a href="{SITE}/privacy">Privacy</a>·<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a></div>
</div>{JS}"""


def tail():
    return f"""{FONT_LINK}<style>{CSS}{XCSS}</style><div class="mbb">
<section class="darks" style="padding:10px 0 30px;border-top:0"><div class="n center">
<p class="cite">Source: Full Sail University lists $67,000 in tuition for its online B.S. in Music Business (<a href="https://www.fullsail.edu/admissions/tuition-online" target="_blank" rel="noopener">fullsail.edu</a>, November 2026).</p>
</div></section>
<div class="foot"><div class="brand">Music Biz Manifesto <i>· Terrance Wilburn</i></div>
<p>Educational information only. No earnings, fame, audience, streaming, publishing, sales or business outcome is guaranteed. Results depend on execution, market conditions, skill, offer, audience and other factors. Published by VIRGO 81 LLC.</p>
<a href="{SITE}/about">About</a>·<a href="{SITE}/terms">Terms</a>·<a href="{SITE}/privacy">Privacy</a>·<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a></div>
</div>{JS}"""


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "textbook")
    os.makedirs(out, exist_ok=True)
    for name, fn in (("top", top), ("middle", middle), ("bottom", bottom)):
        h = fn()
        open(os.path.join(out, f"{name}.html"), "w").write(h)
        txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
        print(name, re.findall(r"\b(free|independent|indie|workshop|training|subscribe|musicoach)\b", txt, re.I) or "clean")


# ---- /manifesto-access (page 46447289): textbook order thank-you, around its native download button ----
from post_pages import PCSS, button_css


def access_top():
    return f"""{FONT_LINK}<style>{CSS}{PCSS}</style>{button_css("__BTNID__")}<div class="mbb">
<div class="top">Music Biz Manifesto <i>· Textbook Edition</i></div>
<section class="hero"><div class="w">
<p class="kick rv" style="color:#D4AF37">Purchase complete · Your e-book is ready</p>
<h1 class="rv">Good. <span class="gi">Now Use It.</span></h1>
<p class="sub rv" data-d="1">Your Textbook Edition is confirmed. You just chose to value your education. Now make it pay off: one book at a time, one action at a time.</p>
<p class="pos rv" data-d="2">Tap the button below. I also emailed you this download link so you can get back to it later.</p>
</div></section></div>{JS}"""


def access_after():
    return f"""{FONT_LINK}<style>{CSS}{PCSS}</style><div class="mbb">
<section class="light" style="padding-top:60px"><div class="w center">
<p class="kick rv">Do this before you close the tab</p>
<h2 class="rv">Three Moves. <span class="gi">Tonight.</span></h2>
<div class="steps"><div class="rv"><b>01</b><h4>Download it</h4><p>Don't trust yourself to come back later. Put the file where you actually read.</p></div>
<div class="rv"><b>02</b><h4>Read Part 1 tonight</h4><p>Start Here shows the whole system. Read until you find the next action. Then stop reading and do it.</p></div>
<div class="rv"><b>03</b><h4>Work one book at a time</h4><p>One book, one action, then the next. That's how the system pays off.</p></div></div>
<div class="offer rv" style="grid-template-columns:1fr"><div><h3>Want It Done In 7 Days?</h3>
<p>The Get Heard and Paid minicourse: seven short modules, all open on day one. Go from songs sitting on your hard drive to your one-page plan in 7 days or less.</p>
<a class="btn" href="{SITE}/get-heard-and-paid-course">See the minicourse<small>All 7 modules open on day one</small></a></div></div>
<div class="offer rv" style="grid-template-columns:1fr"><div><h3>Teaching With This Textbook?</h3>
<p>The course guide is in the front of the book: learning outcomes, a 15-week schedule, three projects, a capstone, a rubric and discussion questions. For course adoption and bulk orders, email <a href="mailto:info@musicbizmanifesto.com" style="color:#9A7623;text-decoration:underline">info@musicbizmanifesto.com</a>.</p></div></div>
<p class="smallnext rv">Already know too much and still can't decide what to do next? <a href="{SITE}/breakthrough-page">Book a Breakthrough Session.</a></p>
</div></section>
<div class="foot"><div class="brand">Music Biz Manifesto <i>· Terrance Wilburn</i></div>
<p>Educational information only. No earnings or results are guaranteed. Digital sales are final. Published by VIRGO 81 LLC.</p>
<a href="{SITE}/terms">Terms</a>·<a href="{SITE}/privacy">Privacy</a>·<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a></div>
</div>{JS}"""


if __name__ == "__main__":
    for name, fn in (("access-top", access_top), ("access-after", access_after)):
        h = fn()
        open(os.path.join(out, f"{name}.html"), "w").write(h)
        txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
        print(name, re.findall(r"\b(free|independent|indie|workshop|training|subscribe|musicoach)\b", txt, re.I) or "clean")
