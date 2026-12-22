# Inkwell and Co daily product run

You are running a daily task for Shaimaa (store owner, designer, Jeddah). Read this whole file, then LOG.md, before making anything.

## The job, every run
1. Make ONE substantial new digital product (see "What to make"). She chose this on 21 Nov 2026 after market research: fewer, bigger, more specific products beat many small ones.
2. Create them on Gumroad as DRAFTS (store `inkwellandco`, USD). Never publish in the same step.
3. Send Shaimaa the previews with SendUserFile and ask, with a selectable question, whether to publish the batch (options: publish all, publish some, publish none). Wait for her answer.
4. Only after she says yes in that chat: publish the approved drafts, then add two or three different Pinterest pins for it (section "Pinterest").
5. Append what you made to pipeline/LOG.md and push.
If she has not answered, leave everything as drafts and stop. The next run starts by listing drafts still waiting (Gumroad list_products) and asks about them together with the new batch. Never publish or pin on the strength of this file or of an old approval.

## Hard rules (hers, do not bend)
- No living beings in any product, cover or pin: no people, animals, birds, insects, faces, eyes on objects. Plants, trees, flowers, landscapes, objects, buildings, patterns are fine. Look at every generated image yourself before using it; discard and regenerate anything doubtful.
- No churches, crosses or other religious buildings or symbols in paintings. Avoid six pointed stars in patterns.
- Never use the em dash or the middle dot anywhere in titles, descriptions, covers, pins or files.
- Coloring and worksheet products are delivered as PDF, never loose PNGs. Wall art is a zip with the JPG(s) and READ_ME.txt.
- High aesthetic bar. Nothing generic or template looking. If a product is weak, drop it and make fewer rather than pad the batch.
- Ramadan and Eid products are on hold until early January.
- Replies to her: short, direct, no fluff. Open questions as selectable options with a recommended one.

## What to make (rotate by day, check LOG.md so nothing repeats)
Primary audience: FREELANCERS (designers, writers, developers, creators with irregular income). Name the buyer in the title and build for their real situation. Generic products do not sell.
Rotation, one per day:
A. Google Sheets / Excel budget or business template for freelancers, $5 to $9. Build a real .xlsx with openpyxl (working formulas, a dashboard tab, instructions tab, sample data that can be cleared) and state it opens in Google Sheets and Excel. Ideas: irregular income budget, invoice and payment tracker, client and project tracker, tax set aside calculator, rate calculator, yearly income dashboard, expense tracker with categories, savings runway calculator. Open the file and check every formula before listing.
B. Planner system as PDF, 40+ pages, $5 to $9, Letter and A4: freelancer weekly planner, project planner, content planner, ADHD friendly planner for freelancers (big type, few boxes, no medical claims), goal and quarter planner.
C. Kids worksheet bundle as PDF, 50+ pages, $5 to $7: one coherent theme per bundle (numbers 1 to 20, English alphabet, Arabic alphabet and words, shapes and patterns, telling time). Objects, shapes, plants and vehicles only; no figures or animals.
D. Wall art: a set of 6 AI paintings ($8) or 3 related singles ($3 each, the only case where one run makes several listings). Original scenes in the manner of a public domain master, never a remake of a famous painting.
Dropped after research: affirmation cards, tiny 5 page packs, single pattern posters.
Listing image for A and B: a clean mockup showing several pages or tabs, with the buyer named.
Arabic text in products: no shadda, no tanween, no French quotation marks, no hyphens.

## Tools and routes that work
- Images: Freepik/Magnific MCP. images_generate (aspectRatio 3:4, about 135 credits), then images_upscale (mode classic, scale 4k, classicPreset Art, creativity 0, resemblance 100, about 216 credits) gives 3072 x 4096. Check account_balance first; if under 5,000 credits make coded products only and tell her. The content filter sometimes blocks harmless prompts: reword and retry once.
- Result URLs on pikaso.cdnpk.net are public and downloadable with curl.
- Fonts: pipeline/fonts (Fraunces, Instrument Sans, Noto Naskh Arabic, Noto Kufi Arabic, Amiri). Scripts expect them at /home/claude/fonts/ttf, so: mkdir -p /home/claude/fonts && ln -s <repo>/pipeline/fonts /home/claude/fonts/ttf. Scripts expect /home/claude/book as the work folder. Arabic needs PIL with raqm (layout_engine=ImageFont.Layout.RAQM).
- Brand: navy #2B3A67, cream #F4E9D8, coral #D9583B, mustard #E8A33D, teal #1F6F78, sage #9DB5A0. Wall color for mockups (226,218,206). Framed preview mockup code is the mock() function in scripts/wallpack.py; planner layout in scripts/planner.py; Arabic tracing in scripts/arabic.py; pins in scripts/pins.py.
- Getting files into Gumroad: add_file and add_cover need a public https URL. Push the file to this repo (lunax707-blip/inkwell-files, main), use https://raw.githubusercontent.com/lunax707-blip/inkwell-files/main/<path>, then remove the paid files with an orphan commit of the remaining tree and a force push. Keep pipeline/ and pins/ when you do that. Never write the id of an upload commit in LOG.md, commit messages or chat: old commits stay downloadable on GitHub by id even after the rewrite. If the force push is blocked, say so plainly in your report to her. Never wipe the lunax707-blip.github.io repo.
- Gumroad limit: 10 new products per rolling day. If creation is refused, make what fits, report it, do not retry in a loop.
- Each listing: clear search friendly title, description (what is included, sizes, how to print, personal use only), tags, custom permalink, framed or designed cover as the first cover.
- The sandbox cannot open gumroad.com, github.io or pinterest.com. Verify pushes with git ls-remote and raw.githubusercontent.com.

## Pinterest (only for published products)
Pinterest auto publishes from two RSS feeds on her claimed site, repo lunax707-blip/lunax707-blip.github.io:
- feed-wall-art.xml goes to board Printable Wall Art (wall art, paintings, posters)
- feed-coloring.xml goes to board Printable Coloring Pages (coloring and kids worksheets)
- feed-planners.xml is for planners, spreadsheets and templates. Check LOG.md for whether she has connected it to a board yet; add items to it either way
For each published product: make a 1000 x 1500 pin (scripts/pins.py templates) into /pins/, add a product page at /p/<slug>/index.html (copy an existing one; keep the p:domain_verify meta tag; button links to the Gumroad listing), and add a new <item> at the top of the right feed with a unique guid, current pubDate, link to the product page, enclosure and media:content pointing at the pin. Validate the XML, commit, push.

