"""One-time offer pages (upsells and downsells) in the book-funnel brand (mbb: obsidian, cream, gold, Fraunces + Montserrat).

Each page keeps systeme's own one-click buttons (UpsellAgreeButton / UpsellDisagreeButton) right under this block,
so the one-click order keeps working. This block carries everything above the buttons, written in PASTOR order
(pain, agitate, solution, testimonial as a future pace, offer, one response line) for owners who are already moving.

Pages:
- <book>-eb-up / <book>-pb-up: Get Heard and Paid minicourse after a book order ($247).
- <book>-eb-down / <book>-pb-down: The 30-Day Get Heard and Paid Planner after a no ($19.99).
- mc-library: Complete Digital Library after the minicourse ($47; six e-books one by one = $119.94).
- mc-tocs: The Overworked Creator System after the minicourse ($47; $97 on its own page).
- mc-blueprint: the Blueprint PDF after a no ($11).
Banned words checked at build: free, independent, indie, workshop, training, subscribe, musicoach, paypal.
Writes out/offers/<key>.html
"""
import os, re, html
from books import CSS, FONT_LINK, JS, E, BOOKS
from brand import seal

OCSS = r"""
.mbb .mb-seal-svg{width:100%;height:auto;display:block}.mbb .mb-spin{transform-origin:50% 50%;animation:mbbSpin 60s linear infinite}
@keyframes mbbSpin{to{transform:rotate(360deg)}}
.mbb .ohero .rv{opacity:1;transform:none}
.mbb .prog{display:flex;justify-content:center;gap:0;flex-wrap:wrap;padding:16px 16px 0}
.mbb .prog span{font-size:11px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:#7F7764;padding:8px 16px;border:1px solid rgba(212,175,55,.18);background:rgba(255,255,255,.02)}
.mbb .prog span:first-child{border-radius:30px 0 0 30px}.mbb .prog span:last-child{border-radius:0 30px 30px 0}
.mbb .prog span.done{color:#CFC5AB}.mbb .prog span.done:before{content:"✓ ";color:#D4AF37}
.mbb .prog span.now{color:#231A03;background:linear-gradient(110deg,#B8923D,#F3E2A6 55%,#D4AF37);border-color:transparent}
.mbb .ohero{background:radial-gradient(1100px 520px at 50% -10%,rgba(212,175,55,.16),transparent 62%),var(--dark);padding:34px 0 64px;text-align:center}
.mbb .ohero h1{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:clamp(34px,5.4vw,58px);line-height:1.1;color:var(--cream);max-width:1020px;margin:18px auto 18px}
.mbb .ohero .sub{color:#CFC5AB;font-size:18.5px;max-width:700px;margin:0 auto}
.mbb .okick{display:inline-block;margin-top:26px;font-size:11.5px;font-weight:700;letter-spacing:.3em;text-transform:uppercase;color:#D4AF37}
.mbb .prod{position:relative;max-width:520px;margin:38px auto 0;display:grid;grid-template-columns:150px 1fr;gap:26px;align-items:center;text-align:left;border:1px solid rgba(212,175,55,.38);border-radius:8px;padding:24px 26px;background:linear-gradient(180deg,rgba(212,175,55,.09),rgba(212,175,55,.02));box-shadow:0 30px 80px rgba(0,0,0,.45)}
.mbb .prod .seal{max-width:150px}
.mbb .prod h3{font-family:Fraunces,Georgia,serif;font-weight:650;font-size:24px;line-height:1.15;color:var(--cream);margin:0 0 6px}
.mbb .prod p{margin:0;color:#CFC5AB;font-size:14.5px}
.mbb .prod .tag{display:inline-block;margin-top:12px;font-size:10.5px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#D4AF37;border:1px solid rgba(212,175,55,.4);border-radius:30px;padding:6px 12px}
.mbb .covers{display:grid;grid-template-columns:repeat(6,1fr);gap:14px;max-width:760px;margin:38px auto 0}
.mbb .covers img{width:100%;border-radius:2px;box-shadow:0 18px 30px rgba(0,0,0,.55);transition:transform .4s}
.mbb .covers img:hover{transform:translateY(-6px) rotate(-1deg)}
.mbb .mods{list-style:none;padding:0;margin:30px 0 0;counter-reset:m}
.mbb .mods li{counter-increment:m;display:grid;grid-template-columns:64px 1fr;gap:18px;align-items:start;padding:18px 0;border-top:1px solid #E3D6BC}
.mbb .mods li:last-child{border-bottom:1px solid #E3D6BC}
.mbb .mods li:before{content:counter(m,decimal-leading-zero);font-family:Fraunces,Georgia,serif;font-weight:650;font-size:30px;line-height:1;color:#B8923D}
.mbb .mods b{display:block;color:var(--ink);font-size:17px;margin-bottom:2px}
.mbb .mods span{color:var(--ink2);font-size:15.5px}
.mbb .get{list-style:none;padding:0;margin:26px 0 0;text-align:left}
.mbb .get li{position:relative;padding:14px 0 14px 34px;border-bottom:1px solid rgba(212,175,55,.18);color:var(--cream);font-size:16.5px}
.mbb .get li:before{content:"";position:absolute;left:4px;top:21px;width:12px;height:12px;border:1px solid #D4AF37;transform:rotate(45deg)}
.mbb .get li small{display:block;color:#98917E;font-size:13px;margin-top:2px}
.mbb .future{max-width:760px;margin:40px auto 0;border-left:3px solid #D4AF37;background:linear-gradient(90deg,rgba(212,175,55,.10),rgba(212,175,55,0));padding:26px 30px;text-align:left;border-radius:0 6px 6px 0}
.mbb .future p{margin:0;color:var(--cream);font-family:Fraunces,Georgia,serif;font-style:italic;font-weight:600;font-size:clamp(20px,2.3vw,25px);line-height:1.4}
.mbb .future small{display:block;margin-top:12px;font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:#D4AF37;font-weight:700}
.mbb .price{max-width:560px;margin:44px auto 0;text-align:center;border:1px solid rgba(212,175,55,.45);border-radius:10px;padding:30px 26px 26px;background:linear-gradient(180deg,#17130C,#0F0C07);box-shadow:0 30px 70px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.04)}
.mbb .price .was{font-family:Fraunces,Georgia,serif;font-size:26px;color:#7A7059;text-decoration:line-through;margin-right:10px}
.mbb .price .now{font-family:Fraunces,Georgia,serif;font-weight:700;font-size:64px;line-height:1;background:linear-gradient(100deg,#B8923D,#F3E2A6 45%,#D4AF37 70%,#B8923D);-webkit-background-clip:text;background-clip:text;color:transparent}
.mbb .price .terms{display:block;margin-top:10px;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:#98917E;font-weight:600}
.mbb .price .note{margin:14px 0 0;color:#CFC5AB;font-size:15px}
.mbb .resp{text-align:center;color:var(--cream);font-weight:600;font-size:17px;max-width:620px;margin:30px auto 6px}
.mbb .resp:after{content:"";display:block;width:2px;height:34px;margin:16px auto 0;background:linear-gradient(#D4AF37,transparent)}

.mbb section.darks:last-of-type{padding-bottom:28px}
.mbb .prog{flex-wrap:nowrap}
@media (max-width:520px){.mbb .prog span{font-size:10px;letter-spacing:.14em;padding:8px 14px;white-space:nowrap}.mbb .prog span i{display:none}.mbb .prog span:after{content:attr(data-s)}}
.mbb .prog span i{font-style:normal}
@media (max-width:820px){.mbb .prod{grid-template-columns:1fr;text-align:center}.mbb .prod .seal{max-width:120px;margin:0 auto}
.mbb .covers{grid-template-columns:repeat(3,1fr);max-width:360px}.mbb .mods li{grid-template-columns:48px 1fr}.mbb .ohero{padding:26px 0 48px}}
"""

