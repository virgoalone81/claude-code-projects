# The 6 book-guide sequences (5 emails each), rewritten in PASTOR.
# Problem, Amplify, Story, Transformation, Offer, Response. Fourth-grade words.
# No prices, no "free", no "independent", no money promises. One response line, then P.S. and P.P.S.
# Stories used are his own, already on his pages: Atlanta beat machine and Dollar Tree tapes (Breakthrough page),
# King of Crunk Studios on Crunk Rock 2009, Full Sail valedictorian 2023, 15 books (About page),
# the Pringles can demo (kit email 2, approved Dec 11).
# Same subjects' topics, same links, same delays. Each email names only the next email's topic.
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit_emails import body

SITE = "https://www.musicbizmanifesto.com"
YT = "https://www.youtube.com/@musicbizmanifesto"
COURSE = SITE + "/get-heard-and-paid-course"
SESSION = SITE + "/book-your-session"
CF = "https://d1yei2z3i6k35z.cloudfront.net/8133091/"

SAVE = ["How to save your PDF:", "Tap the link above. Tap the download arrow. Find the file in your Downloads.",
        "On an iPhone, tap Share, then Save to Files."]

BOOKS = {
    "radio": dict(
        ids=[6104185, 6104190, 6104192, 6104193, 6104221],
        guide="Radio Ready Scorecard", short="Scorecard",
        url=CF + "6b1bef0c3bc4b9.95099079_MBM-Radio-Ready-Scorecard.pdf",
        book="The Radio Ready Report", pb=SITE + "/radio-ready-paperback", e2_link="guide",
        guide_job="It shows you the weak link before you spend another dollar of effort on promotion.",
        problem=["{first_name}, you keep changing the mix.", "Because that is easier than admitting you don't know who the song is for."],
        amplify=["So you mix it again.", "You post it again.", "And it lands in front of the wrong people again."],
        e3=dict(tease="why your song may not be the problem", subject="Your song may not be the problem", preview="Your aim might be.",
                p=["{first_name}, making the song was never the whole job.", "You can make something great and still aim it at the wrong door."],
                a=["Wrong door, wrong people, no answer.", "Then you start to doubt the song."],
                t=["When you know your exact listener, you stop guessing.", "You know who to reach, what to say and where to go."]),
        fixes=["The right key to the right city. Why talent alone doesn't open every door.",
               "Rapport is the conduit. How the right relationships and better questions create access.",
               "Finding the hook. Define your listener, the bait and the right place to fish.",
               "Ownership over applause. Keep control while you build a career around the asset."]),
    "mega": dict(
        ids=[6104291, 6104316, 6104318, 6104320, 6104321],
        guide="Music Marketing Quick Plan", short="Quick Plan",
        url=CF + "6b1bf5cd37e8d4.11953550_MBM-Music-Marketing-Quick-Plan.pdf",
        book="The Mega Manual on Music Marketing", pb=SITE + "/mega-manual-paperback", e2_link="yt",
        guide_job="It tells you what your next post is supposed to sell.",
        problem=["{first_name}, you post every day.", "But you can't say what the post is supposed to sell."],
        amplify=["So people like it and scroll on.", "Likes are not buyers.", "And every post with no target costs you a day."],
        e3=dict(tease="why great music is only half the job", subject="Great music is only half the job", preview="The other half is getting it heard.",
                p=["{first_name}, great music is only half the job.", "The other half is getting it in front of the right people, with a clear offer."],
                a=["Skip that half and the best song you ever made sits still.", "Not because it's bad. Because nobody knows what to do next."],
                t=["When you have one clear message and one clear offer, people know what to do.", "That is when posts turn into buyers."]),
        fixes=["Marketing frameworks that make you nail your message, your market and your offer.",
               "Sales-letter structures you can copy instead of staring at a blank page.",
               "Positioning that makes people get what you're about in seconds.",
               "A clear path from attention all the way to the offer.",
               "No pretending that streams alone are a business model."]),
    "surviving": dict(
        ids=[6104329, 6104330, 6104331, 6104332, 6104333],
        guide="Ownership Audit", short="Audit",
        url=CF + "6b1bef0c331259.04504571_MBM-Ownership-Audit.pdf",
        book="Surviving the Music Business", pb=SITE + "/surviving-paperback", e2_link="yt",
        guide_job="It shows you who really owns your work, and who gets paid for it.",
        problem=["{first_name}, you are chasing access.", "While somebody else is quietly building ownership."],
        amplify=["Access feels like progress.", "But if you don't own the work, every win belongs to somebody else.", "And you find out late, when the work pays off for somebody else."],
        e3=dict(tease="why it's time to stop begging for a key", subject="Stop begging for a key", preview="Waiting is the most dangerous place to live.",
                p=["{first_name}, here is the most dangerous place you can live:", "waiting for somebody else to decide when your career gets to begin."],
                a=["Every month you wait is a month somebody else sets your terms."],
                t=["When you own your work and know how the business runs, you stop asking for the key.", "You start building the door."]),
        fixes=["The key to the city. Why the right key matters far more than raw talent.",
               "The two sides of the business. Fame and ownership are not the same thing.",
               "Network and rapport. Build the relationships that open the doors that matter.",
               "A mindset built on action. Turn the skills you already have into real options."]),
    "ht": dict(
        ids=[6104364, 6104365, 6104366, 6104367, 6104368],
        guide="Music Pricing + Dream Buyer Worksheet", short="Worksheet",
        url=CF + "6b1bf5cd53b415.93630933_MBM-Music-Pricing-Dream-Buyer-Worksheet.pdf",
        book="High-Ticket Music Business Secrets", pb=SITE + "/high-ticket-paperback", e2_link="yt",
        guide_job="It shows you if your price fits the buyer you want.",
        problem=["{first_name}, you cut your own price before the buyer even asks.", "That is the real problem."],
        amplify=["A low price tells the buyer you aren't sure.", "So they aren't sure either.", "And you end up working more for people who value you less."],
        e3=dict(tease="what happens when you price like you're desperate", subject="If you keep pricing like you're desperate", preview="Buyers can feel it.",
                p=["{first_name}, if you keep pricing like you're desperate, buyers can feel it."],
                a=["They push for less.", "You say yes.", "And the next buyer pushes harder."],
                t=["When you know your sound, your buyer and your offer, you price on purpose.", "And the right buyer says yes without the haggle."]),
        fixes=["Get honest about the pattern that keeps repeating in your pricing.",
               "Commit to a signature sound and a lane people can recognize.",
               "Define the buyer you actually want instead of trying to sell everybody.",
               "Build a simple offer and price it on purpose.",
               "Then take real action toward your first ten buyers."]),
    "six": dict(
        ids=[6104378, 6104379, 6104380, 6104381, 6104382],
        guide="Home Studio Starter Checklist", short="Checklist",
        url=CF + "6b1bf5cd300404.64603884_MBM-100-Dollar-Home-Studio-Starter-Checklist.pdf",
        book="The Six-Figure Home Recording Blueprint", pb=SITE + "/six-figure-paperback", e2_link="yt",
        guide_job="It shows you what you can finish with what you already own.",
        problem=["{first_name}, you keep shopping for gear.", "Instead of finishing songs."],
        amplify=["New gear feels like a step forward.", "But the song is still not done.", "And next month there's another piece of gear to wait on."],
        e3=dict(tease="why you don't need a fancy studio to start", subject="You don't need a fancy studio to start", preview="Waiting on gear is still waiting.",
                p=["{first_name}, waiting for perfect gear is still just waiting.", "The song can't move until you do."],
                a=["Every month you wait, the idea gets older.", "Some of them never make it out."],
                t=["When you work with what you have, songs get finished.", "Finished songs are the only ones that can be heard."]),
        fixes=["A starter home-recording setup built around what matters, not gear envy.",
               "Low-cost tools, so software is never your excuse again.",
               "Pre-production habits that kill wasted sessions and half-finished ideas.",
               "Marketing foundations, so recording becomes a career, not another hobby."]),
    "ps": dict(
        ids=[6104431, 6104432, 6104433, 6104434, 6104435],
        guide="Producer Fundamentals Cheat Sheet", short="Cheat Sheet",
        url=CF + "6b1bf5cd50def8.43123093_MBM-Producer-Fundamentals-Cheat-Sheet.pdf",
        book="12 Producer Secrets", pb=SITE + "/producer-secrets-paperback", e2_link="yt",
        guide_job="It shows you why your song still sounds almost finished.",
        problem=["{first_name}, you can make something that sounds good.", "But you can't explain why it works."],
        amplify=["So you can't do it again on purpose.", "You copy the shape of a song you like.", "And when it doesn't work, you don't know why."],
        e3=dict(tease="why copying the shape of the music keeps you stuck", subject="Stop copying the shape of the music", preview="Know why it works.",
                p=["{first_name}, copying the shape of a song is not the same as knowing why it works."],
                a=["You can copy a beat forever and still feel stuck.", "Because the reason it worked is hidden from you."],
                t=["When you know what the notes are doing, you stop guessing.", "You make the choice on purpose, and you can do it again."]),
        fixes=["Music as organized sound. Notes, tone and scales become your alphabet.",
               "Intervals and scale degrees. Finally understand distance and movement in a song.",
               "Chords and progressions. Build real harmony, explained in plain language.",
               "How to train your ear in a way you can actually use, so the knowledge ends up in your songs."]),
}

