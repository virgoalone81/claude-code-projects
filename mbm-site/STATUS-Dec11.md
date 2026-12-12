# MBM site brand and guides: status (Dec 11, 2026)

This follows claude/MBM-Scored-Guides-Status.md. The Starter Kit row there (52237552) is replaced by 52239585 below.

## Update Dec 11, 9:20 AM ET

### Deletes done (his "My yes", 8:31 AM ET)
- 23 old guide files deleted. 6 can't be deleted: 49282358 (Radio Ready Scorecard), 49510880 (Producer Cheat Sheet), 49510882 (Marketing Quick Plan), 49510883 (Starter Kit), 49510885 (Independent Artist Ownership Audit), 49510886 (Studio Checklist). systeme says "attached to an email": they sit on the already-sent copies of the 6 old guide emails. No live email, page or newsletter uses them (all 225 campaign emails and all newsletters checked). Recipients of those sends: Robert, Vince, Shavonne, Orgest, Kiana, his two Gmail addresses, and 8 contacts no longer in the list.
- Review-copy leftovers deleted: 20 SURV-RC codes, product 3514974, course 721958.

### Starter Kit fixed (8:50 AM ET)
- The kit's guide table said "Independent Artist Ownership Audit"; now "Ownership Audit". New file 52239585: https://d1yei2z3i6k35z.cloudfront.net/8133091/6b1bff643ac323.62217825_MBM-Music-Biz-Manifesto-Starter-Kit.pdf
- Swapped into emails 6130416 and 6130454 and page 45236595 (each checked: new link in, old link out, length exact). Old kit file 52237552 deleted.
- Guide-name fixes: automation email 13446377 and Top Dog email 6312893 now say "The 7 Biggest Mistakes Before a Release".

### Mac workspace
- His Claude workspace disk was full (94 MB left). On his word ("delete the old Claude workspace if it has stuff we already uploaded"), the 21 NotebookLM episode work folders (~/rw/nlm/ep01 to ep21, 2 GB; all 21 videos are done and scheduled) were deleted. 2.1 GB free now.
- Installed: Playwright 1.49.1 in Code/mbm-guides; fonts Montserrat and Inter in ~/.local/share/fonts. The full Chromium needs system libraries the workspace can't install (no sudo), so PDF renders on the Mac use Remotion's Chrome headless shell (path in Code/mbm-guides/render-check.js). Tested: renders a PDF.