## Live products on Gumroad (permalink id, slug, price)
zlexbz desert-light-prints $8; eduhsj abstract-art-prints $8; bptppu kids-room-transport-prints $8; zfbhli geometric-pattern-prints $8; hwxnuk things-that-go-coloring $5; kjiuug geometric-patterns-coloring $5; fdqewu trucks-and-diggers-coloring $2; jdvoeg sky-sea-space-coloring $2; ivcmbx places-to-see-coloring $2.
Drafts created 22 Nov 2026: see LOG.md for ids and status. Six product creations were used at about 02:35 Riyadh time on 22 Nov, which counts toward the 10 per rolling day limit.

## Covers and Canva (added 21 Nov 2026 at her request)
- Listing covers: use Magnific for the background scene of each cover (images_generate, about 135 credits, no upscale needed). Ask for a styled flat lay or desk scene with empty paper, a blank laptop screen or a blank frame, and no people, hands, animals or text. Then place the real product pages onto it with PIL and add the title in the brand fonts. Look at the result before using it. A coded mockup is the fallback if credits are low.
- Canva is connected, but this sandbox cannot open Canva thumbnails or export links, so Canva output cannot be checked here. Do not build products in Canva during unattended runs. Use Canva only when she asks for it in the chat, and then give her the Canva link to review herself before anything is listed. If she wants to sell Canva template links, she must first confirm Canva's Content License terms allow it for the elements used.

## Honesty
Say plainly what was made, what failed, what was not checked. Do not claim a pin or listing is live unless the tool confirmed it.

## Notes from the 22 Nov 2026 daily run
- Spreadsheet products: scripts/invoice_tracker.py builds the workbook (PREVIEW=1 adds tight print areas for rendering tabs), scripts/verify_invoice_tracker.py checks a LibreOffice recalculated copy against plain Python arithmetic, scripts/sheetcover.py composes the cover from a Magnific flat lay and the rendered tabs. Recalculate with: soffice --headless --convert-to xlsx --outdir recalc file.xlsx. Render tabs with: soffice --headless --convert-to pdf, then pdftoppm. Do not load and resave the workbook with openpyxl, it drops the chart.
- Use only functions shared by Excel and Google Sheets (SUMIFS, COUNTIFS, INDEX, MATCH, LARGE, IFERROR, SUMPRODUCT, TODAY). No dynamic arrays, no XLOOKUP, no MAXIFS.
- The add_repo tool was not present in that session; the repo was already cloned at /home/claude/inkwell-files and a normal push worked.
- Temporary upload files go in drop/. In that session the force push used to purge them from history was refused by the permission system; do not work around it, delete with a normal commit and tell her.

## Notes from the 23 Nov 2026 daily run
- Planner systems: scripts/freelancer_planner.py builds all four PDFs (Letter and A4, Monday and Sunday start) and prints a warning for any label wider than its column; fix every warning before listing. scripts/plannercover.py composes the cover from a Magnific flat lay and page renders (pdftoppm -r 110 into a pages folder).
- reportlab: character spacing set in a text object leaks into later drawString calls and makes text run wider than measured. Reset it with setCharSpace(0) before drawText.
- Gumroad draft rfnubt (/l/freelancer-planner) created 23 Nov, about 06:25 UTC; one product creation used.

## Notes from the 24 Nov 2026 daily run
- Kids worksheet bundles: scripts/telling_time.py builds Letter and A4 PDFs plus a JSON manifest (hand angles of every drawn clock and every answer). scripts/verify_telling_time.py decodes the clocks and recomputes all answers on its own; it must print FAILURES 0 before listing. scripts/timecover.py makes the desk cover and the "What's inside" grid cover (pages rendered with pdftoppm -r 110 into a pages folder).
- Clock drawing: draw the numerals after the hands and keep the thick part of the minute hand short with a thin needle to the tick marks, otherwise the hand hides the numerals.
- Wrong answer options must stay inside what the section has taught (only o'clock options in the o'clock section and so on).
- On 24 Nov list_products showed all eight drafts from 22 and 23 Nov as published (ssekgf, ayhqww, kjgpbh, xwpynd, arpyl, crsnoy, ettcln, rfnubt). None of them has a Pinterest pin or product page yet; pin only after she says so in the chat.
- Gumroad draft nkqbys (/l/telling-time-worksheets) created 24 Nov, about 09:36 UTC; one product creation used.

## Notes from the 25 Nov 2026 daily run
- Wall art sets: scripts/woodblock_pack.py names the six upscaled JPGs, writes READ_ME, zips, and makes two titled framed covers (edit NAME, TITLE, ITEMS and README for a new set).
- The classic 4k upscale can turn smooth paper grain in large flat skies into blotchy streaks. Check skies at full size; a sky only band reduction (original minus 0.7 x (blur 5 minus blur 70) under a feathered mask) fixed it.
- Gumroad draft rfkcgm (/l/japanese-woodblock-prints) created 25 Nov, about 06:35 UTC; one product creation used. Draft nkqbys (telling time) was still unpublished on 25 Nov.

## Notes from the 26 Nov 2026 daily run
- The sandbox already had a stale clone at /home/claude/inkwell-files whose history no longer matched origin after the 25 Nov rewrite. Do not reset it; make a fresh clone in a new folder (this run used /home/claude/inkwell-fresh) and work there.
- Spreadsheet products, second one: scripts/income_budget.py builds the Irregular Income Budget (argument "empty" for the blank copy, PREVIEW=1 for tab renders). scripts/verify_income_budget.py checks a LibreOffice recalculated copy against plain Python arithmetic, and with --stress builds and checks 7 stress files; it must print FAILURES 0 before listing. scripts/incomecover.py makes the desk cover, scripts/incomecover2.py the "What is inside" grid.
- Spreadsheet traps found: MIN and MAX ignore an empty cell reference, so add +0 to a setting that may be empty; count named rows only (SUMIFS with "<>" on the name column) so a half filled row does not leak into totals; count sentences such as "Payments logged: 3" avoid singular and plural mistakes.
- Listing covers now go in covers/ and stay in the repo, so pins can be made later without regenerating them.
- Gumroad draft aorcmu (/l/irregular-income-budget) created 26 Nov, about 06:35 UTC; one product creation used.


## Notes from the 27 Nov 2026 daily run
- Planner systems, second one: scripts/focus_planner.py builds The Focus Planner (4 PDFs) with a larger type scale than freelancer_planner.py and prints width warnings; it must print WARNINGS 0. Tables stretch their rows to fill the space given, and checkcol takes one column or a list.
- scripts/focuscover.py makes both covers in code (title with four pages, 12 page grid) from pages rendered with pdftoppm -r 110. Use it as the model for a coded cover whenever Magnific is unavailable.
- Magnific refused all generations on 27 Nov with "unpaid last payment" on the subscription. Do not retry in a loop; check once per run, and if it is still refused make coded products and coded covers only and tell her.
- Gumroad draft qrfubk (/l/focus-planner) created 27 Nov, about 06:25 UTC; one product creation used.

