# Growth Diagnostic sequence, emails 2 to 10 (campaign 1205039), rewritten for winners.
# PASTOR, fourth-grade words, no prices, no "free", no "independent", ends on one response line.
# Links are {{HREF:/path}} placeholders; the save step swaps in each email's own existing link for that path.
import json, html, os

DIAG = "https://d1yei2z3i6k35z.cloudfront.net/8133091/6b1c4971e95897.33501065_MBM-Music-Biz-Manifesto-Growth-Diagnostic.pdf"
P = "<p dir='auto' extra-spacing='false' style='margin-top: 0px; margin-bottom: 0px; margin-left: 0px;'>"
S = "<span style='font-size: 15px;'>"
A = "<a href='{h}' target='_blank' rel='noopener noreferrer nofollow' style='color: rgb(17, 85, 204); text-decoration-line: underline;'>"
BLANK = P + "<br data-systemeio-trailing-break='true'></p>"


def esc(t):
    return html.escape(t, quote=False)


def line(x):
    # x is text, or (prefix, link text, path-or-url)
    if isinstance(x, str):
        return P + S + esc(x) + "</span></p>"
    pre, txt, target = x
    h = target if target.startswith("http") else "{{HREF:%s}}" % target
    head = (S + esc(pre) + "</span>") if pre else ""
    return P + head + A.format(h=h) + S + esc(txt) + "</span></a></p>"


def body(blocks):
    return BLANK.join("".join(line(x) for x in b) for b in blocks)


LIB = ("", "Get the Complete Library here", "/library")
OPEN_DIAG = ("", "Open your Growth Diagnostic", DIAG)

E = {}

E[6130454] = dict(
    subject="You might be fixing the wrong limit",
    preview="More posts won't fix a pricing problem.",
    blocks=[
        ["{first_name}, if you're reading this, you're already moving.", "People are buying. The work is getting out."],
        ["That's not the problem."],
        ["The problem is that growth hides your weak spot."],
        ["You buy new gear when the real limit is reach.", "You post more when the real limit is the offer.", "You chase streams when the real limit is who owns the work."],
        ["More effort on the wrong limit just costs you more."],
        ["I've written 15 books, six of them on the music business, and I coach 8-figure business owners.", "The ones who keep winning fix one limit at a time."],
        ["So today, do one thing.", "Open your Growth Diagnostic.", "Score all six areas.", "Find your lowest score."],
        ["That's your limit. Start there."],
        [("Open your Growth Diagnostic: ", "Get the PDF", DIAG)],
        ["Want to see which book fixes that limit?", ("", "See all six side by side here", "/series")],
        ["In my next email, I'll tell you about the worst studio I ever recorded in."],
        ["— Terrance"],
        ["P.S. You didn't get here by luck. Find the one limit on your growth today."],
        [("", "Open your Growth Diagnostic", DIAG)],
        ["P.P.S. Already know your limit? Get the book that fixes it."],
        [("", "See all six side by side here", "/series")],
    ])

E[6130462] = dict(
    subject="I made a demo with a Pringles can",
    preview="Your tools were never the limit.",
    blocks=[
        ["{first_name}, my first pop filter was a Pringles can.", "With a pair of my mother's pantyhose stretched over it.", "I trapped the sound with a VCR and a cardboard box."],
        ["It wasn't pretty.", "But I finished the song."],
        ["Here's what that taught me:", "The gear was never the limit.", "Finishing was."],
        ["It's the same when you're winning.", "New tools feel like growth.", "But when delivery slips, launches slip. And buyers notice."],
        ["Scored low on production? Start with the Home Studio Starter Checklist linked in your Growth Diagnostic.", "It shows you what you really need, and what you can skip."],
        ["Then go deeper with The Six-Figure Home Recording Blueprint.", "It shows you how to build a real studio with what you already have, and how to finish work people pay for."],
        [("", "Get the Six-Figure Home Recording Blueprint here", "/six-figure-paperback")],
        ["Use what you've got.", "Finish one thing this week."],
        ["In my next email: what happens when the preset disappears."],
        ["— Terrance"],
        ["P.S. Delivery is a limit you can fix this week."],
        [("", "Get the Six-Figure Home Recording Blueprint here", "/six-figure-paperback")],
        ["P.P.S. Want all six books at once?"],
        [LIB],
    ])