PAGE_CSS = """<style>
body{background:#100D08!important}
#__AGREE__{background:linear-gradient(110deg,#9A7623 0%,#D4AF37 35%,#F3E2A6 60%,#D4AF37 80%,#9A7623 100%)!important;background-size:220% 100%!important;border:0!important;border-radius:4px!important;box-shadow:0 16px 40px rgba(212,175,55,.25)!important;max-width:560px!important;width:100%!important;margin:0 auto!important;display:block!important;transition:background-position .6s,transform .3s,box-shadow .3s!important}
#__AGREE__:hover{background-position:100% 0!important;transform:translateY(-2px)}
#__AGREE__,#__AGREE__ *{color:#231A03!important;font-family:Montserrat,Arial,sans-serif!important;font-weight:800!important;letter-spacing:.1em!important;text-transform:uppercase!important}
#__DISAGREE__{background:transparent!important;border:0!important;box-shadow:none!important;max-width:560px!important;width:100%!important;margin:0 auto!important;display:block!important}
#__DISAGREE__,#__DISAGREE__ *{color:#8C846F!important;font-family:Montserrat,Arial,sans-serif!important;font-weight:500!important;text-transform:none!important;letter-spacing:.02em!important;text-decoration:underline!important}
#__ROW__{display:flex!important;flex-direction:column!important;align-items:center!important;gap:6px;max-width:620px;margin:0 auto!important}
#__ROW__>div{width:100%!important;max-width:100%!important;flex:0 0 auto!important}
@media (max-width:520px){#__AGREE__,#__AGREE__ *{letter-spacing:.06em!important;font-size:14px!important}}
</style>"""

