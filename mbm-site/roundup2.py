"""Add Round 2 (paying fans) to the round 1 roundup page, same blog post.

Input: the live round 1 RawHtml block and its JSON-LD (copied from the live page).
Output: out/roundup/roundup-block.html and out/roundup/header-jsonld.html
"""
import json, re, html, sys, pathlib

SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/uploads/Code/mbm-site/roundup1-block.html')
JS = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '/mnt/user-data/uploads/Code/mbm-site/roundup1-jsonld.json')
OUT = pathlib.Path(__file__).parent / 'out' / 'roundup'
OUT.mkdir(parents=True, exist_ok=True)

PAGE = 'https://www.musicbizmanifesto.com/blogs/what-got-your-music-heard'
DIAG = 'https://www.musicbizmanifesto.com/#mbx-optin'

# Part 2 contributors: answers word for word from the Roundup Tracker (Round 2 contacts, col L).
# Only fixes: Emily "event out" -> "even out" and her stray closing quote; Markivus's outer quote marks.
P2 = [
    dict(slug='emily-white', name='Emily White', theme='a direct line to fans',
         cred='CEO, Impact Data & Events; Partner, Collective Entertainment; author and host of How to Build a Sustainable Music Career and Collect All Revenue Streams',
         site=('Website', 'https://www.collectiveentinc.com/emily-white', 'collectiveentinc.com/emily-white'),
         short="collect fans' contact information, then sell music and pre-orders through your own website, Subvert and Bandcamp.",
         answer=["What turns listeners into paying fans is creating great art, giving fans the opportunity to share their contact information with artists directly, and then offering artists' music to fans via their website, Subvert, and Bandcamp. Collecting this direct to fan contact info will also allow artists to run pre-orders through their website and Bandcamp to monetize music before it's even out. Fans want to support artists in the best way possible, but they don't know how unless you tell them. By offering pre-orders and music through the aforementioned platforms, artists are then giving fans the opportunity to give them dollars, tens of dollars, hopefully hundreds or thousands of dollars in addition to direct ticket sales, merch, and future releases."]),
    dict(slug='dave-lenahan', name='Dave Lenahan', theme='play live and stay to meet them',
         cred='Singer-songwriter and host, Songwriter Connection podcast',
         site=('Website', 'https://www.thedaveconnection.com/', 'thedaveconnection.com'),
         short='play the song live, then stay after the show to meet the people who came.',
         answer=["Play the song live, in person, and stick around to meet the people who came to hear it. A stream ends when the song does \u2014 a conversation after a show turns a listener into someone who'll buy the next record, come back next time, and bring a friend."]),
    dict(slug='markivus-nious', name='Markivus Nious (Furyus)', theme='a relationship beyond the music',
         cred='Founder, Nious Media | Recording Artist, Producer & Media Executive',
         site=('Website', 'https://niousmedia.com', 'niousmedia.com'),
         short='build a relationship beyond the music, so fans have something to belong to.',
         answer=["Build a relationship with your audience beyond the music. When people connect with your story, understand your purpose and feel like they're part of your journey, supporting you becomes more than a transaction. Give them something meaningful to belong to, rather than simply something to purchase."]),
    dict(slug='tim-ristow', name='Tim Ristow', theme='a buy link where they find the song',
         cred='Host of Tim Talks Christian Rock on Creative Christians',
         site=('YouTube', 'https://www.youtube.com/@timristow', 'youtube.com/@timristow'),
         short='tell the story behind the song and put a buy link right where people find it.',
         answer=["My one move would be to invite listeners to buy the record right where they discover the song. When an artist tells me why they wrote a song, what they were wrestling with, or how their faith shaped the record, I'm more curious to hear the whole album. If I hear that story on YouTube and there's a direct purchase link in the description, I have an easy way to pick up the CD or vinyl and support the artist while the music is still on my mind."]),
    dict(slug='ryan-chavez', name='Ryan \u201cBounce Ball Boogie\u201d Chavez', theme='community building',
         cred='Underground Nation Podcast', site=None,
         short='build community, then give fans a clear way to support you.',
         answer=["Community building. Give listeners a reason to feel connected to you beyond the music, then give them a clear way to support. Whether that's merch, tickets, or a membership. People support what they feel part of."]),
    dict(slug='travis-marc', name='Travis Marc', theme='an emotional vibe',
         cred='Host, The Musicians Mentor podcast',
         site=('Website', 'https://www.musicians-mentor.com', 'musicians-mentor.com'),
         short='create an emotional or nostalgic vibe that listeners attach to.',
         answer=["Creating an emotional or nostalgic type vibe with your music can engage a listener and want them to directly, or indirectly attach themselves with your artistry. Long term this by default turns them into die hard 'fans' who will pay for your music or merchandise as they will feel more connected to what it is you do."]),
    dict(slug='saskhia-menendez', name='Saskhia Menendez', theme='a genuine relationship',
         cred='Host, Music Industry Insights Worldwide podcast',
         site=('Show', 'https://musicindustryinsightsworldwide.buzzsprout.com/', 'Music Industry Insights Worldwide'),
         short='build a genuine relationship through honest communication, so listeners feel valued.',
         answer=["The one move is to build a genuine relationship with your listeners, rather than treating them as numbers or streams. Give people a reason to feel part of your journey through honest communication, meaningful engagement and making them feel valued. When listeners feel connected to the person and story behind the music, they are much more likely to become paying fans who actively support your work."]),
]