E[6239921] = dict(
    subject="What happens when the preset disappears?",
    preview="Do you know what the music is doing?",
    blocks=[
        ["{first_name}, a preset can make your beat sound better.", "It can't tell you why it works."],
        ["That's fine, until you need the next hit. On time. Again and again."],
        ["So here's a question.", "If every preset disappeared tonight, would you still know:"],
        ["What key you are in?", "Which chords go together?", "Why one note feels tense and the next one feels like home?"],
        ["Or would you be copying the shape of something somebody else made?"],
        ["I learned this the slow way.", "Tools change every year.", "Knowing why the music works goes with you everywhere. It's the edge nobody can copy."],
        ["That's what 12 Producer Secrets is about.", "Notes, chords, keys, scales and ear skills in plain words."],
        ["Scored low on craft? Start with the Producer Fundamentals Cheat Sheet linked in your Growth Diagnostic.", "When you're ready to go deeper, get the book."],
        [("", "Get 12 Producer Secrets here", "/producer-secrets-paperback")],
        ["In my next email: why good work still misses the right buyer."],
        ["— Terrance"],
        ["P.S. Know why the hits work, and you stop guessing on the next one."],
        [("", "Get 12 Producer Secrets here", "/producer-secrets-paperback")],
        ["P.P.S. Want all six books at once?"],
        [LIB],
    ])

E[6130467] = dict(
    subject="Your work is good. Is the right buyer hearing it?",
    preview="More reach isn't the answer. The right reach is.",
    blocks=[
        ["{first_name}, your work is good.", "People already pay for it."],
        ["So why isn't it reaching more of the right buyers?"],
        ["It's not the work.", "It's one of three things:"],
        ["You don't know exactly who the next release is for.", "You don't know the people who can open the next door.", "Your hook wasn't built for the buyer you want next."],
        ["Talent opens some doors.", "Not all of them.", "You need the right key for the right door."],
        ["That's what the Radio Ready Report hands you.", "Who your work is really for.", "How to build real relationships the right way.", "And the hook that makes them stop and listen."],
        [("", "Get the Radio Ready Report here", "/radio-ready-paperback")],
        ["Scored low on reach in your Growth Diagnostic? Start with the Radio Ready Scorecard linked there."],
        ["In my next email: one question that tells you if you're marketing or just posting."],
        ["— Terrance"],
        ["P.S. My course has a whole module on getting your song on the radio."],
        [("", "See the course", "/get-heard-and-paid-course")],
        ["P.P.S. The right reach starts with the right key."],
        [("", "Get the Radio Ready Report here", "/radio-ready-paperback")],
    ])

E[6130471] = dict(
    subject="Posting is not marketing",
    preview="What is the post supposed to sell?",
    blocks=[
        ["{first_name}, quick question.", "Your last post.", "What was it supposed to sell?"],
        ["If you can't answer that, you're not marketing.", "You're just posting."],
        ["And when you're growing, that costs more than time.", "It costs you the buyers who were ready."],
        ["Marketing is simple.", "It's just not easy."],
        ["Name the problem your buyer has.", "Show them what it costs to stay stuck.", "Show them how you help.", "Then make one clear offer."],
        ["The Mega Manual on Music Marketing walks you through all four.", "It even hands you 15 real sales letters to copy from."],
        [("", "Get the Mega Manual here", "/mega-manual-paperback")],
        ["Scored low on marketing? Start with the Music Marketing Quick Plan linked in your Growth Diagnostic."],
        ["In my next email: the price you dropped before anybody asked."],
        ["— Terrance"],
        ["P.S. One message. One offer. One next step."],
        [("", "Get the Mega Manual here", "/mega-manual-paperback")],
        ["P.P.S. Want all six books at once?"],
        [LIB],
    ])

E[6130473] = dict(
    subject="Stop selling yourself short",
    preview="Your work grew. Did your price?",
    blocks=[
        ["{first_name}, have you ever dropped your price before anybody even asked?", "I have.", "Even winners do it."],
        ["Here's the problem.", "Your work got better. Your buyers changed. Your price didn't."],
        ["If you don't know what your work is worth, the market decides for you.", "And the market always picks the lowest number."],
        ["The fix is not to charge more and hope.", "The fix is simple:"],
        ["Build a sound people know you for.", "Know exactly who your best buyer is.", "Set a price you can say out loud without flinching.", "Then deliver the work that makes that price make sense."],
        ["Scored low on pricing? Start with the Music Pricing + Dream Buyer Worksheet linked in your Growth Diagnostic."],
        ["Then go deeper with High-Ticket Music Biz Secrets.", "It even comes with a 30-day action plan."],
        [("", "Get High-Ticket Music Biz Secrets here", "/high-ticket-paperback")],
        ["In my next email: three questions about who owns your work."],
        ["— Terrance"],
        ["P.S. A price you can stand behind starts with knowing your buyer."],
        [("", "Get High-Ticket Music Biz Secrets here", "/high-ticket-paperback")],
        ["P.P.S. Want all six books at once?"],
        [LIB],
    ])