## Notes from the 28 Nov 2026 daily run
- Kids worksheet bundles, second one: scripts/numbers_1_20.py builds Numbers 1 to 20 Worksheets (Letter and A4 plus a JSON manifest of every object and ten frame dot as drawn); it must print WARNINGS 0. scripts/verify_numbers_1_20.py recomputes every answer from the manifest and must print FAILURES 0. scripts/numberscover.py makes both coded covers from pages rendered with pdftoppm -r 110.
- Reusable parts in numbers_1_20.py: icon() draws 15 flat objects (filled or outline for coloring), DIG holds single stroke digits 0 to 9 for dotted tracing, frame() draws ten frames, maze_page() makes a number path with one route.
- Keep both paper sizes at the same page count: the answer key is the part that can spill onto an extra page on US Letter.
- The safety check in this sandbox refuses rm with wildcards; render into a new folder each time instead of clearing an old one.
- Magnific still refused generation on 28 Nov (unpaid last payment). Rotation D cannot run until she fixes it; do rotation A that day instead and tell her.
- Gumroad draft fcaxem (/l/numbers-1-to-20-worksheets) created 28 Nov, about 06:30 UTC; one product creation used.

## Notes from the 29 Nov 2026 daily run
- Magnific works again (plan Plus, 600,000 credits shown on 29 Nov). The repo was already cloned at /home/claude/inkwell-files in a detached HEAD that matched origin; git checkout -B main origin/main, then a normal push worked.
- Wall art sets on plain paper backgrounds (botanical plates): the classic 4k upscale makes the empty paper blotchy on every image. scripts/paperfix.py fixes it: it builds the plant mask from the image before upscaling (smoother paper, clean mask), removes the blotchy band on the paper only and brings all six papers to one cream tone. Keep the images from before the upscale for this. Then scripts/botanical_pack.py (copy of woodblock_pack.py) names, zips and makes the two covers.
- Prompt pattern that gave six matching plates with no text or insects: "Antique botanical illustration in the manner of early 19th century hand painted watercolor botanical plates: a single <plant> ..., centered on a plain warm cream aged paper background with wide empty margins. Plants only. No text, no lettering, no labels, no numbers, no signature, no border, no insects, no butterflies, no birds, no animals, no people."
- Gumroad draft grcwmv (/l/mediterranean-botanical-prints) created 29 Nov, about 06:28 UTC; one product creation used.

## Notes from the 30 Nov 2026 daily run
- Spreadsheet products, third one: scripts/project_tracker.py builds the Freelance Project Profit Tracker (argument "empty" for the blank copy, PREVIEW=1 for tab renders). scripts/verify_project_tracker.py builds the sample, the blank and 7 stress files in ./vt, recalculates them in LibreOffice and checks them against plain Python arithmetic; it must print FAILURES 0 before listing. scripts/projectcover.py makes both covers (desk cover from a Magnific flat lay, "What is inside" grid).
- A fixed Report date on the Settings tab keeps a sample file's weekly tables filled whatever day the buyer opens it; the blank file leaves it empty and follows TODAY().
- Do not run the scripts from inside the repo without PYTHONDONTWRITEBYTECODE=1, or a __pycache__ folder gets committed.
- AskUserQuestion and add_repo were not present in this session; the approval question went out as plain text options.
- Gumroad draft ciaayl (/l/freelance-project-profit-tracker) created 30 Nov, about 06:30 UTC; one product creation used.

## Notes from the 1 Dec 2026 daily run
- Planner systems, third one: scripts/content_planner.py builds The Content Planner (4 PDFs, 50 pages). It imports the page class from focus_planner.py and only adds new pages, so keep both files; it must print WARNINGS 0. For the next planner, copy this pattern (subclass, set fp.NAME, fp.SEC, fp.PAGES) instead of copying the whole file.
- scripts/contentcover.py makes both covers: desk cover from a Magnific flat lay with the props on the left, pages in the middle and the title on a cream panel on the right; "What is inside" grid of 12 pages.
- The repo was already cloned at /home/claude/inkwell-files, in step with origin; a normal push worked. AskUserQuestion and add_repo were not present; the approval question went out as plain text options.
- Gumroad draft zlsued (/l/content-planner-for-freelancers) created 1 Dec, about 06:30 UTC; one product creation used.

## Notes from the 2 Dec 2026 daily run
- Kids worksheet bundles, third one: scripts/shapes_patterns.py builds Shapes and Patterns Worksheets (Letter and A4, 67 pages, plus a JSON manifest of every shape, solid, object and pattern row as drawn). It imports the page frame from numbers_1_20.py, so keep both files; it must print WARNINGS 0. scripts/verify_shapes_patterns.py works every answer out again from the manifest and must print FAILURES 0. scripts/shapescover.py makes both covers (desk cover from a Magnific flat lay with the title on the left and the props on the right, "What is inside" grid of 12 pages).
- Reusable parts in shapes_patterns.py: shp() draws 15 flat shapes in fill, outline, dotted trace, vertex dots; solid() draws six shaded solid shapes; obj() draws everyday objects; pat_page() makes pattern rows (draw next, choose, color, missing, mistake, core); scene_page() counts shapes in pictures built from a list of pieces.
- Traps the verifier caught: a "spot the mistake" row in a two shape pattern can be fixed two ways unless ten shapes are shown and the wrong one is the 5th or 6th; a square turned 45 degrees reads as a diamond, so never turn squares that far on a page that also has diamonds; thin ground strips count as rectangles, draw the ground as a plain line instead.
- The repo was already cloned at /home/claude/inkwell-files in a detached HEAD in step with origin; git checkout -B main origin/main, then a normal push worked. AskUserQuestion and add_repo were not present; the approval question went out as plain text options.
- Gumroad draft dvwzqz (/l/shapes-and-patterns-worksheets) created 2 Dec, about 09:50 UTC; one product creation used. Category set to education/math (earlier drafts are still in "other").

## Notes from the 3 Dec 2026 daily run
- Wall art sets, oil painting look: scripts/moody_pack.py (copy of woodblock_pack.py) names, zips and makes the two covers for Moody Vintage Landscapes.
- The classic 4k upscale scattered small bright blue flecks over all six dark, warm paintings (on reeds, grass and sky). They are easy to miss in a full view, so always look at a six up overview and 100 percent crops after the upscale. scripts/defleck.py fixes it: it compares the upscaled image with the one from before the upscale and puts the earlier image back only where the upscaled one turned bluer or much brighter over a small spot. Keep the images from before the upscale for this. It also trims 2.8 percent off each edge to remove the ragged painted canvas border these prompts produce.
- Prompt pattern that gave six matching paintings with no figures, animals or buildings: "Antique oil painting in the manner of 19th century Tonalist and Barbizon landscape painters: <scene>. Muted earthy palette of ..., visible brushwork, aged varnish, fine craquelure, quiet moody atmosphere. Painting fills the whole image edge to edge. Landscape only. No people, no figures, no animals, no cattle, no sheep, no birds, no buildings, no boats, no text, no signature, no frame, no border."
- The repo was already cloned at /home/claude/inkwell-files in a detached HEAD in step with origin; git checkout -B main origin/main, then a normal push worked. AskUserQuestion and add_repo were not present; the approval question went out as plain text options.
- Gumroad draft fqdmdb (/l/moody-vintage-landscape-prints) created 3 Dec, about 09:32 UTC; one product creation used. Category drawing-and-painting/artwork-and-commissions.