MC_MODULES = [
    ("Own what you make", "Put every song in your name before the next one goes out."),
    ("Record at a high level at home", "A clean vocal in the room you already have."),
    ("Finish songs that sound finished", "Chords on purpose and a hook that lands."),
    ("Release on purpose", "One listener, one message, and no fake promo."),
    ("Get on the radio", "Pick the stations that can say yes, and pitch the right way."),
    ("Get paid", "Price your work so the right buyers say yes, and build a paid offer."),
    ("Your one-page plan", "Your next 30 days on one page, ready to run."),
]


def h1(a, b):
    return f'{E(a)}<span class="gi">{E(b)}</span>'


SHORT = {"Order complete": "Ordered", "Minicourse unlocked": "Unlocked", "One-time add-on": "Add-on",
         "Your access": "Access", "Last step: the Planner": "Last step", "Last step: the Blueprint": "Last step"}


def prog(steps, now):
    out = []
    for i, s in enumerate(steps):
        cls = "done" if i < now else ("now" if i == now else "")
        out.append(f'<span class="{cls}" data-s="{E(SHORT.get(s, s))}"><i>{E(s)}</i></span>')
    return f'<div class="prog">{"".join(out)}</div>'


def prod_card(name, line, tag):
    return (f'<div class="prod rv" data-d="2"><div class="seal">{seal("o", spin=True, mono_size=96)}</div>'
            f'<div><h3>{E(name)}</h3><p>{E(line)}</p><span class="tag">{E(tag)}</span></div></div>')


def page(top, hero_h, hero_sub, card, pain, agitate, solve_h, solve, get_h, gets, future, price_now, price_was, price_terms, price_note, response):
    paras = "".join(f'<p class="rv">{p}</p>' for p in pain + agitate)
    gl = "".join(f'<li>{E(a)}{f"<small>{E(b)}</small>" if b else ""}</li>' for a, b in gets)
    was = f'<span class="was">{E(price_was)}</span>' if price_was else ""
    note = f'<p class="note">{price_note}</p>' if price_note else ""
    return f"""{FONT_LINK}<style>{CSS}{OCSS}</style><div class="mbb">
{top}
<section class="ohero"><div class="w">
<span class="okick rv">{hero_h[0]}</span>
<h1 class="rv">{hero_h[1]}</h1>
<p class="sub rv" data-d="1">{hero_sub}</p>
{card}
</div></section>
<section class="light"><div class="n">
{paras}
<h2 class="rv" style="margin-top:34px">{solve_h}</h2>
{solve}
</div></section>
<section class="darks"><div class="n center">
<p class="kick rv" style="color:#D4AF37">What you get</p>
<h2 class="rv">{get_h}</h2>
<ul class="get rv">{gl}</ul>
<div class="future rv"><p>{future}</p><small>Picture it</small></div>
<div class="price rv">{was}<span class="now">{E(price_now)}</span><span class="terms">{E(price_terms)}</span>{note}</div>
<p class="resp rv">{response}</p>
</div></section></div>{JS}"""


def mods_html():
    return '<ol class="mods">' + "".join(f'<li class="rv"><div><b>{E(a)}</b><span>{E(b)}</span></div></li>' for a, b in MC_MODULES) + "</ol>"


