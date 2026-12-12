"""Guide opt-in pages for Music Biz Manifesto, in the same brand as the book pages.

His words (Dec 11, 3:14 PM ET): "ALL PAGES IN MBM MUST HAVE NEW on BRAND UPDATE with
transitions ... Update all guide pages (EVERY PAGE ON MBM needs this new update, link and
email check.)"  8:12 PM: "We need flow, we need space, and nothing must be broken."

Each page keeps its own systeme opt-in form (same fields, tags, automations, next step).
This builds two blocks per guide: TOP (above the form) and AFTER (below the form).
The form button text is set natively by the apply script ("Send Me The <guide>").
Copy: PASTOR, fourth-grade words, for people already moving; no "free", no
"independent", no money promises; every section ends on one action.
"""
import os, re, html
from books import CSS, FONT_LINK, JS, E, SITE, BOOKS, REVIEWS
from brand import COVERS

PROOF = ('<span class="stars">★★★★★</span>From the author of <b>15 books</b>, six of them on the music business, '
         'and a coach to 8-figure business owners.')

GUIDES = {
    "radio": dict(
        guide="The Radio Ready Scorecard", book="radio", cover="radio",
        h1=["Get The Radio Ready Scorecard And See What's Missing ", ("Before You Spend Another Dollar On Promotion",)],
        sub2='Aim Your Next Push At The Right Listener',
        objection="If you've paid for promotion before and heard nothing back, it wasn't your song. It was the gap this scorecard finds.",
        sub="A quick scorecard that shows what's missing before you spend another dollar on promotion.",
        inside=[("Business and ownership", "What you own in the song, and what you'd give up if you signed it away."),
                ("Rapport and network", "The real relationships that open doors in your field."),
                ("Hook and listener", "The exact listener this song is for."),
                ("Your marketplace", "Where that listener already spends time.")],
        pain="Your work is good. You already know that.",
        agitate="So why do worse songs get the spins? It was never talent. It's the doors, the people and the hook. Pour promotion on a gap and the gap just gets louder.",
        pull=("Promotion doesn't fix a gap. ", "It makes it louder."),
        turn="The scorecard shows the gap in one sitting, before you pay to promote.",
        future="Picture your next push aimed at the right listener, with the right people already on your side.",
        loss="Or picture another promo budget spent, and the same quiet after.",
        ps="Score one song tonight. The lowest number is your next move.",
        pps="It takes one sitting. Send it to your inbox now, before your next promo spend."),
    "mega": dict(
        guide="The Music Marketing Quick Plan", book="mega", cover="marketing",
        h1=["Get The Music Marketing Quick Plan And See Why Your Posts Get Likes ", ("But Not Buyers",)],
        sub2='Give Every Post A Job',
        objection="If you've tried posting more and it didn't move sales, more was never the answer. A clear job for each post is.",
        sub="One page of clarity before you make another post: your message, your buyer and your next step.",
        inside=[("Your message", "What your music is about, in one sentence."),
                ("Your listener", "The exact person it's for."),
                ("Where they are", "Where your buyer already spends time online."),
                ("Your offer", "What every post tells people to do next.")],
        pain="You show up. You post. You put in the work.",
        agitate="But likes don't pay. A post with no job gets seen and forgotten, and the buyer who was ready moves on to the one who asked.",
        pull=("Every post needs a job. ", "Likes are not a job."),
        turn="Winners give every post a job. This plan puts yours on one page.",
        future="Picture your next ten posts, each pointing to one clear next step, and buyers taking it.",
        loss="Or picture ten more posts that get likes and leave nothing behind.",
        ps="Fill it out before your next post. You'll see the gap in five minutes.",
        pps="It's one page. Send it to your inbox now, before you post again."),
    "surviving": dict(
        guide="The Ownership Audit", book="surviving", cover="ownership",
        h1=["Get The Ownership Audit And See ", ("Who Really Gets Paid For Your Work",)],
        sub2="Protect What You've Built Before You Scale It",
        objection="If the paperwork feels like a mess you'll sort out later, later is where songs get lost. The audit takes it one song at a time.",
        sub="A short audit that shows what you control: masters, publishing, files and your buyer list. And what to protect first.",
        inside=[("Your assets", "Who owns each master and each song you've put out."),
                ("Your money", "Where your music money goes, and what you can sell again."),
                ("Your network", "The people who open doors, before you need a favor."),
                ("Your control", "Your website and buyer list in your name, not a platform's.")],
        pain="You have work out. People pay for it. You're moving.",
        agitate="But when the paperwork is missing, money your song earns can sit with nobody's name on it. A partner can freeze the song you worked hardest on. A rushed deal can take the masters you paid for.",
        pull=("Winners protect the asset ", "before they scale it."),
        turn="This audit shows where you stand in one sitting, and which hole to close first.",
        future="Picture your next release with every master, split and file in your name, and buyers you can reach without asking a platform.",
        loss="Or picture a year from now with nothing changed: more work out, and still no clear answer on who gets paid.",
        ps="Do the audit on one song tonight. The hole you find first is the one costing you the most.",
        pps="It takes one sitting. Send it to your inbox now, before your next release goes out."),
    "ht": dict(
        guide="The Music Pricing + Dream Buyer Worksheet", book="ht", cover="pricing",
        h1=["Get The Music Pricing + Dream Buyer Worksheet And See If Your Price ", ("Fits The Buyer You Want",)],
        sub2='Say Your Price Once And Hear Yes',
        objection="If you've raised your price before and lost the deal, the price wasn't the problem. The buyer was. This worksheet helps you name the right one.",
        sub="Name your sound, your value and your buyer before you lower the price again.",
        inside=[("Signature sound", "The one sound or service people know you for."),
                ("Value", "The problem your music, production or service solves."),
                ("Price", "How to say your price without apologizing."),
                ("Dream buyer", "Who it's for, in one sentence."),
                ("Finishing", "Shipping something every week.")],
        pain="You're good. People pay you.",
        agitate="But every discount teaches buyers your work is worth less. The wrong buyer haggles, the right buyer never hears your name, and you work more for less.",
        pull=("Price for the buyer you want, ", "not the one in front of you."),
        turn="This worksheet shows whether your price fits the buyer you have now, and the buyer you want next.",
        future="Picture saying your price once, out loud, and hearing yes from the buyer you wanted.",
        loss="Or picture another year of cutting the price to close the deal.",
        ps="Fill it out before your next quote.",
        pps="Send it to your inbox now and use it on your very next quote."),
    "six": dict(
        guide="The $100 Home Studio Starter Checklist", book="six", cover="studio",
        h1=["Get The $100 Home Studio Starter Checklist And See What You Can ", ("Finish With What You Already Own",)],
        sub2='Finish More Without Buying More',
        objection="If you've bought gear before and still didn't finish, gear wasn't the problem. This checklist puts finishing first.",
        sub="One page that shows what you really need to deliver, and what you can skip.",
        inside=[("What you have", "What you can already deliver with: a phone, a computer or a budget mic."),
                ("Your tools", "The recording program that does the job."),
                ("Finishing", "The steps from start to done."),
                ("Before you press record", "What to know before the session starts."),
                ("Your skills", "The service you can offer with what you own now.")],
        pain="You deliver. People pay you. And there's always one more piece of gear on the list.",
        agitate="Every upgrade you wait on is a song that doesn't ship. The work stacks up half done while the gear list grows.",
        pull=("The ones who win ", "finish with what they have."),
        turn="This checklist shows what you need, what you can skip, and how to finish with what's already on your desk.",
        future="Picture next month with more finished work out the door and no new gear bill.",
        loss="Or picture it with the same half-done sessions and one more box on the shelf.",
        ps="Run the checklist before your next gear order.",
        pps="It's one page. Send it to your inbox now and use it in your next session."),
    "ps": dict(
        guide="The Producer Fundamentals Cheat Sheet", book="ps", cover="producer",
        h1=["Get The Producer Fundamentals Cheat Sheet And See Why Your Song Still Sounds ", ("Almost Finished",)],
        sub2='Name The Problem. Fix The Song.',
        objection="If theory always felt like school, this isn't that. It's one page, in plain words, built for the session.",
        sub="Twelve music basics on one page: the theory under the hits, in plain words.",
        inside=[("Notes and distance", "The notes in a key, and how far apart they sit."),
                ("Chords", "Root, third and fifth, built fast."),
                ("Progressions", "A 1-4-5 you can use tonight."),
                ("Keys and scales", "Move the same shapes to a new key."),
                ("Your ear", "Hear it before you touch the mouse.")],
        pain="Your tracks are good. People pay for your sound.",
        agitate="But almost finished is where songs die. You know something's off and can't name it, so you tweak for hours and ship late, or not at all.",
        pull=("The pros know why the hits work, ", "not just that they do."),
        turn="This sheet puts the basics on one page, so you can name the problem and fix it.",
        future="Picture your next session moving fast because you know what the notes are doing.",
        loss="Or picture the same session at 2 a.m., guessing again.",
        ps="Keep it next to your keyboard. One skill a week is all it takes.",
        pps="Send it to your inbox now and use it in your next session."),
    "release": dict(
        guide="The 7 Biggest Mistakes Before a Release", book="surviving", cover="release",
        h1=["Get The 7 Biggest Mistakes Before a Release And Find The One ", ("That Could Sink Your Next Song",)],
        sub2='Check Every Box Before Release Day',
        objection="If you've had a release go quiet before, it likely wasn't the song. One of these seven steps got missed.",
        sub="Find the one that's costing you, and fix it before your next song goes out.",
        inside=[("Protected", "Your songs registered, and you signed up with a PRO."),
                ("Owned", "Your master and your publishing, kept straight."),
                ("Finished", "Your song scored on melody, harmony and rhythm."),
                ("Aimed", "Your one listener, in one sentence."),
                ("Scheduled", "Your release date set 3 to 4 weeks out."),
                ("Real", "No paid plays, streams, followers or playlist promises."),
                ("Said right", "Promo with a hook, a story and one action.")],
        pain="You've got a release coming. The song is good.",
        agitate="But one missed step can sink it: songs not registered, a date set too soon, promo with no hook. And you only get one first week.",
        pull=("You only get ", "one first week."),
        turn="This guide lists the seven mistakes that sink good releases, and the fix for each.",
        future="Picture release day with every box checked and the right people waiting for it.",
        loss="Or picture a good song out on a Friday, and gone by Monday.",
        ps="Check your next release against all seven tonight.",
        pps="Send it to your inbox now, before your release date gets close."),
    "diagnostic": dict(
        guide="The Growth Diagnostic", book=None, cover="diagnostic",
        h1=["Get The Growth Diagnostic And See ", ("Where Your Growth Is Leaking",)],
        sub2="Fix The Right Limit First",
        objection="If you've tried to fix everything at once before, that's why it felt slow. One limit at a time is how winners keep winning.",
        sub="Six areas. One score. The one limit to fix first.",
        inside=[("Reach", "The right buyers know your name, not just more people."),
                ("Marketing", "Your marketing turns attention into sales, not just likes."),
                ("Ownership", "Every master, split, file and buyer contact in your name, on paper."),
                ("Pricing", "Your price fits the buyer you have now."),
                ("Production", "You deliver at a high level, on time, every time."),
                ("Craft", "You know why the hits work, not just that they do.")],
        pain="You're already winning. Work goes out. People pay for it.",
        agitate="But growth stalls at one limit, and it's rarely the one you're working on. You push harder on reach while ownership leaks, or polish the sound while the price stays low.",
        pull=("Growth stalls at one limit. ", "Find it first."),
        turn="The Growth Diagnostic scores all six areas in one sitting and shows the one limit to fix first.",
        future="Picture next quarter with your biggest limit fixed and every other area pulling in the same direction.",
        loss="Or picture it with the same leak, and more effort poured on top.",
        ps="Score yourself tonight. Your lowest area is your next move.",
        pps="It takes one sitting. Send it to your inbox now."),
}