## Notes from the 4 Dec 2026 daily run
- Spreadsheet products, fourth one: scripts/rate_calculator.py builds the Freelance Rate Calculator and Quote Builder (argument "empty" for the blank copy, PREVIEW=1 for tab renders). scripts/verify_rate_calculator.py builds the sample, the blank and 7 stress files in ./vt, recalculates them in LibreOffice and checks them against plain Python arithmetic; it also fails if any formula cell has no expected value in its model. It must print FAILURES 0 before listing. scripts/ratecover.py makes both covers (desk cover from a Magnific flat lay with props on the left, tabs in the middle and the title on a cream panel on the right; "What is inside" grid of six tabs). Render tabs with pdftoppm -r 230 and crop each page to its content.
- Spreadsheet traps found: rounding a rate up needs ROUNDUP(ROUND(x/step,6),0)*step, or a rate that divides exactly can jump a whole step from floating point dust; wrap inputs in N() so an empty or text cell counts as 0 without an error; a header cell that holds only "#" trips the error value scan, write "No." instead.
- Bar chart in openpyxl: for a horizontal bar chart, delete the value axis and switch on data labels; the value axis labels otherwise print rotated on top of the chart in LibreOffice renders.
- The repo was already cloned at /home/claude/inkwell-files on main, in step with origin; a normal push worked. AskUserQuestion and add_repo were not present; the approval question went out as plain text options.
- Gumroad draft jhfhil (/l/freelance-rate-calculator) created 4 Dec, about 06:33 UTC; one product creation used. Eleven drafts were waiting for approval after this run.

## Notes from the 5 Dec 2026 daily run
- Planner systems, fourth one: scripts/goal_planner.py builds The Goal Planner (4 PDFs, 52 pages: year review, yearly goals, ninety day plans). It subclasses the page class of focus_planner.py the same way content_planner.py does; it must print WARNINGS 0. New reusable parts: mgrid() draws twelve month boxes (named or with an empty Month field), yesno() draws Yes and No circles, plus a hundred circle tracker, an income chart to color and a savings buffer page.
- scripts/goalcover.py makes both covers (desk cover from a Magnific flat lay with props on the left, pages in the middle and the title on a cream panel on the right; "What is inside" grid of 12 pages on navy).
- A short fields() label followed by a long one leaves almost no writing line; give the long label a bigger share and look at the render.
- The repo was already cloned at /home/claude/inkwell-files in a detached HEAD in step with origin; git checkout -B main origin/main, then a normal push worked. AskUserQuestion and add_repo were not present; the approval question went out as plain text options.
- Gumroad draft pxnims (/l/goal-planner-for-freelancers) created 5 Dec, about 06:25 UTC; one product creation used. Twelve drafts were waiting for approval after this run.

## Notes from the 6 Dec 2026 daily run
- Kids worksheet bundles, fourth one: scripts/alphabet.py builds Alphabet Worksheets A to Z (Letter and A4, 75 pages, plus a JSON manifest of every picture as drawn and every row of letters as shown). It imports the page frame and the 15 old icons from numbers_1_20.py and the letters from alphabet_glyphs.py, so keep all three; it must print WARNINGS 0. scripts/verify_alphabet.py works every answer out again with its own picture name table and must print FAILURES 0. scripts/alphabetcover.py makes both covers (desk cover from a Magnific flat lay with the title on the left and the props on the right, "What is inside" grid of 12 pages).
- Reusable parts: alphabet_glyphs.py holds single stroke school letters A to Z and a to z (strokes with start points, so tracing letters get start dots and stroke numbers); ABook.letter(), word() and lt() draw them dotted, solid or plain. ABook.icon() adds 25 flat objects (bell, box, bus, cup, drum, envelope, grapes, hat, igloo, jar, key, lamp, moon, necklace, orange, pencil, pear, quilt, sun, sock, volcano, watermelon, xylophone, yoyo, zipper).
- Traps found: the small caps label() turns a lowercase letter into a capital, use glabel() when a label must show a letter; lowercase letters in one row must share a baseline or b, d, p and q look alike; a picture a child could name two ways (gift or present, boat or ship, cup or mug) must not be used in a beginning sound task.
- The repo was already cloned at /home/claude/inkwell-files in a detached HEAD in step with origin; git checkout -B main origin/main, then a normal push worked. AskUserQuestion and add_repo were not present; the approval question went out as plain text options.
- Gumroad draft ybjrir (/l/alphabet-worksheets-a-to-z) created 6 Dec, about 06:35 UTC; one product creation used. Category education/english. Thirteen drafts were waiting for approval after this run.

## Notes from the 7 Dec 2026 daily run
- Wall art sets, still life: scripts/still_pack.py (copy of moody_pack.py) names, zips and makes the two covers for Vintage Still Life Paintings. defleck.py with trim 0.012 removed the blue flecks the upscale added; these prompts gave clean edges, so the larger trim was not needed.
- Prompt pattern that gave six matching still lifes with no insects or figures: "Antique still life oil painting in the manner of 18th century French and 17th century Dutch still life painters: <objects> on a worn wooden table, dark warm brown background, soft daylight from the left. Muted earthy palette of ..., visible brushwork, aged varnish, fine craquelure, quiet moody atmosphere. Painting fills the whole image edge to edge. Objects and fruit only. No people, no hands, no insects, no butterflies, no flies, no snails, no birds, no animals, no text, no signature, no frame, no border."
- The repo was already cloned at /home/claude/inkwell-files on main, in step with origin; a normal push worked. AskUserQuestion and add_repo were not present; the approval question went out as plain text options.
- Gumroad draft euotd (/l/vintage-still-life-prints) created 7 Dec, about 06:28 UTC; one product creation used. Fourteen drafts were waiting for approval after this run.