### Home page rebuilt (9:14 AM ET), page 45214402
- His words: "wtf is going on - on the home page", "take a look at how virgo81.com looks and create a same high quality brand for MBM", "With transitions.", "Use GitHub".
- Removed the leftover $247 countdown strip and the old navy/purple design ("free", "independent artists", "Musicoach").
- New design at virgo81.com's level, MBM's own marks: obsidian, brushed gold, Montserrat headlines, Inter body, Cormorant Garamond italic accents, MBM seal (gold ring text around the MBM monogram), fixed header with "Get the kit", starfield hero, Starter Kit cover, proof strip (15 books, 6 MBM books, 2009 Crunk Rock sessions, 2023 Full Sail valedictorian), marquee of the book lines, PASTOR sections, six guide cards with covers, 30-day manifesto, Serita quote, about, the "Made in a closet" video block kept word for word, offer list, reading guarantee, P.S.
- Transitions: fade-up reveals on scroll, gold shine on accent words, slow seal spin, floating cover, marquee, card lift, button shine; all off for people who turn off motion.
- Headline kept (his rule on working headlines): "Stop waiting on the music industry to save you."
- Form untouched (it's master block 369389, same fields, same tags, same next step); restyled only by the page's CSS.
- SEO title now "Music Biz Manifesto Starter Kit by Terrance Wilburn"; new description without "free".
- Backup of the old page content: Chrome localStorage on systeme.io, key __mbm_home_backup_2026_12_11.
- Source on GitHub: virgoalone81/claude-code-projects, branch mbm-site-brand, folder mbm-site (brand.py, home.py, out/home-a.html, out/home-b.html). The page blocks are fetched from that commit when saved.
- Waiting: block A v3 (video block restyle + spacing, commit 8b6466f) to be saved when Chrome answers again.

### Next
- The 14 guide opt-in pages in the same design: /surviving, /surviving-free-guide, /six-figure, /six-figure-free-guide, /12producersecrets, /producer-secrets-free-guide, /music-marketing, /mega-manual-free-guide, /radio-ready, /radio-ready-free-guide, /high-ticket, /high-ticket-free-guide, /master-starter-kit, /release-mistakes.
- Home page header code (schema) still says "free" and "independent".
- 19 campaign emails still use "independent artist(s)" in general copy (course names and levels included); his rule says none anywhere.

## Update Dec 11, 10:30 AM ET

### MBM is now a growth advisory and strategy firm (his words, 9:55 to 10:13 AM ET)
- "MBM • is now an Advisory and Strategy Firm (e.g., Music business Growth Advisory)". Offers: high-ticket self-paced courses, templates/SOPs, paid newsletters, group coaching. His rule: say "coaching" or "group coaching", never "workshop" or "training".
- Home page: "We are for winners... I help winners win, not losers to learn how to win. Don't mention anything old."
- His pick for the one action on the home page: "Get the Growth Diagnostic" (the Starter Kit, renamed for winners).
- "That video is fine for the minicourse, not the main page": the "Made in a closet" video comes off the home page.
- Prices: none set or suggested by me. The four formats and price ranges in his pasted doc are his to set.

### Built and checked (not live yet: needs one systeme sign-in)
- Home page rewrite, GitHub commit 0ee5231 (branch mbm-site-brand, mbm-site/out/home-a.html and home-b.html). Headline "Growth strategy for the ones already winning." One action: the Growth Diagnostic. Sections: proof strip (15 books, 6 Manifesto books, 8-figure owners coached, 2023 Full Sail valedictorian), the cost of winning, six areas, how we work (Executive Briefing, operating systems, implementation systems, group coaching), who leads the firm, the offer, P.S. No video, no "free", no "independent", no old story. Button label set from the page CSS to "Send me the Growth Diagnostic" (the form is master block 369389 and stays untouched). Checked on his Mac at phone and desktop size.
- Growth Diagnostic PDF (10 pages) on his Mac: Code/mbm-guides/final/MBM-Music-Biz-Manifesto-Growth-Diagnostic.pdf, cover Code/mbm-guides/covers/MBM-cover-growth-diagnostic.jpg. Six areas: Reach, Marketing, Ownership, Pricing, Production, Craft. Scanned: no "free", "independent", "Starter Kit", "workshop" or "training". All 7 links answer 200.
- Terms and privacy update for the advisory firm, B2B purchases (company card, invoice/PO with ACH, wire or company check), single-seat and Team License, paid newsletters, group coaching, "frameworks, not advice" and IP ownership by VIRGO 81 LLC: mbm-site/legal/legal_patch.json. Have a Florida attorney review it.

### Waiting on the sign-in, in this order
1. Upload the Diagnostic PDF and cover; point the home cover at it.
2. Save home blocks A and B, remove the video block, set SEO title "Music Biz Manifesto | Music Business Growth Advisory".
3. Swap the PDF link and rename "Starter Kit" in email 6130416 (and the other kit emails in campaign 1205039) and page 45236595; then delete old kit file 52239585.
4. Apply the terms (45067325) and privacy (45067351) patch.
5. Check live at phone and desktop size and log each change in the Change Log.

## Update Dec 11, 2:30 PM ET: all live
- Done through your own Chrome (already signed in to systeme), no sign-in card needed.
- Home page 45214402 live (commit 88d490b). Opt-in button reads "Send me the Growth Diagnostic". Page schema now describes the advisory firm; the old free-course item is gone. Lesson: a script that changed the button before the page's own code finished drawing broke the reveal animations (sections stayed blank). Fixed: the button words now change only 3 seconds after full load, and the reveal code watches redrawn blocks. Checked live: all 32 sections show, no page errors.
- Growth Diagnostic PDF 52252718 and cover 52252717 uploaded. Old kit file 52239585 deleted.
- Thank-you page /ty (45236595) renamed and re-linked; "free", "independent artists", "Subscribe" and "Musicoach" removed. Still the old navy design: rebuild on brand is next.
- Kit campaign 1205039: email 1 rewritten for the Diagnostic; emails 2 to 10 renamed. Emails 2 to 10 are still written for artists starting out (gear, Pringles can, "most artists I talk to"): a full winners rewrite is next.
- Terms and privacy patch applied and checked live. Terms still carry old course wording ("free", "independent", "MUSICOACH" footer).
- The account email footer says "TERRANCE WILBURN - MUSICOACH | Made Special for Independent creators!" on every email. It's an account-wide setting.
- Change Log rows 496 to 498.

## Update Dec 11, 3:00 PM ET
- Email footer (musicbizmanifesto.com sender) first line is now "Terrance Wilburn | Music Biz Manifesto". The virgo81.com footer is a separate setting and stays blank. Change Log row 499.
- Kit emails 2 to 10 rewritten for winners from mbm-site/emails/kit_emails.py (commit 034b3fe). Saved through the step editor, each checked: body, subject and preview exactly as written, active, timing unchanged. All 11 links open. Change Log row 500.
- Next: thank-you page /ty rebuild on brand (still the old navy design); terms language pass (old course wording, "MUSICOACH" footer line); the 14 guide opt-in pages.

## Update Dec 11, 4:00 PM ET: book pages live (his 3:14 PM order)
- Funnel and step names fixed: 67 steps, 5 funnels; "-tocs" steps now named for what they sell (Minicourse upsell / Planner downsell). Paths unchanged. Change Log row 501.
- All 13 book pages rebuilt in the trashmantocashman.com/get3 style with transitions (source mbm-site/books.py, commit 50eeea0):
  - E-book sales pages: /radio-ready-book (44554317), /music-marketing-book (45004867), /survive-music-business-book (45016149), /high-ticket-music-book (45023703), /home-recording-blueprint-book (45025375), /producer-secrets-book (45025424). Old navy blocks, native buttons and the old exit box ("Attention Independent artists... FREE PDF") removed; one new block; every button goes to the same checkout step as before; new "Before you go" box (desktop exit) points to the book's guide.
  - Paperback order pages: /radio-ready-paperback (45245531), /radio-ready-paperback-b (45289373), /mega-manual-paperback (45773370), /surviving-paperback (45773358), /high-ticket-paperback (45747299), /six-figure-paperback (45773377), /producer-secrets-paperback (45773383). systeme order form kept and restyled; terms text is a 150 px scroll box (the agreement element is an inline SPAN, so it needed display:block); order bump cream and gold, "Add the e-book + audiobook of <book> for $40" (the $40 was already the bump price on every page).
  - Checked live on phone and desktop: all sections show, no sideways scroll, no banned words, 20 links all 200. Paperback pages show React #418/#423 notices that were there before any change.
  - Backups: Chrome localStorage on systeme.io, keys __mbm_eb_backup_<page> and __mbm_book_backup_<page>. The 5 e-book backups (all but radio) hold the original pages. The radio e-book page and the 7 paperback pages were saved more than once, so their backups hold an earlier new version, not the old design. The apply scripts now keep the first backup and never overwrite it.
  - Change Log row 502.
- Open: delete /mag, /free, /card in the Radio Ready funnel? They forward to /radio-ready-paperback and are printed in his books, postcards and magazine ads (see claude/Link-Check-Dec11.md). Waiting on his answer.
- Next: /ty and the book thank-you, upsell and downsell pages; the 14 guide opt-in pages and their thank-you pages; then the rest of MBM; link and email check on every page.

## Update Dec 11, 9:00 PM ET
- Webinar timer pages (systeme's own countdown screen before a session) now have a headline + gold timer style, through each room page's footer code: MBM /masterclass-live (46111643) and VIRGO 81 /ai-training-watch (47476453, his OK 7:06 PM). Source mbm-site/timer_pages.py. Change Log 504. The earlier headline block put inside the MBM room page was taken back out (room restored exactly).
- All 14 guide opt-in pages rebuilt on the Kennedy "Business To Business" landing page template (Magnetic Marketing Toolkit.zip, 06 Landing Page Template) + Lead Funnels rules: /radio-ready, /radio-ready-free-guide, /music-marketing, /mega-manual-free-guide, /surviving, /surviving-free-guide, /high-ticket, /high-ticket-free-guide, /six-figure, /six-figure-free-guide, /12producersecrets, /producer-secrets-free-guide, /release-mistakes, /master-starter-kit (now the Growth Diagnostic). Source mbm-site/guide_pages.py. Forms untouched except button words. Browser titles fixed. Change Log 505.
- His orders at 8:10-8:13 PM (voice + chat): finish EVERY MBM page; suggest what to combine/delete/change for flow and space, nothing broken; all sequences attached right and rewritten in PASTOR; all landing pages on the Kennedy landing page template; offers per Expert Secrets ("funnel secrets"); funnels per Expert Secrets; go through all logs on the Google Sheet and fix. Confirmed to him at 8:14 PM.
- Still to do, in order: the other ~125 MBM pages (thank-you, upsell/downsell, order forms, order thank-yous, sales pages, info, link-in-bio, masterclass registration/thank-you, /ty); email sequences check + PASTOR rewrite; every log tab on the Performance Tracker; suggestions list (combine/delete/change); the /mag /free /card question.
- Apply helpers live in his Chrome localStorage on systeme.io: __guideApplySrc (guide pages), __bookApplySrc, __bookNativeSrc, __ebookApplySrc. Recreate with eval('('+localStorage.getItem(key)+')'). Backups: __mbm_guide_backup_<pid>, __mbm_eb_backup_<pid>, __mbm_book_backup_<pid>, __mbm_room_backup_46111643, __v81_room_backup_47476453 (first copy kept; never overwritten now).
- Inventory of all 186 MBM steps: localStorage __mbm_inv_2026_12_11 (fields fid, sid, type, name, pageId, path, redirect).

## Update Dec 11, 9:45 PM ET
- Suggestions sent to him (project doc claude/MBM-Suggestions-Dec11.md): retire old artist-starter selling pages, delete unused forwards, move/retire Divine Frequency Quiz, rename the minicourse, re-cut the masterclass video opening, rewrite terms + account checkout terms. Waiting on his numbers.
- Done since: 12 book after-purchase pages (post_pages.py; Change Log 506) and /ty (ty_page.py; Change Log 507). Helpers in his Chrome: __postApplySrc. Backups: __mbm_post_backup_<pid>, __mbm_ty_backup_45236595.
- Waiting on his answers before touching: the 24 book upsell/downsell pages (they sell the minicourse whose module titles say "independent"; tied to suggestion 4), Get Heard and Paid pages, 3 Secrets, 4 Artist Problems, 30-Day Artist, Make More Songs, Partner, Case Study, Divine Frequency Quiz.
- Next pages that stay no matter what: /release-mistakes-thanks, /library + /library-thank-you, /series, /faq, /about, /manifesto + /manifesto-checkout + /manifesto-access, /breakthrough-page + /book-your-session + /breakthrough-ty1, /masterclass + /6901897a, /music-business-scorecard + /music-business-score, /studio-session + download, TOCS/Blueprint pages, HOT BEATS pages. Then email sequences (PASTOR + attachment check) and the sheet's log tabs.
- Browser titles still with "free/independent": /faq, /series (fix with their rebuild); the rest belong to pages waiting on his answers.

## Update Dec 11, 10:15 PM ET
- Done since 9:45: /release-mistakes-thanks + /library-thank-you (optin_ty.py, Change Log 508), /manifesto (textbook sales page, textbook_page.py, Change Log 509-510), /manifesto-access (Change Log 510).
- Slip fixed: a save with a missing commit id put "404: Not Found" in the /manifesto bottom block for ~15 s at 9:58 PM. Helper __ghFetchText (localStorage __ghFetchTextSrc) now guards every GitHub fetch in __guideApplySrc, __postApplySrc, __rawPageApplySrc, __ebookApplySrc; it blocked a second bad save at 10:05.
- Fact found: the textbook page's old "Free for every reader: the online course" line was outdated (minicourse paid since Dec 2); removed.
- Next: /breakthrough-page, /book-your-session, /breakthrough-ty1, /masterclass + /6901897a (native elements: style via page CSS), /library (offer form, 142 KB block), /series, /faq, /about, /music-business-scorecard + /music-business-score, /studio-session + download, TOCS/Blueprint pages, HOT BEATS pages; then sequences + sheet logs.

## Update Dec 11, 11:10 PM ET
- Done since 10:15: /library (library_page.py, Change Log 511), /about (about_page.py + its schema: course now paid at /get-heard-and-paid-course, FAQ data matches; Change Log 512), /series hub (series_page.py, Change Log 513), /music-business-scorecard + /music-business-score (native_skin.py header skin; scorecard iframe re-themed navy/orange -> black/gold; Change Log 514).
- New helper in his Chrome: __skinApply(pid, commit) (localStorage __skinApplySrc) puts out/skin/native-skin.html in a page's header code between <!-- MBM brand skin --> markers. For pages built from systeme blocks (checkouts, two-column order forms). Leaves icon fonts alone.
- Order-form CSS on shared rows: style native Field/PaymentButton/Agreement by element id, and center Field inputs with div:has(> #field-id). Never pad the shared row.
- Next: /studio-session + download, TOCS/Blueprint pages, HOT BEATS pages, /breakthrough-page group, /masterclass group, /faq; then sequences + sheet logs.

## Update Dec 12, 1:20 AM ET
- Pages done since 11:10 PM (Change Log 515-520): TOCS order + access (TOCS look from project rules: #F9F9F9, obsidian, gold, Montserrat), Solo Creator Blueprint sales + access, HOT BEATS (16 pages incl. checkouts and unlocked pages), Breakthrough page + thank-you + booking page, all 7 e-book checkouts.
- Helpers in his Chrome localStorage (recreate with eval): __skinApplySrc (pid, commit, heroId), __recolorSrc (pid, {"Type.field|value or *": newValue}, pageCss), __addRevealSrc (pid, selector), __revealCodeSrc, __rethemeSrc (navy/pink .bap pages), __coRestyleSrc (e-book checkout template), __emailSaveSrc (stepId, {subject, preview, html}: PUT /api/dashboard/customer/mailing/campaigns/steps/<id>, keeps delay/send time/order, reads back), __emailReplaceSrc (stepId, [[old,new]]). Page backups __mbm_page_backup_<pid>; email backups __mbm_email_backup_<stepId>.
- Email sequences (Change Log 521-523): 6 book-guide sequences (30 emails, mbm-site/emails/book_emails.py) and 6 empty-cart sequences (18 emails, cart_emails.py) rewritten in PASTOR; banned words out of 5 paperback order emails and the 3 welcome emails. Attachment map checked (automation rules + workflows): every book/guide/cart/paperback/Breakthrough sequence is started by its form, sale or booking.
- Not touched, waiting on his answers (suggestions doc items 1-14): GHP/free-course, 3 Secrets, 30-Day, Make More Songs, Partner, Case Study, Divine Frequency, masterclass, minicourse buyers, Top Dog, micro webinar sequences and pages; /faq, /masterclass, /studio-session, legal pages; welcome sequence audience; "free" wording on ~150 YouTube descriptions and social.
- Sheet logs reviewed: Free Course Removal Dec 2026, Social Update Dec 2026, Pinned Comments Dec 2026 (findings in suggestions 2, 3, 12).