def h1(parts):
    out = ""
    for p in parts:
        out += f'<span class="gi">{E(p[0])}</span>' if isinstance(p, tuple) else E(p)
    return out


def btn(label, small="PDF · sent to your inbox right away"):
    return f'<a class="btn" href="#mbf-order">{E(label)}<small>{E(small)}</small></a>'


# Layout follows the Kennedy Magnetic Marketing "Business To Business" landing page template
# (Toolkit.zip, 06 Landing Page Template): headline, picture of the guide and the opt-in box on
# top; then a benefit headline, a short intro, the problem, the benefit list, the objection
# answered, the call to action back to the box, and what people are saying.
# Brunson's Lead Funnels rules for the top: headline, image of the magnet, the box, and the
# exact instruction right above the box.

EXTRA_CSS = """
.mbb .hero.g{padding:40px 0 26px}
.mbb .gcov{max-width:230px;margin:26px auto 0;border:1px solid rgba(212,175,55,.4);border-radius:3px;filter:drop-shadow(0 26px 36px rgba(0,0,0,.55));animation:mbbFloat 7s ease-in-out infinite}
.mbb .tell{text-align:center;color:var(--cream);font-weight:600;font-size:16.5px;margin:26px auto 0;max-width:600px}
.mbb .tell span{display:block;color:#98917E;font-weight:500;font-size:13px;margin-top:4px}
.mbb .gl{list-style:none;padding:0;margin:22px 0 26px}
.mbb .gl li{position:relative;padding:0 0 14px 34px;color:var(--ink2);font-size:16.5px;line-height:1.55}
.mbb .gl li b{color:var(--ink)}
.mbb .gl li:before{content:"✓";position:absolute;left:0;top:1px;width:22px;height:22px;border-radius:50%;background:linear-gradient(135deg,#F3E2A6,#B8923D);color:#231A03;font-size:12px;font-weight:800;display:flex;align-items:center;justify-content:center}
.mbb .formpad{background:var(--cream2);height:28px}
.mbb .final h2{font-size:clamp(26px,3.4vw,38px)}
"""