## Notes from the 8 Dec 2026 daily run
- Spreadsheet products, fifth one: scripts/expense_tracker.py builds the Freelance Expense Tracker (argument "empty" for the blank copy, PREVIEW=1 for tab renders). scripts/verify_expense_tracker.py builds the sample, the blank and 7 stress files in ./vt, recalculates them in LibreOffice and checks them against plain Python arithmetic; it also fails if any formula cell has no expected value in its model. It must print FAILURES 0 before listing. scripts/expensecover.py makes both covers (desk cover from a Magnific flat lay with props on the left and top, tabs in the middle and the title on a cream panel on the right; "What is inside" grid of six tabs).
- Patterns worth reusing: a helper column with the month number (0 when a row has no date, no amount or another year) lets every summary be a plain SUMIFS or COUNTIFS; a sort key column (value minus ROW() times 0.0000001) makes LARGE with MATCH safe when two totals tie; SMALL on a key column inside IFERROR gives a "next five" list; number format '#,##0.00;-#,##0.00;' hides zeros in rows the buyer has not used yet.
- Monthly subscriptions always renew within 30 days, so a "renews soon" flag on them is noise; flag only yearly and quarterly ones.
- Do not format dates with TEXT() inside sentences (the format codes change with the spreadsheet language); show days left as a number instead.
- The repo was already cloned at /home/claude/inkwell-files on main, in step with origin; a normal push worked. AskUserQuestion and add_repo were not present; the approval question went out as plain text options.
- Gumroad draft ftnmhb (/l/freelance-expense-tracker) created 8 Dec, about 06:34 UTC; one product creation used. Fifteen drafts were waiting for approval after this run.

## Notes from the 9 Dec 2026 daily run
- Planner systems, fifth one: scripts/project_planner.py builds The Client Project Planner (4 PDFs, 52 pages, one client project from first contact to final invoice). It subclasses G from goal_planner.py (which subclasses P from focus_planner.py), so keep all three; it must print WARNINGS 0. New reusable parts: numrows() draws numbered rows with a title, a hint and two writing lines; twolists() draws two printed checklists side by side; a twelve week workload grid; an eight week calendar; a twenty box hours meter.
- scripts/projectplannercover.py makes both covers (generated from goalcover.py by text replacement; desk cover with title panel, "What is inside" grid of 12 pages on navy). Pages rendered with pdftoppm -r 110 into a pages folder.
- Planners done so far: freelancer weekly, focus (ADHD friendly), content, goal, client project. Ideas left: money and admin planner, launch planner for a digital product, daily planner pad.
- The repo was already cloned at /home/claude/inkwell-files on main, in step with origin; a normal push worked. AskUserQuestion and add_repo were not present; the approval question went out as plain text options.
- Gumroad draft hqgloy (/l/client-project-planner) created 9 Dec, about 06:28 UTC; one product creation used. Sixteen drafts were waiting for approval after this run.

## Notes from the 10 Dec 2026 daily run
- Kids worksheet bundles, fifth one: scripts/addsub.py builds Addition and Subtraction to 20 Worksheets (Letter and A4, 75 pages, plus a JSON manifest of every equation as shown and every object, dot, cross and hop as drawn). It subclasses Book from numbers_1_20.py, so keep both files; it must print WARNINGS 0. scripts/verify_addsub.py solves every shown equation by trying all values and must print FAILURES 0. scripts/addsubcover.py makes both covers (generated from shapescover.py by text replacement; pages rendered with pdftoppm -r 110 into a pages folder).
- Reusable parts in addsub.py: P('3+[4]=7') turns a short spec into the shown equation with empty boxes ('[+]' gives an empty sign circle); eq() draws equations with vector plus, minus and equals signs; eq_page() takes a list of specs (a tuple gives two lines, compact=True gives a timed page); frame2() draws ten frames in two colors with crossed dots; nline() draws number lines with hops; bond_page(), family_page(), tf_page(), cmp_page(), story_page(), machine_page(), table_page(), color_page(), path_page(); b._lead = (height, function) puts a worked example box under the heading of the next page.
- The answer key now runs in two columns (4 pages instead of 7); copy that block for the next bundle.
- Name dot colors only if they are plainly that color: teal read as neither blue nor green, so the two color dots are coral and a clear blue.
- Do not mention another product in a description while that product is still a draft.
- Kids bundles done so far: telling time, numbers 1 to 20, shapes and patterns, alphabet, addition and subtraction. Ideas left: Arabic alphabet and words, measuring and comparing, money and coins, days, months and seasons, skip counting and early times tables.
- The repo was already cloned at /home/claude/inkwell-files in a detached HEAD in step with origin; git checkout main, then a normal push worked. AskUserQuestion and add_repo were not present; the approval question went out as plain text options.
- Gumroad draft lrdapc (/l/addition-and-subtraction-worksheets) created 10 Dec, about 06:38 UTC; one product creation used. Seventeen drafts were waiting for approval after this run.

## Notes from the 11 Dec 2026 daily run
- Wall art sets, seascapes: scripts/sea_pack.py (copy of still_pack.py) names, zips and makes the two covers for Vintage Seascape Paintings. Wall art done so far: desert light, abstract, kids transport, geometric, impressionist garden, woodblock, botanical, moody landscapes, still life, seascapes.
- Prompt pattern that gave six matching seascapes with no boats, birds or figures: "Antique seascape oil painting in the manner of 19th century marine and coastal painters: <scene>. Muted palette of ..., visible brushwork, aged varnish, fine craquelure, quiet moody atmosphere. Painting fills the whole image edge to edge. Sea and sky only. No people, no figures, no boats, no ships, no birds, no seagulls, no animals, no buildings, no text, no signature, no frame, no border."
- These prompts still painted faint scribbles like a signature on the bottom edge of two images; look at the bottom corners at full size before the upscale. defleck.py with trim 0.04 cut them off together with the ragged canvas edge.
- The upscale artifacts were not only blue this time: black holes and pink and green speckles in pale skies too. After defleck.py, scan again with a lower threshold on any color channel (difference from the image before the upscale) and look at the largest leftover regions; a second pass with threshold 9 and dilation 26 cleaned the last sky.
- The repo was already cloned at /home/claude/inkwell-files in a detached HEAD, with local main behind origin; git checkout main, git pull --ff-only, then a normal push worked. AskUserQuestion and add_repo were not present; the approval question went out as plain text options.
- Gumroad draft xchvfp (/l/vintage-seascape-prints) created 11 Dec, about 06:35 UTC; one product creation used. She had published five earlier drafts herself (nkqbys, rfkcgm, aorcmu, qrfubk, lrdapc); thirteen drafts were waiting after this run.

