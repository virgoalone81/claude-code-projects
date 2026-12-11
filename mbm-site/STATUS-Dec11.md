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
