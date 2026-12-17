# The Product Launch Planner: a first digital product for freelancers, from idea to launch day and the ninety days after.
# Reuses class P (focus_planner.py), G (goal_planner.py), C (project_planner.py) and M (money_planner.py); keep all four files.
# Builds 4 PDFs (US Letter and A4, Monday and Sunday start) into /home/claude/book/out/launch/. Must print WARNINGS 0.
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import focus_planner as fp
import money_planner as mp
from focus_planner import INK, SOFT, LINE, HAIR, CORAL, TINT, TEAL, MUST, SAGE, NAVY, WHITE, FULL, WARN, sw, letter, A4
from money_planner import M

fp.NAME = 'The Product Launch Planner'
fp.PAGES = 52
fp.SEC = {'Start here': CORAL, 'Idea': NAVY, 'Offer': TEAL, 'Build': MUST, 'Audience': SAGE, 'Launch': CORAL, 'Week': TEAL,
          'After': MUST, 'Extras': NAVY}
SEC = fp.SEC


class L(M):
    def __init__(self, *a, **k):
        M.__init__(self, *a, **k)
        self.c.setTitle(fp.NAME + ' for Freelancers (' + self.tag + ')')
        self.c.setSubject('Undated planner for freelancers launching a first digital product, from idea to launch day. For personal use.')

    # start here ----------------------------------------------------
    def cover(self):
        c = self.c; m = self.m; W, H = self.W, self.H
        c.setFillColor(TINT); c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(CORAL); c.rect(0, H - 16, W, 16, stroke=0, fill=1)
        self.caps(m, H - 62, 'Inkwell and Co', col=INK, size=6.8)
        self.caps(W - m, H - 62, 'Undated, one set per product', right=True, col=INK, size=6.8)
        c.setFillColor(INK); c.setFont('Fr', 78)
        c.drawString(m - 4, H - 232, 'The Product'); c.drawString(m - 4, H - 312, 'Launch')
        if sw('The Product', 'Fr', 78) > self.w: WARN.append('cover title too wide ' + self.tag)
        c.setFillColor(CORAL); c.setFont('FrI', 78); c.drawString(m - 4, H - 392, 'Planner.')
        self.text(m, H - 434, 'For freelancers. A first digital product, idea to launch day.', 'FrI', 18.4, TEAL, maxw=self.w)
        self.hl(m, W - m, H - 462, col=INK, w=1.3)
        x = m
        for i, t in enumerate(['Choose it.', 'Build it.', 'Launch it.']):
            self.sq(x, H - 496, 9, [CORAL, MUST, TEAL][i]); x += 17
            x += self.text(x, H - 497, t, 'FrM', 15.5, INK) + 24
        secs = [('Idea', 'Idea list, scorecard, ask before you build', NAVY), ('Offer', 'Product on a page, smallest version, price', TEAL),
                ('Build', 'Build plan, thirty sessions, test buyers', MUST), ('Audience', 'Waitlist, warm up plan, launch emails', SAGE),
                ('Launch', 'Timeline, launch week, launch day, sales log', CORAL), ('Week', 'Build week, product session, check in', TEAL),
                ('After', 'Launch in numbers, review, ninety days after', MUST), ('Extras', 'Idea parking, notes, dot grid', NAVY)]
        y = H - 546; colw = self.w / 2
        for i, (a, b, col) in enumerate(secs):
            x = m + (i % 2) * colw; yy = y - (i // 2) * 44
            self.sq(x, yy - 1, 8, col)
            self.text(x + 18, yy - 1, a, 'FrM', 13.5, INK)
            self.text(x + 18, yy - 16, b, 'In', 8.9, SOFT, maxw=colw - 24)
        self.text(m, 62, '%d pages. %s, %s start. Print the pages you need, as many times as you like.' % (fp.PAGES, self.tag, FULL[self.days[0]]), 'In', 9.2, SOFT)
        self.text(m, 47, 'Copyright 2026 Inkwell and Co. For personal use. Please do not resell or share the file.', 'In', 9.2, SOFT)
        self.done()

    def howto(self):
        top = self.head('How to use', 'this planner', 'Start here', toc=False); m = self.m; w = self.w
        y = top - 12
        y = self.para(m, y, w, 'Most first products are never launched. The idea was rarely the problem. It kept growing, the build had no end date, '
                      'and nobody was told it was coming. This planner keeps the product small, gives the build a date and starts the telling early.',
                      'Fr', 13.4, 20, INK)
        y -= 16
        steps = [('Choose one idea and one buyer', 'Idea list, Idea scorecard and Ask before you build take you from many ideas to one that people want.'),
                 ('Cut it to the smallest useful version', 'Product on a page and The smallest version decide what is in, and what waits for later.'),
                 ('Set the launch date, then plan backwards', 'Launch timeline and Eight weeks turn the date into weeks. Build plan turns the weeks into tasks.'),
                 ('Tell people while you build', 'With Waitlist tracker, Warm up plan and Launch emails, launch day is not the first time anyone hears of it.'),
                 ('Look at the numbers afterwards', 'Launch in numbers and Launch review turn a first launch into a better second one.')]
        for i, (t, b) in enumerate(steps):
            self.text(m, y - 8, '%d' % (i + 1), 'FrI', 32, self.ac)
            self.text(m + 40, y, t, 'FrM', 14.5, INK)
            y = self.para(m + 40, y - 18, w - 40, b, 'In', 10.8, 15.5, SOFT) - 15 - (self.H - 792) / 8
        g = 14; cw = (w - g) / 2; bh = 104
        rh_ = [('Every work day', 'One session', 'Product session, tracker.'), ('Every week', 'Twenty minutes', 'Build week, check in.'),
               ('After the launch', 'One hour', 'Numbers, then review.')]
        yt = y + 2 - (self.H - 792) / 8; g3 = 12; bw = (w - 2 * g3) / 3; rhh = yt - (self.B + bh + 14) - 24
        self.label(m, yt - 4, 'A rhythm that is enough', col=INK)
        for i, (t1, t2, t3) in enumerate(rh_):
            x = m + i * (bw + g3); self.box(x, yt - 18 - rhh, bw, rhh)
            self.caps(x + 12, yt - 18 - 20, t1, size=6.8, col=INK)
            self.text(x + 12, yt - 18 - rhh / 2 - 8, t2, 'FrI', 15.5, self.ac, maxw=bw - 20)
            self.text(x + 12, yt - 18 - rhh + 13, t3, 'In', 9.2, SOFT, maxw=bw - 20)
        if rhh < 70: WARN.append('howto rhythm too short %s %.0f' % (self.tag, rhh))
        for i, (lab, txt) in enumerate([('Printing', 'Print at 100 percent or choose "fit to page". The margins leave room for a hole punch. '
                                         'The pages also work in any tablet app that lets you write on a PDF.'),
                                        ('Good to know', 'This planner organizes a launch. It cannot promise sales, and its planning sums are not '
                                         'forecasts. Selling online can bring tax duties, so check the rules where you live.')]):
            x = m + i * (cw + g); self.box(x, self.B, cw, bh, fill=TINT, col=TINT)
            self.label(x + 14, self.B + bh - 22, lab)
            yy = self.para(x + 14, self.B + bh - 40, cw - 28, txt, 'In', 9.8, 14, INK)
            if yy < self.B + 2: WARN.append('howto box overflow ' + self.tag)
        self.done()

    def contents(self):
        top = self.head('What is', 'inside', 'Start here', toc=False); m = self.m; w = self.w
        g = 30; cw = (w - g) / 2; lead = 13.6
        groups = []
        for s, t, n in self.toc:
            if not groups or groups[-1][0] != s: groups.append((s, []))
            groups[-1][1].append((t, n))
        heights = [24 + lead * len(g_[1]) + 8 for g_ in groups]
        split = min(range(1, max(2, len(groups))), key=lambda k: max(sum(heights[:k]), sum(heights[k:])))
        fh = 92
        if max(sum(heights[:split]), sum(heights[split:])) - 12 > top - 8 - self.B - fh - 8: WARN.append('contents overflow ' + self.tag)
        pg = {t: n for _, t, n in self.toc}
        self.box(m, self.B, w, fh, fill=TINT, col=TINT)
        self.label(m + 14, self.B + fh - 20, 'Find your page fast', col=INK)
        find = [('I have too many ideas', 'Idea scorecard'), ('The product keeps growing', 'The smallest version'), ('What should it cost?', 'Price it'),
                ('Nobody knows about it yet', 'Warm up plan'), ('The launch is next week', 'The day before'), ('Was it worth it?', 'Launch in numbers')]
        fg = 18; fw = (w - 28 - 2 * fg) / 3
        for i, (a_, b_) in enumerate(find):
            x = m + 14 + (i % 3) * (fw + fg); yy = self.B + fh - 39 - (i // 3) * 30
            self.text(x, yy, a_, 'FrI', 10.8, INK, maxw=fw)
            tw = self.text(x, yy - 12.5, b_, 'In', 8.8, SOFT)
            self.text(x + fw, yy - 12.5, '%02d' % pg.get(b_, 0), 'FrI', 10, self.ac, right=True)
            if tw + 16 > fw: WARN.append('find too wide: ' + b_ + ' ' + self.tag)
            if self.toc and b_ not in pg: WARN.append('find missing: ' + b_)
        col = 0; y = top - 8
        for gi, (s, items) in enumerate(groups):
            if gi == split: col = 1; y = top - 8
            x = m + col * (cw + g)
            self.sq(x, y - 1.5, 7, SEC[s])
            self.caps(x + 14, y - 1, s, size=7.4, col=INK)
            self.hl(x, x + cw, y - 9, col=INK, w=0.9)
            y -= 24
            for t, n in items:
                self.text(x, y, t, 'In', 10.4, INK, maxw=cw - 24); self.text(x + cw, y, '%02d' % n, 'FrI', 11, SEC[s], right=True)
                y -= lead
            y -= 8
        self.done()

    # helpers -------------------------------------------------------
    def threecols(self, top, yb, cols, step=27):
        """Three tall columns with a colored square, a caps heading, an italic hint and tick lines."""
        m = self.m; g = 16; cw = (self.w - 2 * g) / 3
        for i, (lab, hint, col) in enumerate(cols):
            x = m + i * (cw + g)
            self.sq(x, top - 10, 8, col); self.caps(x + 15, top - 9, lab, size=8, col=INK, maxw=cw - 16)
            self.hl(x, x + cw, top - 17, col=INK, w=1.0)
            self.text(x, top - 33, hint, 'FrI', 10.2, SOFT, maxw=cw)
            y = top - 60
            while y > yb + 4:
                self.check(x, y); self.hl(x + 20, x + cw, y); y -= step

    def timeline(self, top, yb, rows):
        """Rows with a bold label, an italic hint, a writing line, a date field and a tick box."""
        m = self.m; w = self.w; rh = (top - yb) / len(rows)
        for i, (a, b) in enumerate(rows):
            y = top - i * rh
            self.hl(m, m + w, y, col=INK, w=1.2 if i == 0 else 0.7)
            self.sq(m, y - 23, 8, self.ac if i < len(rows) - 2 else TEAL)
            tw = self.text(m + 16, y - 24, a, 'FrM', 13.2, INK)
            self.text(m + 16 + tw + 12, y - 24, b, 'FrI', 10.2, SOFT, maxw=w - 16 - tw - 12)
            ly = y - rh + 12
            self.hl(m + 16, m + w - 168, ly)
            lw = self.caps(m + w - 152, ly + 2, 'Date', size=6.6, col=INK); self.hl(m + w - 152 + lw + 6, m + w - 30, ly, col=INK)
            self.check(m + w - 14, ly - 1, 14)
        self.hl(m, m + w, top - len(rows) * rh, col=INK, w=1.2)
        if rh < 50: WARN.append('timeline rows tight p%d %s %.0f' % (self.n, self.tag, rh))

    # idea ----------------------------------------------------------
    def why(self):
        top = self.head('Why a product,', 'why now', 'Idea', 'Ten minutes before anything else. The answers decide how big the product should be and how much time it may take.')
        y = self.fields(top - 2, [('Today', .26), ('Hours a week I can give', .42), ('How many weeks', .32)]) - 4
        yb = self.strip('In one sentence: what I want this product to do for me')
        self.grid(y, yb, [('Why I want a product', 'Income between projects, fewer calls, a new skill'), ('Why now', 'What changed, or what I am tired of'),
                          ('What it must not cost me', 'Client work, sleep, savings'), ('What would make me glad I tried', 'Even if sales are small')])
        self.done()

    def know(self):
        top = self.head('What I', 'already know', 'Idea', 'A good first product is usually something you already do for clients, packed so that people can use it without you.')
        yb = self.note('What you explain to every new client is a product waiting to be written down.')
        self.table(top, [('What clients ask me for, again and again', .46), ('How I solve it', .34), ('Product', .20)], yb=yb, rh=34, checkcol=2)
        self.done()

    def ideas(self):
        top = self.head('Idea', 'list', 'Idea', 'Write every idea down, good or not. Templates, guides, checklists, presets, a short course, a toolkit. Choose later.')
        yb = self.note('Ten ideas on paper are easier to judge than one idea in your head.')
        self.table(top, [('Idea', .32), ('Who it is for', .26), ('Format', .20), ('I would use it', .22)], yb=yb, rh=30, checkcol=3)
        self.done()

    def scorecard(self):
        top = self.head('Idea', 'scorecard', 'Idea', 'Take your best five ideas. Give each a score from 1 to 5 in every column, then add up the row. Be strict.')
        y = self.table(top, [('Idea', .30), ('People ask', .14), ('They pay', .14), ('Thirty days', .14), ('I enjoy it', .14), ('Total', .14)], rows=5, rh=40)
        y -= 14
        m = self.m; w = self.w; g = 12; n = 4; bw = (w - g * (n - 1)) / n; bh = 74
        for i, (a, b1, b2) in enumerate([('People ask', 'I am asked for this', 'without offering it'), ('They pay', 'People already buy', 'something like it'),
                                         ('Thirty days', 'I can finish a first', 'version in a month'), ('I enjoy it', 'I will still like it', 'after the launch')]):
            x = m + i * (bw + g); self.box(x, y - bh, bw, bh, fill=TINT, col=TINT)
            self.caps(x + 11, y - 19, a, size=6.8, col=INK, maxw=bw - 18)
            self.text(x + 11, y - 40, b1, 'FrI', 10, INK, maxw=bw - 16); self.text(x + 11, y - 54, b2, 'FrI', 10, INK, maxw=bw - 16)
        y -= bh + 16
        yb = self.strip('The idea I choose, and the date I decided')
        self.grid(y, yb, [('What the winner has', 'That the others do not'), ('What worries me about it', 'And how I could find out fast')])
        self.done()

    def ask(self):
        top = self.head('Ask before', 'you build', 'Idea', 'Talk to five people who could be buyers. Ask about the problem, not about your idea. Write down their words exactly.')
        yb = self.note('If nobody has tried to solve it yet, it may not hurt enough to pay for.')
        self.table(top, [('Who', .16), ('How they describe the problem', .34), ('What they tried', .26), ('Paid for it', .12), ('Wants it', .12)],
                   rows=5, rh=(top - 22 - yb) / 5, checkcol=[3, 4])
        self.done()

    def buyer(self):
        top = self.head('The one', 'buyer', 'Idea', 'One real person is easier to write for than a crowd. Think of someone you talked to and fill this in about them.')
        yb = self.strip('Their problem, in the exact words they used')
        self.grid(top, yb, [('Who they are', 'Work, experience, a normal week'), ('Where they are stuck', 'The moment they notice the problem'),
                           ('What they have tried', 'And why it did not work'), ('What they want instead', 'The result, not the product'),
                           ('Where they spend time', 'Sites, groups, newsletters, events'), ('What would make them hesitate', 'Price, time, trust')])
        self.done()

    # offer ---------------------------------------------------------
    def onepage(self):
        top = self.head('Product on', 'a page', 'Offer', 'If the product does not fit on this page yet, it is not clear enough to build. Come back and rewrite as often as you need.')
        y = self.fields(top - 2, [('Working name', .58), ('Format', .42)]) - 4
        yb = self.strip('The promise: after this, the buyer can')
        self.grid(y, yb, [('Who it is for', 'One line'), ('Who it is not for', 'Saying no builds trust'),
                          ('What they get', 'Files, pages, lessons'), ('What the buyer needs to use it', 'Software, skill level, time'),
                          ('How they get it', 'Download, link, email'), ('How I will know it works', 'What a test buyer can do after')])
        self.done()

    def inside(self):
        top = self.head('Product', 'outline', 'Offer', 'Each part should let the buyer do one thing they could not do before. If a part does not, leave it out.')
        yb = self.note('Write the result first, then the part. It keeps the filler out.')
        self.table(top, [('No.', .08), ('Part', .32), ('After it, the buyer can', .46), ('Made', .14)], yb=yb, rh=32, checkcol=3)
        self.done()

    def smallest(self):
        top = self.head('The smallest', 'version', 'Offer', 'Sort every part and every extra into one of three columns. Only the first column is built before the launch.')
        yb = self.note('A small product that is finished helps more people than a big one that is not.')
        self.threecols(top - 2, yb, [('Must be in', 'The promise fails without it', CORAL), ('Later version', 'Good, but it can wait', MUST),
                                     ('Not in this product', 'Another product, or never', NAVY)])
        self.done()

    def naming(self):
        top = self.head('Name and', 'promise', 'Offer', 'A clear name beats a clever one. Say what it is and who it is for, in words a buyer would type into a search box.')
        y = self.table(top, [('Name idea', .40), ('Says what it is', .20), ('Says who for', .20), ('Easy to say', .20)], rows=6, rh=30, checkcol=[1, 2, 3])
        yb = self.strip('The name I choose')
        self.grid(y - 16, yb, [('One sentence promise, first try', None), ('Shorter', 'Cut every word that is not needed'),
                               ('Words buyers search for', 'From Ask before you build'), ('What I will not claim', 'Results I cannot stand behind')])
        self.done()

    def price(self):
        top = self.head('Price', 'it', 'Offer', 'Seven lines, top to bottom. The last two are planning sums to show the size of the job. They are not a forecast.')
        sh = 62
        self.lettered(top, self.B + sh + 16, [
            ('A', 'What similar products cost', 'The lowest and the highest I found', False),
            ('B', 'What it saves the buyer', 'Hours, money or mistakes', False),
            ('C', 'My launch price', 'A number I can say without flinching', False),
            ('D', 'My price after the launch', 'The same as C or higher', False),
            ('E', 'What I hope this launch brings in', 'Before fees', False),
            ('F', 'Sales I need for that', 'E divided by C', True),
            ('G', 'Visitors I need for that', 'F times 50, if two in a hundred buy', True)])
        self.stats(self.B + sh, ['Fee on each sale', 'What I keep per sale', 'A price to test next time'], h=sh)
        self.done()

    def goals(self):
        top = self.head('Launch', 'goals', 'Offer', 'Three levels, so that the launch is not simply a pass or a fail. Write them before you know any numbers.')
        y = self.table(top, [('Level', .16), ('Sales', .14), ('Income', .18), ('What it would mean for me', .52)], rows=3, rh=40, first=['Good', 'Better', 'Best'])
        yb = self.strip('If sales are slow in the first two days, I will')
        self.grid(y - 16, yb, [('Goals that are not money', 'Finish it, learn how, a buyer I do not know'),
                               ('I will call it a success if', 'One sentence'),
                               ('What I will count', 'Sign ups, visitors, sales, replies'), ('What I will ignore', 'Likes, other people, the first hour')])
        self.done()

    def sell(self):
        top = self.head('Where I', 'will sell it', 'Offer', 'Compare two or three places, choose one and stop looking. You can always move later.')
        y = self.table(top, [('Shop or platform', .28), ('Fee on a sale', .18), ('Pays me', .16), ('Handles sales tax', .22), ('My pick', .16)],
                       rows=4, rh=32, checkcol=[3, 4])
        yb = self.note('Selling to other countries can bring tax duties. Check the rules where you live.')
        setup = ['Account opened and payout details added', 'Product page written', 'Cover image and previews uploaded', 'Files uploaded and named clearly',
                 'Price and currency set', 'Message after purchase written']
        test = ['Bought it myself at a test price', 'Download opened on a phone', 'Download opened on a computer', 'Receipt email read from top to bottom',
                'Every link on the page clicked', 'A friend found the buy button unaided']
        self.twolists(y - 18, yb, ('Set up the shop', setup, TEAL), ('Test it as a buyer', test, CORAL))
        self.done()

    # build ---------------------------------------------------------
    def buildplan(self):
        top = self.head('Build', 'plan', 'Build', 'Milestones, not tasks. Each one is something finished that you could show to another person.')
        y = self.fields(top - 2, [('Launch date', .34), ('Build must end on', .36), ('Weeks I have', .30)]) - 4
        yb = self.note('Leave one empty week before the launch. Something will need it.')
        self.table(y, [('Milestone', .40), ('Finished means', .30), ('By', .16), ('Done', .14)], yb=yb, rh=32, checkcol=3,
                   first=['Outline fixed', 'First rough version', 'Sent to test buyers', 'Fixes made', 'Final files exported', 'Shop page ready'])
        self.done()

    def tasks(self):
        top = self.head('Build', 'tasks', 'Build', 'Break each milestone into tasks of two hours or less. Guess the time, then double it. That is the honest number.')
        self.table(top, [('Task', .42), ('Milestone', .22), ('Hours', .12), ('Day', .12), ('Done', .12)], yb=self.B, rh=28, checkcol=4, total='Hours in all')
        self.done()

    def thirty(self):
        top = self.head('Thirty', 'sessions', 'Build', 'One box for each time you sit down and work on the product. Write the date in the box. Short sessions count.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('I work on it at', .36), ('For at least', .30), ('Where', .34)]) - 6
        yb = self.note('Missed a day? Color the next box. The count matters more than the streak.')
        cols = 6; rows = 5; g = 8; bw = (w - g * (cols - 1)) / cols; bh = (y - yb - g * (rows - 1)) / rows
        for k in range(30):
            x = m + (k % cols) * (bw + g); yy = y - (k // cols) * (bh + g)
            last = (k + 1) % 10 == 0
            self.box(x, yy - bh, bw, bh, r=6, fill=TINT if last else None)
            self.text(x + 9, yy - 22, '%d' % (k + 1), 'FrI', 15, self.ac if last else SOFT)
            self.hl(x + 9, x + bw - 9, yy - bh + 12, col=LINE)
        if bh < 50: WARN.append('thirty boxes short %s %.0f' % (self.tag, bh))
        self.done()

    def testers(self):
        top = self.head('Test', 'buyers', 'Build', 'Three to five people who fit The one buyer. Give it to them free and ask them to use it, not to like it.')
        yb = self.note('Ask what was unclear and what they skipped. Praise will not help you fix anything.')
        self.table(top, [('Name', .20), ('Sent on', .12), ('Used it', .11), ('What they said', .31), ('May quote', .13), ('Thanked', .13)],
                   yb=yb, rh=44, checkcol=[2, 4, 5])
        self.done()

    def sorter(self):
        top = self.head('Feedback', 'sorter', 'Build', 'Every comment from a test buyer goes into one box. Only the first box has to be empty before the launch.')
        yb = self.strip('The one change that will help the most buyers')
        self.grid(top, yb, [('Fix before the launch', 'It is wrong, broken or confusing'), ('Fix in the next version', 'Useful, but not urgent'),
                           ('Leave as it is', 'One opinion, or outside the promise'), ('Words to quote', 'With their permission')], checks=True)
        self.done()

    def salespage(self):
        top = self.head('Sales page', 'outline', 'Build', 'Seven blocks in the order a buyer reads them. Draft each in a line or two here, then write the page.')
        self.numrows(top, self.B, [('Headline', 'What it is and who it is for'), ('The problem', 'In the words buyers used'),
                                   ('The promise', 'What they can do after'), ('What is inside', 'Each part and its result'),
                                   ('For you, not for you', 'Who should buy and who should not'), ('Price', 'What it costs and how they get it'),
                                   ('Questions', 'The three you are asked most')])
        self.done()

    def onsale(self):
        top = self.head('Ready to', 'sell', 'Build', 'The last check of the product itself. Do it on a different day from the day you finished.')
        yb = self.strip('What is still open, and who will check it once more')
        prod = ['Every file opens on another device', 'Spelling checked by someone else', 'File names are clear and in order', 'A short start page says what to do first',
                'My contact details are inside', 'Terms of use are stated plainly']
        page = ['Says who it is for in the first lines', 'Shows the inside, not only the cover', 'Lists exactly what the buyer gets', 'Says what software is needed',
                'Says what happens after paying', 'Makes no claim I cannot stand behind']
        self.twolists(top - 4, yb, ('The product', prod, MUST), ('The page', page, TEAL))
        self.done()

    # audience ------------------------------------------------------
    def places(self):
        top = self.head('Where my', 'buyers are', 'Audience', 'Two places done well beat six done badly. Choose where your buyer already spends time, not where you feel you should be.')
        y = self.table(top, [('Place', .22), ('Who is there', .26), ('What I will share', .32), ('How often', .20)], rows=5, rh=36)
        yb = self.note('An email list is the one audience that no platform can take away.')
        self.grid(y - 16, yb, [('My two main places', 'And why these'), ('Places I will leave for now', 'So I stop feeling bad about them')])
        self.done()

    def waitlist(self):
        top = self.head('Waitlist', 'tracker', 'Audience', 'A simple page with one promise and one sign up box. Count once a week and write down what you did that week.')
        y = self.fields(top - 2, [('Waitlist opened on', .40), ('Sign up page', .60)]) - 4
        sh = 62
        self.stats(self.B + sh, ['On the list at launch', 'Best week', 'What brought the most'], h=sh)
        self.table(y, [('Week of', .16), ('New', .12), ('Total', .12), ('What I did that week', .38), ('Worth repeating', .22)], yb=self.B + sh + 16,
                   rh=31, checkcol=4)
        self.done()

    def warmup(self):
        top = self.head('Warm up', 'plan', 'Audience', 'Four weeks of telling people what you are making, before you ask anyone to buy. One box per week, three things each.')
        yb = self.note('Show the work in progress. People buy more easily from someone they watched build.')
        self.grid(top, yb, [('Four weeks to go: the problem', 'Stories, questions, what you see go wrong'),
                           ('Three weeks to go: the making', 'A page, a screen, a choice you made'),
                           ('Two weeks to go: the proof', 'A test buyer, a before and after'),
                           ('One week to go: the date', 'When, how much, who it is for')], checks=True)
        self.done()

    def tell(self):
        top = self.head('People', 'to tell', 'Audience', 'Past clients, friends in your field, newsletter writers, group hosts. Ask each one in person. It is not begging.')
        yb = self.note('Make it easy: send two sentences and a link they can pass on as they are.')
        self.table(top, [('Name', .22), ('How we know each other', .28), ('What I ask for', .22), ('Asked', .09), ('Did it', .09), ('Thanked', .10)],
                   yb=yb, rh=30, checkcol=[3, 4, 5])
        self.done()

    def emails(self):
        top = self.head('Launch', 'emails', 'Audience', 'Six short emails are enough for a first launch. Write them all before the doors open, while you are calm.')
        y = self.table(top, [('Email', .20), ('Day', .09), ('Subject line', .43), ('Written', .13), ('Set to send', .15)], rows=6, rh=34, checkcol=[3, 4],
                       first=['It is coming', 'Doors are open', 'What is inside', 'Your questions', 'A buyer story', 'Last day'])
        yb = self.note('One email, one point, one link. Send the last day email. It often does the most.')
        self.grid(y - 16, yb, [('Every email has', 'Who it is for, one link, a real reply address'), ('Sending from', 'Tool, list, the time of day')])
        self.done()

    def words(self):
        top = self.head('Words for', 'launching', 'Audience', 'Borrow these, change the parts in brackets, and send before you can overthink it.')
        self.scriptpage(top, [('Telling people it is coming', 'For the last [weeks] weeks I have been making [product] for [buyer]. It opens on [date]. If you want to hear first, the list is here: [link].'),
                              ('Asking someone to share', 'I made [product] for [buyer]. I think some of your readers have this problem. Would you share it on [date]? Here are two sentences you can use as they are.'),
                              ('Asking a test buyer for a quote', 'Thank you for testing [product]. May I quote what you said about [point] on the page, with your first name and what you do? Say no freely.'),
                              ('The last day', 'The launch price of [price] for [product] ends tonight at [time]. After that it is [new price]. Everything inside is listed here: [link].'),
                              ('Is it right for me?', 'It fits if you [situation]. It is not for you if you [situation]. If you are unsure, tell me what you are working on and I will say plainly.')])
        self.done()

    # launch --------------------------------------------------------
    def ltimeline(self):
        top = self.head('Launch', 'timeline', 'Launch', 'Start from the launch date and work backwards. The hints show a usual order. Write your own plan on the lines.')
        self.timeline(top, self.B, [('Six weeks to go', 'Outline fixed, build plan written'), ('Five weeks to go', 'Building, first post about it'),
                                    ('Four weeks to go', 'Waitlist open, test buyers invited'), ('Three weeks to go', 'Feedback in, sales page drafted'),
                                    ('Two weeks to go', 'Shop set up, launch emails written'), ('One week to go', 'Test purchase done, date announced'),
                                    ('Launch week', 'Doors open, daily email or post'), ('The week after', 'Thank buyers, numbers, review')])
        self.done()

    def calendar(self):
        top = self.head('Eight', 'weeks', 'Launch', 'The whole launch on one page. Mark build days, test buyers, emails, the opening day and the last day.')
        m = self.m; w = self.w; lw_ = 62; cw = (w - lw_) / 7; rows = 8
        self.caps(m, top - 12, 'Week of', size=6.9, col=INK)
        for i, d in enumerate(self.days):
            self.caps(m + lw_ + i * cw + 5, top - 12, d, size=7.2, col=INK)
        gy = top - 20; rh = (gy - self.B) / rows
        self.c.setStrokeColor(INK); self.c.setLineWidth(1.0); self.c.roundRect(m + lw_, gy - rows * rh, w - lw_, rows * rh, 7, stroke=1, fill=0)
        for r in range(rows):
            if r: self.hl(m + lw_, m + w, gy - r * rh, col=LINE)
            self.hl(m, m + lw_ - 10, gy - r * rh - 26, col=INK)
        for i in range(1, 7): self.vl(m + lw_ + i * cw, gy - rows * rh, gy, col=LINE)
        self.done()

    def lweek(self):
        top = self.head('Launch', 'week', 'Launch', 'Seven days from open to close. Decide every email and post now, so that during the week you only press send.')
        y = self.table(top, [('Day', .11), ('Date', .12), ('Email', .25), ('Post', .25), ('One more thing', .27)], rows=7, rh=34,
                       first=['Day 1', 'Day 2', 'Day 3', 'Day 4', 'Day 5', 'Day 6', 'Day 7'])
        self.grid(y - 16, self.B, [('Before the doors open', 'The last checks'), ('On the last day', 'Reminder, thanks, new price')], checks=True)
        self.done()

    def daybefore(self):
        top = self.head('The day', 'before', 'Launch', 'One calm hour with this page. Tick the four lists, write down what is still open, then stop for the day.')
        y = self.fields(top - 2, [('Launch date', .5), ('Doors open at', .5)]) - 6
        Lg = [('Product', ['Final files are the ones uploaded', 'Test purchase worked today', 'Download opens on a phone']),
              ('Page', ['Price and currency are right', 'Every link clicked once more', 'Buy button found in five seconds'])]
        Rg = [('Telling', ['Launch email set to send', 'First post written and saved', 'People who will share reminded']),
              ('Me', ['Diary clear for launch morning', 'Reply to buyers drafted', 'A treat planned, whatever happens'])]
        self.tickpage(y, Lg, Rg, 'Still open', 'Can wait until after')
        self.done()

    def launchday(self):
        top = self.head('Launch', 'day', 'Launch', 'Open the doors, tell people, then answer whoever writes. Keep this page next to you and leave the numbers until evening.')
        m = self.m; w = self.w; g = 18; cw = (w - g) * 0.5; rw = w - g - cw; sh = 62
        y = self.fields(top - 2, [('Date', .30), ('Doors open at', .36), ('Price today', .34)]) - 4
        yb = self.B + sh + 16
        items = ['Buy the product once more', 'Open the doors', 'Send the launch email', 'Post in my two main places', 'Write to the people who will share',
                 'Answer every message', 'Thank the first buyer by name', 'Stop at the time I set']
        self.sq(m, y - 9, 8); self.caps(m + 15, y - 8, 'In this order', size=8, col=INK); self.hl(m, m + cw, y - 16, col=INK, w=1.0)
        self.checklist(m, y - 22, cw, items, ybot=yb, size=10.4, step=min(30, (y - 22 - yb) / 9.2))
        x = m + cw + g; th = (y - yb - 12) * 0.5
        self.lbox(x, y, rw, th, 'Sales tally', hint='One stroke for each sale', lines=False, fill=TINT)
        self.lbox(x, y - th - 12, rw, y - yb - th - 12, 'Questions that came in', hint='Add the answers to the page tonight', step=26)
        self.stats(self.B + sh, ['Sales today', 'Income today', 'I stopped work at'], h=sh)
        self.done()

    def saleslog(self):
        top = self.head('Daily', 'sales log', 'Launch', 'One row for each day the launch is open, filled in at the same time every evening. Then close the tab.')
        yb = self.note('Many launches are quiet in the middle and busier at the end. A slow day is not a verdict.')
        self.table(top, [('Day', .09), ('Date', .12), ('Visitors', .13), ('Sales', .11), ('Income', .15), ('What I did that day', .40)], yb=yb, rh=31,
                   total='Launch total')
        self.done()

    def questions(self):
        top = self.head('Questions', 'buyers ask', 'Launch', 'Every question is a gap on the sales page. Answer the person, then add the answer where the next buyer will see it.')
        yb = self.note('Asked twice? It belongs on the page, near the top.')
        self.table(top, [('Question', .34), ('My answer', .40), ('How often', .13), ('On page', .13)], yb=yb, rh=42, checkcol=3)
        self.done()

    def breaks(self):
        top = self.head('If something', 'breaks', 'Launch', 'Decide now what you will do, while nothing is wrong. On launch day you only have to follow your own instructions.')
        y = self.table(top, [('If this happens', .30), ('I will', .46), ('Who can help', .24)], rows=7, rh=38,
                       first=['The checkout fails', 'A file will not open', 'A link is wrong', 'An email goes out twice', 'Someone asks for a refund',
                              'Nobody buys on day one', ''])
        yb = self.note('A fast, friendly fix is remembered longer than the fault.')
        self.grid(y - 16, yb, [('My refund rule', 'Write it once, apply it to everyone'), ('Where I will say sorry', 'Email, page, post')])
        self.done()

    # week ----------------------------------------------------------
    def pweek(self):
        top = self.head('Build', 'week', 'Week'); m = self.m; w = self.w
        y = self.fields(top - 2, [('Week of', .36), ('Weeks to launch', .30), ('Product hours', .34)]) - 2
        ph = 112
        self.box(m, y - ph, w, ph, fill=TINT)
        self.label(m + 14, y - 20, 'Three things that move the product this week', maxw=w - 28)
        for k in range(3):
            yy = y - 46 - k * 26
            self.text(m + 14, yy - 4, '%d' % (k + 1), 'FrI', 19, self.ac); self.hl(m + 36, m + w - 14, yy - 4, col=INK)
        y -= ph + 12
        dw = 92; half = (w - dw) / 2
        self.caps(m + dw, y - 2, 'Client work', size=6.8, col=INK); self.caps(m + dw + half + 12, y - 2, 'Product work', size=6.8, col=self.ac)
        y -= 8; rh = (y - self.B) / 7
        for i, d in enumerate(self.days):
            yy = y - i * rh
            self.hl(m, m + w, yy, col=INK, w=1.2 if i == 0 else 0.7)
            self.text(m, yy - rh / 2 - 5, FULL[d], 'FrM', 13.5, INK, maxw=dw - 6)
            self.hl(m + dw, m + dw + half - 6, yy - rh / 2 - 7)
            self.vl(m + dw + half + 6, yy - rh + 7, yy - 7, col=HAIR)
            self.check(m + dw + half + 12, yy - rh / 2 - 7)
            self.hl(m + dw + half + 34, m + w, yy - rh / 2 - 7, col=LINE)
        self.hl(m, m + w, y - 7 * rh, col=INK, w=1.2)
        self.done()

    def session(self):
        top = self.head('Product', 'session', 'Week', 'For each block of time you give the product. Decide the one step before you sit down, and stop when it is done.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('Date', .30), ('From', .22), ('To', .22), ('Session no.', .26)]) - 2
        oh = 112
        self.box(m, y - oh, w, oh, fill=TINT)
        self.label(m + 16, y - 22, 'The one step for this session')
        self.text(m + 16, y - 39, 'Small enough to finish. Something I could show to another person.', 'FrI', 10.6, SOFT, maxw=w - 32)
        self.check(m + 16, y - oh + 24, 20); self.hl(m + 48, m + w - 16, y - oh + 24, col=INK, w=0.9)
        y -= oh + 22
        self.label(m, y, 'If there is time left'); y -= 6
        for k in range(3):
            y -= 30; self.check(m, y); self.hl(m + 22, m + w, y)
        y -= 30
        g = 14; cw = (w - g) / 2; fh = 46; h = y - self.B - fh - 10
        self.lbox(m, y, cw, h, 'Where I stopped', hint='So the next session starts in one minute', step=28)
        self.lbox(m + cw + g, y, cw, h, 'Not now', hint='Ideas that tried to make it bigger', step=28)
        self.field(m, self.B + 14, 'Next session on', w * 0.44)
        self.field(m + w * 0.56, self.B + 14, 'Box colored on Thirty sessions', w * 0.44)
        self.done()

    def checkin(self):
        top = self.head('Weekly', 'check in', 'Week', 'Ten minutes at the end of the week. Honest, short and kind.'); m = self.m; w = self.w
        sh = 78
        self.grid(top, self.B + sh + 14, [('What got finished', 'Things I could show someone'), ('What got in the way', None),
                                         ('What I told people this week', 'Posts, emails, conversations'), ('One change for next week', None)])
        self.box(m, self.B, w, sh, fill=TINT, col=TINT)
        self.label(m + 14, self.B + sh - 24, 'Product hours done', col=INK)
        self.options(m + 150, self.B + sh - 26, ['None', 'Some', 'Most', 'All of them'], w - 164)
        self.label(m + 14, self.B + 20, 'The launch date', col=INK)
        self.options(m + 150, self.B + 18, ['On track', 'Tight', 'Needs to move'], w - 164)
        self.done()

    def decisions(self):
        top = self.head('Decisions', 'log', 'Week', 'Name, price, format, date. Write each decision down once, with the reason, so you do not make it again next week.')
        yb = self.note('A decision can be reopened after the launch. Until then it stands.')
        self.table(top, [('Date', .12), ('I decided', .36), ('Because', .38), ('Look again', .14)], yb=yb, rh=34)
        self.done()

    # after ---------------------------------------------------------
    def numbers(self):
        top = self.head('Launch in', 'numbers', 'After', 'Seven figures, taken from your shop and your logs and not from memory. Fill it in the day after the launch closes.')
        sh = 62
        self.lettered(top, self.B + sh + 16, [
            ('A', 'People who saw the page', 'Visitors during the launch', False),
            ('B', 'Sales', 'The total of the Daily sales log', False),
            ('C', 'Buyers in every hundred visitors', 'B divided by A, times 100', True),
            ('D', 'Income', 'Before fees', False),
            ('E', 'Fees, tools and other costs', 'Everything this product made me pay', False),
            ('F', 'What the launch earned', 'D minus E', True),
            ('G', 'Hours I put in', 'Build tasks, sessions, launch week', False)])
        self.stats(self.B + sh, ['Earned per hour so far', 'Best day', 'Against my launch goals'], h=sh)
        self.done()

    def sources(self):
        top = self.head('Where sales', 'came from', 'After', 'One row for each place you told people. Most shops show where buyers clicked from. Where you cannot tell, write a guess and say so.')
        yb = self.note('Put next time into the two rows that worked. Drop the rest without guilt.')
        self.table(top, [('Where I told people', .30), ('Visitors', .14), ('Sales', .12), ('Income', .16), ('Effort', .14), ('Again', .14)], yb=yb, rh=32,
                   checkcol=5, total='Total')
        self.done()

    def review(self):
        top = self.head('Launch', 'review', 'After', 'An hour in the week after the launch, with Launch in numbers next to you. Skip the blame and look for the pattern.')
        yb = self.strip('The one thing I will do differently next time')
        self.grid(top, yb, [('What worked', 'Keep doing it'), ('What did not', 'And what I think the reason was'),
                           ('What surprised me', 'A buyer, a question, a day'), ('What buyers said', 'In their words'),
                           ('What I would cut', 'Work that changed nothing'), ('What I am proud of', 'Whatever the numbers say')])
        self.done()

    def quotes(self):
        top = self.head('Buyer', 'words', 'After', 'Write to every buyer a week after they bought and ask how it went. Keep what they say here, and ask before you quote.')
        yb = self.note('A quote with a first name and a job is worth more than five stars.')
        self.table(top, [('Buyer', .20), ('What they said', .46), ('Asked', .10), ('May quote', .12), ('On page', .12)], yb=yb, rh=44, checkcol=[2, 3, 4])
        self.done()

    def support(self):
        top = self.head('Support and', 'refunds', 'After', 'Every question, problem and refund in one place. Three rows about the same thing mean the product or the page needs a fix.')
        self.table(top, [('Date', .12), ('Buyer', .18), ('What happened', .30), ('What I did', .28), ('Closed', .12)], yb=self.B, rh=31, checkcol=4)
        self.done()

    def ninety(self):
        top = self.head('Ninety days', 'after', 'After', 'A product earns after the launch only if people keep finding it. Three small jobs a month are enough to keep it alive.')
        y = self.fields(top - 2, [('Launch closed on', .5), ('Price now', .5)]) - 4
        yb = self.note('Choose one way to be found and keep at it for the full ninety days.')
        self.grid(y, yb, [('Month one', 'Fix, thank, collect quotes'), ('Month two', 'One new way to be found'), ('Month three', 'Improve, bundle or move on')],
                  cols=3, checks=True)
        self.done()

    def monthly(self):
        top = self.head('Product', 'by month', 'After', 'One row per month after the launch, with the one thing you changed. In a year this page shows what made a difference.')
        sh = 62; yb = self.B + sh + 16
        self.table(top, [('Month', .18), ('Visitors', .13), ('Sales', .11), ('Income', .15), ('What I changed that month', .43)], rows=12,
                   rh=(top - 22 - yb) / 13, total='Year')
        self.stats(self.B + sh, ['Best month', 'Sales in all', 'Income in all'], h=sh)
        self.done()

    def nextp(self):
        top = self.head('Next version,', 'next product', 'After', 'Decide with the numbers and the buyer words in front of you, not in the tired week after the launch.')
        yb = self.strip('My decision, and the date I will start')
        self.grid(top, yb, [('Buyers asked for', 'From Buyer words and Support'), ('Version two would add', 'From The smallest version'),
                           ('A product for the same buyer', 'Their next problem'), ('What I would price differently', None),
                           ('What I can reuse', 'Pages, emails, the list, this planner'), ('What I will not do again', None)])
        self.done()

    # extras --------------------------------------------------------
    def parking(self):
        top = self.head('Idea', 'parking', 'Extras', 'Every good idea that arrives in the middle of the build goes here, with the date. Then go back to the task.')
        yb = self.note('A parked idea is not lost. It is only not allowed to delay the launch.')
        self.table(top, [('Date', .12), ('Idea', .50), ('For', .24), ('Used', .14)], yb=yb, rh=30, checkcol=3)
        self.done()

    def build(self):
        self.n = 1; self.cover(); self.howto(); self.contents()
        self.why(); self.know(); self.ideas(); self.scorecard(); self.ask(); self.buyer()
        self.onepage(); self.inside(); self.smallest(); self.naming(); self.price(); self.goals(); self.sell()
        self.buildplan(); self.tasks(); self.thirty(); self.testers(); self.sorter(); self.salespage(); self.onsale()
        self.places(); self.waitlist(); self.warmup(); self.tell(); self.emails(); self.words()
        self.ltimeline(); self.calendar(); self.lweek(); self.daybefore(); self.launchday(); self.saleslog(); self.questions(); self.breaks()
        self.pweek(); self.session(); self.checkin(); self.decisions()
        self.numbers(); self.sources(); self.review(); self.quotes(); self.support(); self.ninety(); self.monthly(); self.nextp()
        self.parking(); self.lined(); self.dots()
        self.c.save()
        return self.seen


if __name__ == '__main__':
    out = '/home/claude/book/out/launch/'
    os.makedirs(out, exist_ok=True)
    MON = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; SUN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    for size, tag, fn in [(letter, 'US Letter', 'US_Letter'), (A4, 'A4', 'A4')]:
        for days, dn in [(MON, 'Monday_Start'), (SUN, 'Sunday_Start')]:
            path = out + 'Product_Launch_Planner_%s_%s.pdf' % (fn, dn)
            toc = L(out + '_toc.pdf', size, tag, days).build()
            seen = L(path, size, tag, days, toc).build()
            print(path, 'pages', seen[-1][2])
            if seen[-1][2] != fp.PAGES: WARN.append('page count %d != %d' % (seen[-1][2], fp.PAGES))
    print('WARNINGS', len(WARN))
    for x in sorted(set(WARN)): print(' ', x)