def minicourse_up(key, kind):
    b = BOOKS[key]
    what = "e-book" if kind == "eb" else "paperback"
    top = prog(["Order complete", "One-time add-on", "Your access"], 1)
    return page(
        top,
        (f"{E(b['title'])} is yours · one thing before you go", h1("You Bought The Book. ", "Now Run It.")),
        "The Get Heard and Paid minicourse turns what you just bought into a plan you run this week. "
        "Seven modules, all open the minute you add it. Finish in a day, or take the full seven.",
        prod_card("Get Heard and Paid", "The minicourse. Seven modules, one action at a time.", "Adds to this order"),
        [f"Here's what usually happens. You read a good book. You agree with every page. Then Monday comes, the work piles up, and the book goes on a shelf."],
        ["That's not a reading problem. It's a doing problem. <b>Every week the ideas sit, the songs sit, the price sits</b>, and somebody slower than you moves first."],
        h1("Every Lesson Ends ", "With One Move."),
        '<p class="rv">The minicourse gives each idea a job. You don\'t read about the business. You run it, one module at a time.</p>' + mods_html(),
        h1("Seven Modules. ", "One Plan."),
        [("All 7 modules, open the minute you add it", ""),
         ("A video, an audio talk and a one-page summary for every module", ""),
         ("24 written lessons", "Each one ends with one action and a way to check your work"),
         ("Your one-page plan, built as you go", "Done in 7 days or less"),
         ("All 10 HOT BEATS Vol. X beats, the companion guide and the license", "Inside Module 3, potentially a $2,970 value"),
         ("Every update I add", "At no extra cost")],
        "A week from now, your songs are in your name, your next release has a date, ten stations have your pitch, and your price fits the buyer you have today.",
        "$247", "", "One payment · Yours to keep", "",
        "Click the gold button. It goes on the order you just placed.",
    )


def planner_down(key, kind):
    b = BOOKS[key]
    top = prog(["Order complete", "Last step: the Planner", "Your access"], 1)
    days = [("Days 1 to 4", "Put every song in your name before you release another one"),
            ("Days 5 to 12", "Record a clean vocal and finish a song that sounds finished"),
            ("Days 13 to 21", "Release to one listener and pitch 10 stations that can say yes"),
            ("Days 22 to 26", "Open one income stream, priced so the right buyers say yes"),
            ("Days 27 to 30", "Write your next 30 days")]
    dl = '<ol class="mods">' + "".join(f'<li class="rv"><div><b>{E(a)}</b><span>{E(c)}</span></div></li>' for a, c in days) + "</ol>"
    return page(
        top,
        (f"{E(b['title'])} is yours · last step", h1("Not Ready For A Course? ", "Take The Plan.")),
        "The 30-Day Get Heard and Paid Planner turns the seven moves into 30 single actions. Open the page, do the action, check the box.",
        prod_card("The 30-Day Planner", "Thirty days. One action a day.", "Adds to this order"),
        ["Maybe you said no to the course because you don't need more lessons right now. You need to know what to do tomorrow morning."],
        ["Without a plan, a busy month eats the good ideas. <b>Thirty days go by and nothing in the business moved.</b>"],
        h1("Thirty Days, ", "Already Planned."),
        '<p class="rv">Every day has one action. Nothing to figure out. Here is how the month runs:</p>' + dl,
        h1("One Page. ", "One Action A Day."),
        [("The 30-Day Get Heard and Paid Planner", "Download it and start Day 1 tonight"),
         ("30 single actions", "Each one takes one sitting"),
         ("Yours to keep", "Run it again every month")],
        "Day 30: every song in your name, a finished release out, ten pitches sent, one paid offer open, and your next 30 days already written.",
        "$19.99", "", "One payment · Yours to keep", "",
        "Click the gold button and the Planner goes on your order.",
    )


def library_oto():
    covers = "".join(f'<img src="{BOOKS[k]["cover"]}" alt="{E(BOOKS[k]["title"])}">' for k in ["surviving", "radio", "mega", "ps", "ht", "six"])
    top = prog(["Minicourse unlocked", "One-time add-on", "Your access"], 1)
    return page(
        top,
        ("Your minicourse is unlocked · one thing before you go", h1("The Minicourse Is Yours. ", "Add The Whole Library.")),
        "All six Music Biz Manifesto e-books in one download.",
        f'<div class="covers rv" data-d="2">{covers}</div>',
        ["The minicourse shows you the moves. The books show you why each move works, and what to do when one gets hard."],
        ["A move you don't fully understand is a move you stop making. <b>The first hard week is where most plans quietly end.</b>"],
        h1("Six Books. ", "One Download."),
        '<p class="rv">All six e-books, on your phone, tablet or computer, the minute you add them.</p>'
        '<ol class="mods">' + "".join(f'<li class="rv"><div><b>{E(BOOKS[k]["title"])}</b><span>{E(BOOKS[k]["sub"])}</span></div></li>'
                                      for k in ["surviving", "radio", "mega", "ps", "ht", "six"]) + "</ol>",
        h1("The Whole Library, ", "Right Now."),
        [("All six e-books", "Surviving, Radio Ready, Mega Manual, 12 Producer Secrets, High-Ticket and Six-Figure"),
         ("Instant download", "Read on your phone, tablet or computer"),
         ("Yours to keep", "")],
        "Next time a move gets hard, you open the book on your phone and read why it works, that same night.",
        "$47", "$119.94", "All six e-books · One payment", "Bought one by one, these six e-books cost $119.94 ($19.99 each). Here, all six are $47. You keep your minicourse either way.",
        "Click the gold button. It goes on the order you just placed.",
    )