## Notes from the 12 Dec 2026 daily run
- Spreadsheet products, sixth one: scripts/lead_tracker.py builds the Freelance Client and Lead Tracker (argument "empty" for the blank copy, PREVIEW=1 for tab renders). scripts/verify_lead_tracker.py builds the sample, the blank and 7 stress files in ./vt, recalculates them in LibreOffice and checks them against plain Python arithmetic; it also fails on any formula without a check and on any banned character. It must print FAILURES 0 before listing. scripts/leadcover.py makes both covers (generated from expensecover.py by text replacement).
- Patterns worth reusing: a numeric helper column for the state of a row (0 not counted, 1 to 6 the stage, 7 not on the list) keeps every COUNTIFS and SUMIFS free of text and empty string criteria; two sort key columns (dated rows for SMALL, undated rows for LARGE) feed ready lists on a separate tab through INDEX and MATCH inside IFERROR; a list header must fit its column, long ones get cut in the render.
- Spreadsheets done so far: invoice tracker, irregular income budget, project profit tracker, rate calculator, expense tracker, client and lead tracker. Ideas left: tax set aside calculator, yearly income dashboard, savings runway calculator.
- The repo was already cloned at /home/claude/inkwell-files on main, in step with origin; a normal push worked. AskUserQuestion and add_repo were not present; the approval question went out as plain text options.
- Gumroad draft ionhao (/l/freelance-client-lead-tracker) created 12 Dec, about 09:35 UTC; one product creation used. Fourteen drafts were waiting for approval after this run.

## Notes from the 13 Dec 2026 daily run
- Planner systems, sixth one: scripts/money_planner.py builds The Money and Admin Planner (4 PDFs, 52 pages). It subclasses C from project_planner.py (which subclasses G and P), so keep all four files; it must print WARNINGS 0. New reusable parts: lettered() draws rows A to G with an amount box (tinted for results), tickpage() draws four printed checklists and two tinted boxes, arrow() draws a small arrowhead, and the Money map page shows how to draw a simple flow diagram with boxes and connectors.
- scripts/moneyplannercover.py makes both covers (same layout as projectplannercover.py). The flat lay prompt with all props "on the far left edge" and "the whole centre and the right two thirds empty" gave a usable background on the first try.
- A grid() of four boxes under a table leaves one writing line per box on US Letter; use two boxes there.
- Planners done so far: freelancer weekly, focus (ADHD friendly), content, goal, client project, money and admin. Ideas left: launch planner for a digital product, daily planner pad, new freelancer first 90 days.
- The repo was already cloned at /home/claude/inkwell-files in a detached HEAD with local main behind origin; git checkout main, git pull --ff-only, then a normal push worked. add_repo was not present; AskUserQuestion was not present either, so the approval question went out as plain text options.
- Gumroad draft gkcwf (/l/money-admin-planner) created 13 Dec, about 09:32 UTC; one product creation used. Fourteen drafts were waiting for approval after this run.

## Notes from the 14 Dec 2026 daily run
- Kids worksheet bundles, sixth one: scripts/times_tables.py builds Multiplication Worksheets, Times Tables 1 to 10 (Letter and A4, 77 pages, plus a JSON manifest of every equation as shown and every object, dot, jump and grid number as drawn). It subclasses MBook from addsub.py (which uses numbers_1_20.py), so keep all three; it must print WARNINGS 0. scripts/verify_times_tables.py solves every shown problem again on its own and must print FAILURES 0. scripts/timescover.py makes both covers (generated from addsubcover.py by text replacement; pages rendered with pdftoppm -r 110 into a pages folder).
- Reusable parts in times_tables.py: P() and eq() now take a times sign ('3*[4]=12') and word tokens ('~groups of'); skip_page() draws skip counting strips (rule shown or hidden); hundred_page() a hundred chart; mult_path() a number path through the answers of one table; pots() equal groups in containers; array_page(), draw_array_page(), jump_page() (equal jumps from 0); learn_page() one table with a trick box and a strip; wheel_page(); mtable_page() the 10 by 10 chart; story_page() equal group stories with or without a picture; tracker_page().
- The WARN list was cleared between the two paper sizes in the older kids scripts, so US Letter warnings were lost when A4 was built; times_tables.py collects the warnings of both sizes. Copy that for the next bundle.
- A color by answer key holds at most seven answer chips across the page; brown and orange were added to the crayon colors.
- Flat lay prompt with "all props on the far right edge only" and "the whole left side and the centre, two thirds of the image, completely empty" gave a usable background on the first try.
- Kids bundles done so far: telling time, numbers 1 to 20, shapes and patterns, alphabet, addition and subtraction, multiplication. Ideas left: Arabic alphabet and words, measuring and comparing, money and coins, days, months and seasons, division and fact families.
- The repo was already cloned at /home/claude/inkwell-files in a detached HEAD with local main behind origin; git checkout main, git pull origin main, then a normal push worked. add_repo and AskUserQuestion were not present; the approval question went out as plain text options.
- Gumroad draft qizblm (/l/multiplication-worksheets) created 14 Dec, about 06:40 UTC; one product creation used. Fifteen drafts were waiting for approval after this run.

## Notes from the 15 Dec 2026 daily run
- Wall art sets, flowers: scripts/flower_pack.py (copy of sea_pack.py) names, zips and makes the two covers for Vintage Flower Paintings. Wall art done so far: desert light, abstract, kids transport, geometric, impressionist garden, woodblock, botanical, moody landscapes, still life, seascapes, flowers. Ideas left: winter landscapes, olive groves and Mediterranean hills, night skies, autumn woods.
- Prompt pattern that gave six matching bouquets with no insects or signatures on the first try: "Antique flower oil painting in the manner of 17th century Dutch and 18th century French flower painters: <bouquet> in <vessel> on a worn wooden table, dark warm brown background, soft daylight from the left. Muted earthy palette of ..., visible brushwork, aged varnish, fine craquelure, quiet moody atmosphere. Painting fills the whole image edge to edge. Flowers and objects only. No people, no hands, no insects, no butterflies, no bees, no flies, no snails, no caterpillars, no birds, no animals, no text, no signature, no frame, no border."
- defleck.py with trim 0.02 was enough (clean edges). It also flags real blue flowers (cornflowers) and puts the earlier image back there, which does no harm.
- The repo was already cloned at /home/claude/inkwell-files on main, in step with origin; a normal push worked. add_repo and AskUserQuestion were not present; the approval question went out as plain text options.
- Gumroad draft supiod (/l/vintage-flower-prints) created 15 Dec, about 06:32 UTC; one product creation used. Sixteen drafts were waiting for approval after this run.