def label_for(g):
    return "Send me " + g["guide"][0].lower() + g["guide"][1:]


def top(key):
    g = GUIDES[key]
    b = BOOKS[g["book"]] if g["book"] else {"title": "Music Biz Manifesto"}
    return f"""{FONT_LINK}<style>{CSS}{EXTRA_CSS}</style>{form_css("__FORMID__")}<div class="mbb">
<div class="top">Music Biz Manifesto <i>· {E(g['guide'])}</i></div>
<section class="hero g"><div class="w">
<p class="kick rv" style="color:#D4AF37">{"Music business growth advisory" if not g["book"] else "From " + E(b["title"])} · Terrance Wilburn</p>
<h1 class="rv">{h1(g['h1'])}</h1>
<p class="sub rv" data-d="1">{E(g['sub'])}</p>
<img class="gcov rv" data-d="2" src="{COVERS[g['cover']]}" alt="{E(g['guide'])} by Terrance Wilburn">
<p class="tell rv" id="mbf-order">Enter your first name and email below, and I'll send it to you right away.<span>It lands in your inbox as a PDF.</span></p>
</div></section><div class="formpad"></div></div>{JS}"""


def after(key):
    g = GUIDES[key]
    b = BOOKS[g["book"]] if g["book"] else {"title": "Music Biz Manifesto"}
    lis = "".join(f"<li class=\"rv\"><b>{E(n)}.</b> {E(d)}</li>" for n, d in g["inside"])
    revs = "".join(f'<div class="rev rv"><div class="st">★★★★★</div><p>“{E(q)}”</p><small>{E(n)}<i>{E(c)}</i></small></div>' for q, n, c in REVIEWS)
    return f"""{FONT_LINK}<style>{CSS}{EXTRA_CSS}</style><div class="mbb">
<section class="light"><div class="n">
<p class="kick rv">A note from Terrance Wilburn</p>
<h2 class="rv">{E(g['sub2'])}</h2>
<p class="lead rv">{E(g['pain'])}</p>
<p class="rv">{E(g['agitate'])}</p>
<div class="pq rv">{E(g['pull'][0])}<span>{E(g['pull'][1])}</span></div>
<p class="rv">{E(g['turn'])} With {E(g['guide'])}, you'll see:</p>
<ul class="gl">{lis}</ul>
<p class="rv">{E(g['objection'])}</p>
<p class="rv"><b>Enter your first name and email in the box above, and I'll send {E(g['guide'])} to you right away.</b></p>
<div class="center rv">{btn("Get instant access now")}</div>
<p class="sig rv">Terrance Wilburn</p><p class="sigt rv">{"Music Biz Manifesto" if not g["book"] else "Author of " + E(b["title"])}</p>
</div></section>
<section class="light2"><div class="w">
<div class="center"><p class="kick rv">From readers</p><h2 class="rv">Here's What People Are Saying</h2></div>
<div class="revs">{revs}</div></div></section>
<section class="darks final"><div class="n center">
<p class="kick rv" style="color:#D4AF37">Here is what to do next</p>
<h2 class="rv">{E(g['future'])}</h2>
<p class="rv">{E(g['loss'])}</p>
{btn(label_for(g))}
<div class="pps rv"><p><b>P.S.</b> {E(g['ps'])} <a href="#mbf-order" style="color:#D4AF37;text-decoration:underline">Send it to me.</a></p>
<p><b>P.P.S.</b> {E(g['pps'])} <a href="#mbf-order" style="color:#D4AF37;text-decoration:underline">Get it now.</a></p></div>
</div></section>
<div class="foot"><div class="brand">Music Biz Manifesto <i>· Terrance Wilburn</i></div>
<p>Educational information only. No earnings or results are guaranteed. Published by VIRGO 81 LLC.</p>
<a href="{SITE}/terms">Terms</a>·<a href="{SITE}/privacy">Privacy</a>·<a href="mailto:info@musicbizmanifesto.com">info@musicbizmanifesto.com</a></div>
</div>{JS}"""