e = html.escape


def part2_html():
    out = []
    out.append('<section id="part-2">')
    out.append("<h2>Part 2: What turns listeners into paying fans?</h2>")
    out.append("<p>People play your music. They like it. They tell you it's good.</p>")
    out.append("<p>Then you put something up for sale, and it goes quiet.</p>")
    out.append("<p>You did it the way everybody told you to. Post more. Get more streams. Wait for the numbers. But a stream is not a sale, and a listener is not yet a fan who buys.</p>")
    out.append("<p>So I went to people who make music, work in the business or host music shows, and I asked one more question:</p>")
    out.append('<p class="q">What\'s the ONE move that turns listeners into paying fans?</p>')
    out.append("<p>Seven people answered. Here is what they said, in their own words.</p>")
    out.append('<div class="sa">')
    out.append('<h3 style="margin-top:0">Short answer: the one move that turns listeners into paying fans</h3>')
    out.append('<ul>')
    for p in P2:
        out.append(f'<li><strong>{e(p["name"])}:</strong> {e(p["short"])}</li>')
    out.append('</ul>')
    out.append('</div>')
    links = ' \u00b7 '.join(f'<a href="#{p["slug"]}">{e(p["name"])}</a>' for p in P2)
    out.append(f'<p class="toc"><strong>Jump to:</strong> {links} \u00b7 <a href="#what-we-learned-part-2">What we learned</a></p>')
    out.append('</section>')
    out.append('')
    for p in P2:
        out.append(f'<section id="{p["slug"]}">')
        out.append(f'<h2>{e(p["name"])}: {e(p["theme"])}</h2>')
        site = ''
        cite = ''
        if p['site']:
            lab, url, txt = p['site']
            site = f'<p class="site">{lab}: <a href="{url}" rel="noopener">{e(txt)}</a></p>'
            cite = f' cite="{url}"'
        out.append(f'<div class="who"><div><p class="cred">{e(p["cred"])}</p>{site}</div></div>')
        out.append(f'<blockquote{cite}>')
        for para in p['answer']:
            out.append(f'<p>{e(para)}</p>')
        out.append('</blockquote>')
        if p['slug'] in CARDS:
            url, h, words = CARDS[p['slug']]
            who = p['name'].split(' (')[0].replace('\u201cBounce Ball Boogie\u201d ', '')
            out.append(f'<figure class="card p2"><img src="{url}" width="1080" height="{h}" loading="lazy" alt="{e(who)}\u2019s answer card: {e(words)}"></figure>')
        out.append('</section>')
        out.append('')
    out.append('<section id="what-we-learned-part-2">')
    out.append('<h2>What we learned in part 2</h2>')
    out.append('<p>Seven people, seven different jobs in music.<br>Not one of them said "get more streams and wait."<br>Here\'s what kept showing up.</p>')
    out.append('<ol>')
    out.append('<li><strong>Connection comes before the sale.</strong> Five of the seven said it: Dave, Markivus, Ryan, Travis and Saskhia. People pay when they feel close to you, not only when they like the song.</li>')
    out.append("<li><strong>Tell them exactly how to support you.</strong> Emily says fans don't know how unless you tell them. Ryan says to give them a clear way. Tim wants the link right there in the description. If a fan has to go looking, you can lose the sale.</li>")
    out.append('<li><strong>Tell the story behind the song.</strong> Tim, Markivus and Saskhia all pointed to it. The reason you wrote the song is what makes people want the rest of the record.</li>')
    out.append('<li><strong>Go past the stream.</strong> Emily collects contact information. Dave stays after the show and talks to people. Both reach the fan directly instead of waiting on an app.</li>')
    out.append('</ol>')
    out.append('<p><strong>Do this today:</strong> pick your strongest song. Write three sentences about why you made it. Put one link to buy under it.</p>')
    out.append('</section>')
    return '\n'.join(out) + '\n'