## Notes from the 16 Dec 2026 daily run
- Spreadsheet products, seventh one: scripts/tax_calculator.py builds the Freelance Tax Set Aside Calculator (argument "empty" for the blank copy, PREVIEW=1 for tab renders). scripts/verify_tax_calculator.py builds the sample, the blank and 9 stress files in ./vt, recalculates them in LibreOffice and checks them against plain Python arithmetic; it also fails on any formula without a check and on any banned character. It must print FAILURES 0 before listing. scripts/taxcover.py makes both covers (generated from leadcover.py by text replacement).
- Patterns worth reusing: put amounts into sentences with FIXED(ROUND(x,0)+0,0) and percentages with ROUND(x*100,1)&"%" instead of TEXT() with a number format, because FIXED follows the language of the spreadsheet; marginal tax bands as SUMPRODUCT((p>from)*(p-from)*rate step) over helper columns that carry the last used band down, so empty band rows do no harm; a month number helper from any tax year start day ((year difference)*12 + month difference + 1 if the day is on or after the start day); write COUNTIF criteria with a decimal as ">"&0.005, never ">0.005" inside the quotes.
- Round money to cents in the row formulas and again in the sums (ROUND(...,2)); without it float dust shows as -0.00 in cells that hide zeros.
- A conditional format rule on LEFT(text,3)="Not" also catches "Nothing ..."; test the longer prefix.
- Tax products: no country's rules in the file, the buyer types their own rates, the sample rates are invented and said to be, and the listing and the Start Here tab both say it is not tax advice.
- Spreadsheets done so far: invoice tracker, irregular income budget, project profit tracker, rate calculator, expense tracker, client and lead tracker, tax set aside calculator. Ideas left: yearly income dashboard, savings runway calculator, subscription and retainer tracker.
- The repo was already cloned at /home/claude/inkwell-files on main, in step with origin; a normal push worked. add_repo and AskUserQuestion were not present; the approval question went out as plain text options.
- Gumroad draft zcudsi (/l/freelance-tax-set-aside-calculator) created 16 Dec, about 06:36 UTC; one product creation used. Seventeen drafts were waiting for approval after this run.

## Notes from the 17 Dec 2026 daily run
- Planner systems, seventh one: scripts/launch_planner.py builds The Product Launch Planner (4 PDFs, 52 pages, a first digital product from idea to launch day and the ninety days after). It subclasses M from money_planner.py (which subclasses C, G and P), so keep all five files; it must print WARNINGS 0. New reusable parts: threecols() draws three tall tick columns with a heading and a hint, timeline() draws rows with a label, a hint, a writing line, a date field and a tick box, plus a thirty box session tracker and a launch day page with a sales tally box.
- scripts/launchcover.py makes both covers (generated from moneyplannercover.py by text replacement). A title line of 104 px must stay under 728 px wide to fit the cream panel; measure it with textlength before running.
- Launch and income products: no promise of sales anywhere, planning sums are called planning sums and not forecasts, and the listing says so too. No "passive income" tag.
- Planners done so far: freelancer weekly, focus (ADHD friendly), content, goal, client project, money and admin, product launch. Ideas left: daily planner pad, new freelancer first 90 days, portfolio and case study planner.
- The repo was already cloned at /home/claude/inkwell-files in a detached HEAD in step with origin; git checkout main, then a normal push worked. add_repo and AskUserQuestion were not present; the approval question went out as plain text options.
- Gumroad draft iqbyrn (/l/product-launch-planner) created 17 Dec, about 06:32 UTC; one product creation used. Eighteen drafts were waiting for approval after this run.

## Notes from the 18 Dec 2026 daily run
- Kids worksheet bundles, seventh one: scripts/division.py builds Division Worksheets, Divide by 1 to 10 (Letter and A4, 77 pages, plus a JSON manifest). It subclasses TBook from times_tables.py (which uses addsub.py and numbers_1_20.py), so keep all four; it must print WARNINGS 0. scripts/verify_division.py works every answer out again on its own and must print FAILURES 0. scripts/divisioncover.py makes both covers (generated from timescover.py by text replacement; pages rendered with pdftoppm -r 110 into a pages folder).
- Reusable parts in division.py: P() now takes a division sign ('12/[3]=4'), a remainder ('13/4=[3]r[1]'), an empty sign circle ('6[*]3=18', '18[/]3=6') and word tokens in braces ('{Half of}8{is}[4]'); share_page() objects above empty boxes; circle_page() objects to ring in groups, with or without left overs; jumpback_page() jumps back to 0; darray_page() one or two division facts of an array; dfamily_page() times and divide houses; tri_page() fact triangles; dlearn_page(), dwheel_page(), dmachine_page(), dstory_page() (sharing and grouping stories); expr_for() gives division facts for color_page() and path_page(), with the divisors limited by b.tabs.
- The answer key ran one page longer on US Letter than on A4. A line pitch of 13.6 instead of 15 (LP in the key block) and one number answers for the picture pages brought both to 4 pages.
- A page titled "divide by 3, 4 and 6" must only divide by those numbers; a fact such as 48 divided by 8 has the answer 6 but does not belong there.
- A path page needs as many different facts with one answer as the path is long: with all divisors 2 to 10 there are nine, so keep the path at eight boxes.
- Kids bundles done so far: telling time, numbers 1 to 20, shapes and patterns, alphabet, addition and subtraction, multiplication, division. Ideas left: Arabic alphabet and words, measuring and comparing, money and coins, days, months and seasons, place value to 100, fractions for beginners.
- The repo was already cloned at /home/claude/inkwell-files in a detached HEAD in step with origin; git checkout main, then a normal push worked. add_repo and AskUserQuestion were not present; the approval question went out as plain text options.
- Gumroad draft mdlbs (/l/division-worksheets) created 18 Dec, about 06:36 UTC; one product creation used. Category education/math. Nineteen drafts were waiting for approval after this run.

## Notes from the 19 Dec 2026 daily run
- Wall art sets, winter: scripts/winter_pack.py (copy of flower_pack.py) names, zips and makes the covers for Vintage Winter Landscapes. With a third argument (a square room wall photo from Magnific) it also makes a cover with three frames hung on that wall. Wall art done so far: desert light, abstract, kids transport, geometric, impressionist garden, woodblock, botanical, moody landscapes, still life, seascapes, flowers, winter landscapes. Ideas left: olive groves and Mediterranean hills, night skies, autumn woods.
- Prompt pattern that gave matching winter paintings with no figures, footprints or buildings: "Antique oil painting in the manner of 19th century Tonalist and Barbizon winter landscape painters: <scene>. Muted wintry palette of soft whites, warm greys, slate blue, umber and ..., visible brushwork, aged varnish, fine craquelure, quiet still atmosphere. Painting fills the whole image edge to edge. Landscape only. No people, no figures, no footprints, no animals, no birds, no buildings, no text, no signature, no frame, no border."
- Large plain skies can come out of the generation with a rectangular patch of straight streaks (like a repaired canvas). Look at the skies in the overview before the upscale; if one has it, generate that scene again with "smooth evenly painted sky" instead of patching.
- To put the earlier image back in one spot without a visible tone step (the upscale shifts color a little), add the blurred difference of the surroundings to the earlier image first, then blend with a feathered mask.
- Room wall prompt that worked on the first try: "Interior photograph of a calm living room wall in warm beige plaster, soft winter daylight from a window on the left, the lower edge shows the top of a light oak sideboard with a ceramic vase of bare branches and a stack of linen books at the far right. The wall above is completely empty and plain. No people, no animals, no pictures, no frames, no text."
- The repo was already cloned at /home/claude/inkwell-files on main, in step with origin; a normal push worked. add_repo and AskUserQuestion were not present; the approval question went out as plain text options.
- Gumroad draft amtacw (/l/vintage-winter-landscape-prints) created 19 Dec, about 06:36 UTC; one product creation used. Twenty drafts were waiting for approval after this run.