def form_css(form_id):
    f = "#" + form_id
    return f"""<style>
{f}{{background:#fff!important;border:1px solid #E1D4B8!important;border-radius:8px!important;box-shadow:0 18px 44px rgba(60,40,10,.08)!important;max-width:560px!important;margin:0 auto!important}}
@media (max-width:640px){{{f}{{width:calc(100% - 32px)!important}}}}
{f} button,{f} button *{{font-size:14px!important;line-height:1.3!important}}
{f} button{{min-height:54px!important;padding:14px 16px!important}}
{f} input{{box-sizing:border-box!important;border:1px solid #DCCFB2!important;border-radius:4px!important;font-family:Montserrat,Arial,sans-serif!important;font-size:16px!important;background:#fff!important;color:#221D12!important}}
{f} input:focus{{outline:none!important;border-color:#B8923D!important;box-shadow:0 0 0 3px rgba(212,175,55,.2)!important}}
{f} button{{background:linear-gradient(110deg,#9A7623 0%,#D4AF37 35%,#F3E2A6 60%,#D4AF37 80%,#9A7623 100%)!important;color:#231A03!important;border:0!important;border-radius:4px!important;font-family:Montserrat,Arial,sans-serif!important;font-weight:800!important;letter-spacing:.1em!important;text-transform:uppercase!important;box-shadow:0 14px 34px rgba(212,175,55,.22)!important}}
{f} button *{{color:#231A03!important;font-family:Montserrat,Arial,sans-serif!important}}
</style>"""


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "guides")
    os.makedirs(out, exist_ok=True)
    bad = re.compile(r"\b(free|independent|indie|workshop|training|subscribe|guarantee[ds]?)\b", re.I)
    for k in GUIDES:
        for name, fn in (("top", top), ("after", after)):
            h = fn(k)
            open(os.path.join(out, f"{k}-{name}.html"), "w").write(h)
            txt = re.sub(r"<(style|script)[^>]*>.*?</\1>", "", h, flags=re.S)
            txt = html.unescape(re.sub(r"<[^>]+>", " ", txt))
            hits = [w for w in bad.findall(txt) if w.lower() != "guaranteed"]
            if hits:
                print("WORDS", k, name, hits)
        print(k, "ok")