# Part 2 answer cards (same design as round 1, blue ring), rendered on his Mac by roundup2cards/render.js,
# uploaded to systeme Files Dec 18. (url, height, alt words)
CF = 'https://d1yei2z3i6k35z.cloudfront.net/8133091/'
CARDS = {
    'emily-white': (CF + '6b2517226be6a9.25559811_roundup-emily-white.jpg', 1506, 'fans want to support artists'),
    'dave-lenahan': (CF + '6b251716b93a15.25605488_roundup-dave-lenahan.jpg', 1350, 'play the song live, in person'),
    'markivus-nious': (CF + '6b2517251ae8f8.49708628_roundup-markivus-nious.jpg', 1350, 'build a relationship with your audience beyond the music'),
    'tim-ristow': (CF + '6b251727b0eee5.76805313_roundup-tim-ristow.jpg', 1350, 'invite listeners to buy the record'),
    'ryan-chavez': (CF + '6b251729dd7e43.37740451_roundup-ryan-chavez.jpg', 1350, 'community building'),
    'travis-marc': (CF + '6b25172c99a309.76740347_roundup-travis-marc.jpg', 1350, 'creating an emotional or nostalgic type vibe'),
    'saskhia-menendez': (CF + '6b25172f2bd998.21111274_roundup-saskhia-menendez.jpg', 1420, 'build a genuine relationship with your listeners'),
}

def must_replace(s, old, new, count=1):
    n = s.count(old)
    if n != count:
        raise SystemExit(f'expected {count} of {old[:60]!r}, found {n}')
    return s.replace(old, new)


def build_block():
    s = SRC.read_text(encoding='utf-8')
    # 1. Jump-to line at the top: add Part 2.
    s = must_replace(s, '<a href="#what-we-learned">What we learned</a> \u00b7 <a href="#faq">FAQ</a></p>',
                     '<a href="#what-we-learned">What we learned</a> \u00b7 <a href="#part-2">Part 2: paying fans</a> \u00b7 <a href="#faq">FAQ</a></p>')
    # 2. Part 2 goes after round 1's "What we learned", before the FAQ.
    s = must_replace(s, '<section id="faq">', part2_html() + '\n<section id="faq">')
    # 3. FAQ: who is featured + one new question.
    who2 = ('<p>Part 2 features Emily White (CEO, Impact Data &amp; Events; Partner, Collective Entertainment), '
            'Dave Lenahan (singer-songwriter and host, Songwriter Connection podcast), Markivus Nious (Furyus) (Founder, Nious Media), '
            'Tim Ristow (host of Tim Talks Christian Rock on Creative Christians), Ryan \u201cBounce Ball Boogie\u201d Chavez (Underground Nation Podcast), '
            'Travis Marc (host, The Musicians Mentor podcast) and Saskhia Menendez (host, Music Industry Insights Worldwide podcast).</p>\n')
    s = must_replace(s, '<h3>Can I be featured in this roundup?</h3>',
                     who2 + '<h3>What turns listeners into paying fans?</h3>\n<p>' + FAQ_PAID_HTML + '</p>\n<h3>Can I be featured in this roundup?</h3>')
    # 4. The ending: the course it pointed to is no longer the offer; end on the Growth Diagnostic.
    i = s.index('<h2>Your next step</h2>')
    j = s.index('</article>')
    ending = (
        '<h2>Your next step</h2>\n'
        '<p>Every one of these answers points at the same thing.<br>Getting heard and getting paid is a system, not luck.</p>\n'
        "<p>That's exactly what I wrote <em>The Radio Ready Report</em> to hand you, step by step.</p>\n"
        '<p><a class="btn" href="https://www.musicbizmanifesto.com/radio-ready-paperback?utm_source=blog&amp;utm_medium=post&amp;utm_campaign=roundup">Get The Radio Ready Report in paperback</a></p>\n'
        "<p>You just read thirteen answers. You don't need all thirteen at once. You need to know which one your music needs first.</p>\n"
        '<p>The Growth Diagnostic looks at six areas: reach, marketing, ownership, pricing, production and craft.</p>\n'
        f'<p><a class="btn" href="{DIAG}">Get the Growth Diagnostic</a></p>\n'
        '<p>Terrance Wilburn<br>Author, The Music Biz Manifesto</p>\n'
        '<p><strong>P.S.</strong> Listeners hear you when you go where they already are. They pay you when they feel connected to you and know exactly what to buy. '
        f'Start with one song, one story and one link. Then find out which move your music needs first: <a href="{DIAG}">get the Growth Diagnostic</a>.</p>\n'
    )
    s = s[:i] + ending + s[j:]
    for bad in ['independent-artist-course', 'free course', 'Start the free']:
        if bad in s:
            raise SystemExit('left over: ' + bad)
    return s