E[6130474] = dict(
    subject="Who owns your music?",
    preview="Fame and ownership are not the same thing.",
    blocks=[
        ["{first_name}, can you answer these three questions right now?"],
        ["Who owns your master recordings?", "Who controls your publishing?", "If social media shut down tomorrow, could you still reach your buyers?"],
        ["If you paused on even one, you're building on someone else's land.", "And the more you grow, the more you have to lose."],
        ["A lot of people chase fame and end up owning nothing.", "I want the opposite for you."],
        ["Own the work.", "Understand the business.", "Build something nobody can take from you."],
        ["That's what Surviving the Music Business is for."],
        [("", "Get Surviving the Music Business here", "/surviving-paperback")],
        ["Scored low on ownership? Start with the Ownership Audit linked in your Growth Diagnostic.", "It shows you exactly where you stand right now."],
        ["In my next email: how all six limits fit together."],
        ["— Terrance"],
        ["P.S. Protect the asset before you build on it."],
        [("", "Get Surviving the Music Business here", "/surviving-paperback")],
        ["P.P.S. Want all six books at once?"],
        [LIB],
    ])

E[6130475] = dict(
    subject="All six books in one place",
    preview="They work best together.",
    blocks=[
        ["{first_name}, in my last few emails I showed you six limits that hold a music business back."],
        ["Buying tools when delivery is the limit.", "Not knowing why the hits work.", "Great work the right buyers never hear.", "Posting when you should be marketing.", "A price set for last year's buyer.", "Not owning what you make."],
        ["Each limit has a book that fixes it.", "Bought one at a time, all six adds up fast."],
        ["So I put the whole set in one place.", "The Complete Digital Library hands you all six for one small one-time payment."],
        [LIB],
        ["Then read them in order.", "Make it. Get it heard. Then own it and get paid.", "The full order is laid out for you on the page."],
        ["Want to see every book, guide and course on one page?", ("", "See everything in one place", "/series")],
        ["In my next email, I'll tell you how we can fix your one limit together."],
        ["— Terrance"],
        ["P.S. Fix one limit at a time, with all six books on hand."],
        [LIB],
        ["P.P.S. Not sure which limit is yours? Score all six areas first."],
        [OPEN_DIAG],
    ])

E[6130481] = dict(
    subject="If I looked at your business today, what would I fix first?",
    preview="One call. One written plan for your next 30 days.",
    blocks=[
        ["{first_name}, you've had your Growth Diagnostic for two weeks now.", "By now you know your limit."],
        ["Knowing the limit and fixing it are two different things.", "So let's fix it together."],
        ["Your work.", "Your reach.", "Your offers.", "Your pricing.", "Your next move."],
        ["That's what a Breakthrough Session is for.", "It's one 60-minute call with me, by phone or video.", "Before we talk, you answer 12 short questions, so I come ready for you."],
        ["On the call, I look for the one thing slowing your growth.", "What to stop doing.", "What to build next.", "Where your next sales can come from."],
        ["Then within 48 hours, you get a written 30-day plan built around your business, your faith and your real life.", "You also get Surviving the Music Business, the e-book and the audiobook."],
        [("", "Book your Breakthrough Session here", "/breakthrough-page")],
        ["Not ready for a call yet?", "That's okay.", "Take my course and keep building at your own pace.", ("", "See the course", "/get-heard-and-paid-course")],
        ["And everything else I've built for you is here.", ("", "See it all in one place", "/series")],
        ["The businesses that keep winning fix one limit at a time.", "The next move is yours."],
        ["— Terrance"],
        ["P.S. One call. One written plan for your next 30 days."],
        [("", "Book your Breakthrough Session here", "/breakthrough-page")],
        ["P.P.S. Want to keep building on your own first? Start with the course."],
        [("", "See the course", "/get-heard-and-paid-course")],
    ])

out = {}
for k, v in E.items():
    out[str(k)] = {"subject": v["subject"], "preview": v["preview"], "body": body(v["blocks"])}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(out, open(os.path.join(here, "kit_emails.json"), "w"), ensure_ascii=False, indent=1)

# checks
import re
bad = re.compile(r"\b(free|independent|indie|starter kit|kit|workshop|training|subscribe|\$\d)", re.I)
for k, v in out.items():
    txt = re.sub(r"<[^>]+>", " ", v["body"]) + " " + v["subject"] + " " + v["preview"]
    hits = bad.findall(html.unescape(txt))
    lines_ = [l for l in re.split(r"</p>", v["body"]) if l.strip()]
    last = html.unescape(re.sub(r"<[^>]+>", "", lines_[-1])).strip()
    print(k, len(v["body"]), "subj", len(v["subject"]), "| bad:", hits, "| last line:", last, "| quotes:", v["body"].count('"'))