def tocs_up():
    top = prog(["Minicourse unlocked", "One-time add-on", "Your access"], 1)
    return page(
        top,
        ("One more step for your 30-day plan", h1("Run The Business ", "Without Running Yourself Into The Ground.")),
        "The Overworked Creator System is how I plan, make and release music with one person doing every job.",
        prod_card("The Overworked Creator System", "The operating system for one person doing every job.", "Adds to this order"),
        ["You're the writer, the producer, the marketer and the bookkeeper. The work gets done, but it costs you sleep."],
        ["When one person carries every job, <b>the business only grows as fast as you can stay awake.</b> That's a ceiling, and it gets lower every busy month."],
        h1("One System ", "For Every Job."),
        '<p class="rv">The system shows you what to plan, what to batch and what to drop, so the work runs on a schedule instead of on your energy.</p>',
        h1("The Whole System, ", "Step By Step."),
        [("The video walkthrough of the whole system", ""),
         ("The full Blueprint PDF, step by step", ""),
         ("Yours to keep, with every update I add", "")],
        "A month from now, your week has a shape. You know what you're making on Monday, what goes out on Friday, and what you stopped doing for good.",
        "$47", "$97", "One payment · This page only", "This price shows up once, right here. Close this page, and the system is $97 again.",
        "Click the gold button. It goes on the order you just placed.",
    )


def blueprint_down():
    top = prog(["Minicourse unlocked", "Last step: the Blueprint", "Your access"], 1)
    return page(
        top,
        ("Last step", h1("Skip The Videos. ", "Keep The Blueprint.")),
        "The same system in one PDF, without the video walkthrough. Every step on paper, nothing to watch.",
        prod_card("The Blueprint PDF", "The full Overworked Creator System, on paper.", "Adds to this order"),
        ["Maybe you said no because you don't have time for more videos. That's fair. You're busy."],
        ["Busy is the reason to have a system. <b>Without one, the busiest weeks are the ones where nothing moves.</b>"],
        h1("Every Step ", "On Paper."),
        '<p class="rv">Print it, pin it up, and run your week from it.</p>',
        h1("The Blueprint, ", "Right Now."),
        [("The full Overworked Creator System Blueprint PDF", "Instant download"),
         ("Yours to keep, with every update I add", "")],
        "Next Monday, you open one page and know exactly what to make, what to send and what to skip.",
        "$11", "$27", "One payment · This page only", "This price shows up once, right here. Close this page, and the Blueprint is $27 again. You keep your minicourse either way.",
        "Click the gold button and the Blueprint goes on your order.",
    )


def foot():
    from post_pages import FOOT
    return f"""{PAGE_CSS}<div class="mbb" style="background:#100D08">{FOOT}</div><style>.mbb .foot{{border-top:1px solid rgba(212,175,55,.18);padding:34px 24px 40px;text-align:center;color:#8C846F;font-size:12.5px;font-family:Montserrat,Arial,sans-serif;line-height:1.7}}.mbb .foot .brand{{font-family:Fraunces,Georgia,serif;font-size:16px;color:#F7F1E2;margin-bottom:10px}}.mbb .foot .brand i{{color:#D4AF37}}.mbb .foot a{{color:#B3AA92;margin:0 8px;text-decoration:none}}.mbb .foot p{{margin:0 0 10px}}</style>"""


def build():
    pages = {}
    for k in BOOKS:
        pages[f"{k}-eb-up"] = minicourse_up(k, "eb")
        pages[f"{k}-pb-up"] = minicourse_up(k, "pb")
        pages[f"{k}-eb-down"] = planner_down(k, "eb")
        pages[f"{k}-pb-down"] = planner_down(k, "pb")
    pages["mc-library"] = library_oto()
    pages["mc-tocs"] = tocs_up()
    pages["mc-blueprint"] = blueprint_down()
    return pages


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "offers")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "foot.html"), "w").write(foot())
    bad = re.compile(r"\b(free|independent|indie|workshop|training|subscribe|musicoach|paypal)\b", re.I)
    for k, h in build().items():
        open(os.path.join(out, k + ".html"), "w").write(h)
        txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)))
        if bad.search(txt):
            print("WORDS", k, bad.findall(txt))
    print(len(build()), "pages")