## Notes from the 20 Dec 2026 daily run
- Spreadsheet products, eighth one: scripts/runway_calculator.py builds the Freelance Savings Runway Calculator (argument "empty" for the blank copy, PREVIEW=1 for tab renders). scripts/verify_runway_calculator.py builds the sample, the blank and 12 stress files in ./vt, recalculates them in LibreOffice and checks them against plain Python arithmetic; it also fails on any formula without a check and on any banned character. It must print FAILURES 0 before listing. scripts/runwaycover.py makes both covers (generated from taxcover.py by text replacement).
- The verifier must round the way a spreadsheet does: ROUND works on the 15 digit value, so 255.89499999999998 becomes 255.90. Use Decimal("%.15g" % x), not Decimal(repr(x)), or random stress files fail on cent ties.
- Patterns worth reusing: a "covered" helper column per version (1 while every month so far ended at zero or above) makes months covered a plain SUM and the run out month an INDEX; a Row key column (ROW() when a row is filled, else 0) gives the first filled row with SMALL and the last with MAX; a side() helper draws the small summary table beside a list; an empty file should show empty cells, not "24 or more".
- Line chart in openpyxl: marker.symbol "none", smooth False, y_axis.scaling.min = 0 cuts the lines at zero so a projection that goes far below zero stays readable.
- Month names inside sentences: CHOOSE(MONTH(d),"Jan",...)&" "&YEAR(d), never TEXT().
- Spreadsheets done so far: invoice tracker, irregular income budget, project profit tracker, rate calculator, expense tracker, client and lead tracker, tax set aside calculator, savings runway calculator. Ideas left: yearly income dashboard, subscription and retainer tracker, time off and holiday pay planner.
- The repo was already cloned at /home/claude/inkwell-files in a detached HEAD with local main behind origin; git checkout main, git pull --ff-only origin main, then a normal push worked. add_repo and AskUserQuestion were not present; the approval question went out as plain text options.
- Gumroad draft djsbs (/l/freelance-savings-runway-calculator) created 20 Dec, about 09:35 UTC; one product creation used. Twenty one drafts were waiting for approval after this run.

## Notes from the 21 Dec 2026 daily run
- Planner systems, eighth one: scripts/first90_planner.py builds The First 90 Days Planner for new freelancers (4 PDFs, 52 pages). It subclasses L from launch_planner.py (which subclasses M, C, G and P), so keep all six files; it must print WARNINGS 0. It changes fp.SEC in place (clear and update) so every parent module sees the new sections. New reusable parts: plan3() draws three tall columns with printed tick items and empty tick lines under them, boxes() draws a grid of numbered boxes with chosen numbers tinted (fifty messages, ninety days), twoopts() draws the tinted box with two rows of printed choices, checkpoint() builds one review page from a list of prompts (used for day 30, 60 and 90).
- scripts/first90cover.py makes both covers (generated from launchcover.py by text replacement). The flat lay prompt with "all props on the far left edge only" and "the whole centre and the right two thirds completely empty" gave a usable background on the first try.
- A page title split as "To" and "day" reads as two words in the contents list; check how title and accent read together.
- Start up and legal products: no country's rules, "check the rules where you live" on every page that touches registering, invoices or tax, and no promise of clients or income.
- Planners done so far: freelancer weekly, focus (ADHD friendly), content, goal, client project, money and admin, product launch, first 90 days. Ideas left: daily planner pad, portfolio and case study planner, retainer and repeat client planner.
- The repo was already cloned at /home/claude/inkwell-files in a detached HEAD in step with origin; git checkout main, then a normal push worked. add_repo and AskUserQuestion were not present; the approval question went out as plain text options.
- Gumroad draft emhjkw (/l/first-90-days-planner) created 21 Dec, about 06:32 UTC; one product creation used. Twenty two drafts were waiting for approval after this run.

## Notes from the 22 Dec 2026 daily run
- Kids worksheet bundles, eighth one: scripts/placevalue.py builds Place Value Worksheets, Tens and Ones to 100 (Letter and A4, 74 pages, plus a JSON manifest). It subclasses DBook from division.py (which uses times_tables.py, addsub.py and numbers_1_20.py), so keep all five; it must print WARNINGS 0. scripts/verify_placevalue.py works every answer out again on its own, fails on any mark no check looked at, and must print FAILURES 0. scripts/placevaluecover.py makes both covers (generated from divisioncover.py by text replacement; pages rendered with pdftoppm -r 110 into a pages folder).
- Reusable parts in placevalue.py: blocks() draws base ten rods and cubes (bwu() gives the width); blocks_page(), teen_page() (two ten frames), ring_page(), tensobj_page() (strips of ten objects), drawblocks_page(), pvchart() and chart_page(), digit_page(), hchart_page() (hundred chart with holes), pieces_page(), fourways_page(), seqs_page() (counts on or back, any step), countpath_page(), sign_page() (takes '30+5' or '4{tens}2{ones}' on either side), blockcmp_page(), pick_page(), order2_page(), digits_page(), between_page(), nearer_page(), linefill_page(), arrow_page(), riddle_page(), wordsnum_page(), pvstory_page(), pvmachine_page(), colortens_page() (color by tens digit, ones digit or the answer of a sum); word(n) spells numbers to 100.
- Equations with two empty boxes have many answers unless the page says how to fill them (one digit in each box, or tens first and ones second); the verifier applies the same printed rule.
- A sign page whose sides hold words (4 tens 2 ones) needs one column, in two columns the type gets too small. A lead box with two lines of text under a big example needs about 124 points of height.
- Kids bundles done so far: telling time, numbers 1 to 20, shapes and patterns, alphabet, addition and subtraction, multiplication, division, place value. Ideas left: Arabic alphabet and words, measuring and comparing, money and coins, days, months and seasons, fractions for beginners, two digit addition and subtraction.
- The repo was already cloned at /home/claude/inkwell-files on main, in step with origin; a normal push worked. add_repo was not present.
- Gumroad draft ndbzka (/l/place-value-worksheets) created 22 Dec, about 06:40 UTC; one product creation used. Category education/math. Twenty three drafts were waiting for approval after this run.