STORY = {
    2: ["I know this one from the inside.", "I started in Atlanta with a beat machine, Dollar Tree tapes and no team.",
        "I spent years dropping songs into silence, with nobody showing me the next step."],
    3: ["In 2009, I was the first engineer assistant at King of Crunk Studios on Lil Jon's album Crunk Rock.",
        "Today I write the books and coach the people building music businesses."],
    5: ["I've written 15 books. Six of them are on the music business.",
        "The people who win with them don't read the most. They do one move, then the next."],
}


def emails(k):
    b = BOOKS[k]
    g, s, book = b["guide"], b["short"], b["book"]
    dl = ("", "Download your %s here" % s, b["url"])
    pbl = ("", "Get %s paperback" % book, b["pb"])
    out = {}
    ids = b["ids"]
    # 1. Deliver
    out[ids[0]] = dict(
        subject="Your %s is here" % g, preview="Open it today, not someday.",
        blocks=[
            ["{first_name}, here is your %s." % g, "You asked for it, so here it is."],
            [b["guide_job"]],
            ["Don't just save it and forget it.", "A guide on your phone fixes nothing.", "A guide you use today shows you the one thing to fix first."],
            ["That one fix is where everything starts."],
            [dl],
            SAVE,
            ["In my next email, I'll show you the problem most people try to solve from the wrong end."],
            ["Open your %s now and do page one tonight." % s],
            ["— Terrance"],
            ["P.S. Reply with 'got it' so I know it reached you."],
            ["P.P.S. Want the whole path, step by step? My minicourse walks you through it in 7 short modules.", ("", "See the course", COURSE)],
        ])
    # 2. Problem from the wrong end
    tail2 = [("", "Watch on the Music Biz Manifesto channel", YT)] if b["e2_link"] == "yt" else [dl]
    out[ids[1]] = dict(
        subject="The problem you keep trying to solve from the wrong end", preview="You keep fixing the wrong thing.",
        blocks=[
            b["problem"], b["amplify"], STORY[2],
            ["What I needed back then was not more effort.", "It was a plan that showed me the right thing to fix first."],
            ["That's why the %s exists." % s, "The goal is not more information.", "The goal is to show you the one part quietly costing you time."],
            [dl],
            ["In my next email, I'll show you %s." % b["e3"]["tease"]],
            ["Open your %s and answer page one honestly." % s],
            ["— Terrance"],
            ["P.S. Reply and tell me what you found. I read my replies."],
            ["P.P.S. Want to watch me break this down?" if b["e2_link"] == "yt" else "P.P.S. Lost the file? Use the same link above any time."] + (tail2 if b["e2_link"] == "yt" else []),
        ])
    # 3. Book angle
    e3 = b["e3"]
    out[ids[2]] = dict(
        subject=e3["subject"], preview=e3["preview"],
        blocks=[
            e3["p"], e3["a"], STORY[3], e3["t"],
            ["%s walks you straight to that decision." % book, "I'll mail the paperback right to your door."],
            ["In my next email, I'll show you exactly what's inside %s." % book],
            [pbl],
            ["— Terrance"],
            ["P.S. If that hit a nerve, good. A real pain point shows you exactly where the decision is."],
            ["P.P.S. Haven't opened your %s yet? Start there." % s, dl],
        ])
    # 4. What it fixes
    out[ids[3]] = dict(
        subject="What %s helps you fix" % book, preview="Here is exactly what is inside.",
        blocks=[
            ["{first_name}, you don't need another book on a shelf.", "You need the one that fixes what's in your way."],
            ["Here's what %s fixes:" % book],
            ["• " + f for f in b["fixes"]],
            ["Picture the next 30 days with that fixed.", "Fewer guesses. Clear next moves. Work that finally goes somewhere."],
            ["I'll mail the paperback right to your door."],
            ["In my next email, I'll tell you why information is not implementation."],
            [pbl],
            ["— Terrance"],
            ["P.S. Reply with any question about the book and I'll answer it."],
            ["P.P.S. Still working through your %s? Keep it open while you read." % s],
        ])
    # 5. Information is not implementation
    out[ids[4]] = dict(
        subject="Information is not implementation", preview="Reading is not doing.",
        blocks=[
            ["{first_name}, you can collect every checklist on the internet.", "And still end up exactly where you are right now."],
            ["That's the trap.", "Saving feels like doing.", "But nothing changes until you make one move."],
            STORY[5],
            ["So pick one move from your %s and do it this week." % s, "Then let %s show you the next one." % book],
            ["I'll mail the paperback right to your door."],
            [pbl],
            ["— Terrance"],
            ["P.S. When your problem is no longer what to do, but which call to make, that's when we should talk.", ("", "Book a Breakthrough Session", SESSION)],
            ["P.P.S. Reply with the one move you picked. I'll hold you to it."],
        ])
    return out


if __name__ == "__main__":
    import re, html as H
    allm = {}
    for k in BOOKS:
        for sid, e in emails(k).items():
            e["html"] = body(e["blocks"]).replace("{{HREF:", "").replace("}}", "")
            allm[sid] = e
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "book_emails.json")
    json.dump({str(k): dict(subject=v["subject"], preview=v["preview"], html=v["html"]) for k, v in allm.items()}, open(out, "w"), indent=1)
    bad = 0
    for sid, e in allm.items():
        t = H.unescape(re.sub(r"<[^>]+>", " ", e["html"]))
        w = len(t.split())
        hits = re.findall(r"\b(free|independent|indie|workshop|training|income|earn|\$\d)", t + " " + e["subject"], re.I)
        if hits:
            bad += 1
        print(sid, w, "words", hits or "")
    print(len(allm), "emails;", bad, "with flagged words")