FAQ_PAID = ("The seven people in part 2 of this roundup point to the same few moves: build a real relationship beyond the music, "
            "tell the story behind the song, and give fans one clear way to buy, such as pre-orders, merch, tickets, a membership "
            "or a purchase link right where they find the song. Collecting fans' contact information and meeting them in person "
            "after shows also turns listeners into buyers.")
FAQ_PAID_HTML = html.escape(FAQ_PAID)


def build_jsonld():
    d = json.loads(JS.read_text(encoding='utf-8'))
    g = {x['@type']: x for x in d['@graph']}
    art = g['Article']
    art['dateModified'] = '2026-12-18'
    for p in P2:
        art['mentions'].append({'@id': f'{PAGE}#{p["slug"]}-person'})
    il = g['ItemList']
    pos = len(il['itemListElement'])
    for p in P2:
        pos += 1
        person = {'@type': 'Person', '@id': f'{PAGE}#{p["slug"]}-person', 'name': p['name'], 'description': p['cred']}
        if p['site']:
            person['url'] = p['site'][1]
        il['itemListElement'].append({'@type': 'ListItem', 'position': pos, 'url': f'{PAGE}#{p["slug"]}', 'item': person})
    if 'numberOfItems' in il:
        il['numberOfItems'] = pos
    faq = g['FAQPage']['mainEntity']
    for q in faq:
        if q['name'] == 'Who is featured in this roundup?':
            q['acceptedAnswer']['text'] += (' Part 2 features Emily White (CEO, Impact Data & Events; Partner, Collective Entertainment), '
                                            'Dave Lenahan (singer-songwriter and host, Songwriter Connection podcast), Markivus Nious (Furyus) (Founder, Nious Media), '
                                            'Tim Ristow (host of Tim Talks Christian Rock on Creative Christians), Ryan \u201cBounce Ball Boogie\u201d Chavez (Underground Nation Podcast), '
                                            'Travis Marc (host, The Musicians Mentor podcast) and Saskhia Menendez (host, Music Industry Insights Worldwide podcast).')
    idx = [q['name'] for q in faq].index('Can I be featured in this roundup?')
    faq.insert(idx, {'@type': 'Question', 'name': 'What turns listeners into paying fans?',
                     'acceptedAnswer': {'@type': 'Answer', 'text': FAQ_PAID}})
    return '<script type="application/ld+json">\n' + json.dumps(d, indent=1, ensure_ascii=False) + '\n</script>'


if __name__ == '__main__':
    block = build_block()
    (OUT / 'roundup-block.html').write_text(block, encoding='utf-8')
    (OUT / 'header-jsonld.html').write_text(build_jsonld(), encoding='utf-8')
    text = re.sub(r'<[^>]+>', ' ', block)
    p2 = text[text.index('Part 2: What turns'):]
    for w in ['free', 'Free', 'independent', 'Independent', 'indie']:
        print(w, 'in part 2/ending:', len(re.findall(r'\b' + w + r'\b', p2)))
    print('block bytes', len(block))
