# The Content Planner: 90 day content and marketing planner for freelancers.
# Reuses the page primitives of focus_planner.py (class P). Builds 4 PDFs (US Letter and A4, Monday and Sunday start)
# into /home/claude/book/out/content/. Must print WARNINGS 0.
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import focus_planner as fp
from focus_planner import P, INK, SOFT, LINE, HAIR, CORAL, TINT, TEAL, MUST, SAGE, NAVY, WHITE, FULL, WARN, sw, letter, A4

fp.NAME = 'The Content Planner'
fp.PAGES = 50
fp.SEC = {'Start here': CORAL, 'Foundation': NAVY, 'Ideas': TEAL, 'Quarter and month': SAGE, 'Week': MUST, 'Make': CORAL,
          'Clients': TEAL, 'Numbers': MUST, 'Extras': NAVY}
SEC = fp.SEC
QM = 'Quarter and month'


class C(P):
    def __init__(self, *a, **k):
        P.__init__(self, *a, **k)
        self.c.setTitle(fp.NAME + ' for Freelancers (' + self.tag + ')')
        self.c.setSubject('Undated 90 day content and marketing planner for freelancers. For personal use.')

    # start here ----------------------------------------------------
    def cover(self):
        c = self.c; m = self.m; W, H = self.W, self.H
        c.setFillColor(TINT); c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(TEAL); c.rect(0, H - 16, W, 16, stroke=0, fill=1)
        self.caps(m, H - 62, 'Inkwell and Co', col=INK, size=6.8)
        self.caps(W - m, H - 62, 'Undated, start any week', right=True, col=INK, size=6.8)
        c.setFillColor(INK); c.setFont('Fr', 78)
        c.drawString(m - 4, H - 232, 'The'); c.drawString(m - 4, H - 312, 'Content')
        c.setFillColor(CORAL); c.setFont('FrI', 78); c.drawString(m - 4, H - 392, 'Planner.')
        self.text(m, H - 434, 'A ninety day content system for freelancers.', 'FrI', 19, TEAL, maxw=self.w)
        self.hl(m, W - m, H - 462, col=INK, w=1.3)
        x = m
        for i, t in enumerate(['Clear message.', 'Steady rhythm.', 'Honest numbers.']):
            self.sq(x, H - 496, 9, [CORAL, MUST, TEAL][i]); x += 17
            x += self.text(x, H - 497, t, 'FrM', 15.5, INK) + 24
        if x - 24 > W - m: WARN.append('cover strip too wide ' + self.tag)
        secs = [('Foundation', 'Who you help, offer, pillars, channels, voice', NAVY), ('Ideas', 'Idea bank, fifteen prompts, hooks, proof bank', TEAL),
                ('Quarter and month', 'Ninety day goals, thirteen weeks, launch plan', SAGE), ('Week', 'Content plan, batch day, daily conversations', MUST),
                ('Make', 'Posts, carousels, video, newsletter, case study', CORAL), ('Clients', 'Lead tracker, outreach words, kind words', TEAL),
                ('Numbers', 'Post log, what worked, small experiments', MUST), ('Extras', 'Tag sets, profile check, content library', NAVY)]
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
        y = self.para(m, y, w, 'Client work always comes first, so your own marketing happens in bursts and then stops. This planner makes it small '
                      'and regular: one clear message, a rhythm you can keep in a busy week, and a short list of numbers that tell you what brings enquiries.', 'Fr', 13.4, 20, INK)
        y -= 16
        steps = [('Start with Foundation', 'Fill in Who I help and My offer and message first. Every other page gets easier once those two are done.'),
                 ('Choose two channels', 'Where I show up asks you to pick. Two places done well are easier to keep up than five.'),
                 ('Plan thirteen weeks lightly', 'One theme a week on the Thirteen weeks page. The details can wait until the week arrives.'),
                 ('Make in batches', 'Use Batch day to write, design and schedule a whole week of posts in one sitting.'),
                 ('Count what matters', 'Log enquiries and where they came from. The Numbers pages show which work is worth repeating.')]
        for i, (t, b) in enumerate(steps):
            self.text(m, y - 8, '%d' % (i + 1), 'FrI', 32, self.ac)
            self.text(m + 40, y, t, 'FrM', 14.5, INK)
            y = self.para(m + 40, y - 18, w - 40, b, 'In', 10.8, 15.5, SOFT) - 15 - (self.H - 792) / 8
        g = 14; cw = (w - g) / 2; bh = 104
        rh_ = [('Every week', 'Thirty minutes', 'Fill in Week content plan.'), ('Every month', 'Thirty minutes', 'Numbers and Month review.'),
               ('Every quarter', 'One hour', 'Goals and Thirteen weeks.')]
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
                                        ('Good to know', 'This planner helps you plan and track your own marketing. It cannot promise clients, followers or income. '
                                         'Always ask before you share a client\'s name, words or work.')]):
            x = m + i * (cw + g); self.box(x, self.B, cw, bh, fill=TINT, col=TINT)
            self.label(x + 14, self.B + bh - 22, lab)
            yy = self.para(x + 14, self.B + bh - 40, cw - 28, txt, 'In', 9.8, 14, INK)
            if yy < self.B + 2: WARN.append('howto box overflow ' + self.tag)
        self.done()

    def contents(self):
        top = self.head('What is', 'inside', 'Start here', toc=False); m = self.m; w = self.w
        g = 30; cw = (w - g) / 2; lead = 14.0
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
        find = [('I do not know what to post', 'Fifteen prompts'), ('I have one hour this week', 'Batch day'), ('My posts get no replies', 'Hooks and first lines'),
                ('I want to reach out', 'Words for outreach'), ('Is any of this working', 'Where clients came from'), ('I feel shy about selling', 'Proof bank')]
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
    def strip(self, label, h=64, fill=TINT):
        m = self.m
        self.box(m, self.B, self.w, h, fill=fill)
        self.label(m + 14, self.B + h - 20, label, maxw=self.w - 28)
        self.hl(m + 14, m + self.w - 14, self.B + 16, col=INK)
        return self.B + h + 14

    def scriptpage(self, top, items, mine='My version'):
        m = self.m; w = self.w
        bh = (top - self.B) / len(items)
        for i, (a, b) in enumerate(items):
            y = top - i * bh
            self.hl(m, m + w, y, col=INK, w=1.2 if i == 0 else 0.7)
            self.sq(m, y - 24, 8); self.text(m + 16, y - 25, a, 'FrM', 14, INK)
            yy = self.para(m + 16, y - 45, w - 16, b, 'FrI', 11.2, 16, INK)
            self.caps(m + 16, y - bh + 14, mine, size=6.4, col=SOFT)
            self.hl(m + 84, m + w, y - bh + 12)
            if yy < y - bh + 22: WARN.append('script overflow %d %s p%d' % (i, self.tag, self.n))
        self.hl(m, m + w, top - len(items) * bh, col=INK, w=1.2)

    def groups(self, x, yt, cw, groups, st, blank=1):
        yy = yt
        for lab, items in groups:
            self.sq(x, yy - 9, 8); self.caps(x + 15, yy - 8, lab, size=8, col=INK); self.hl(x, x + cw, yy - 16, col=INK, w=1.0)
            yy = self.checklist(x, yy - 22, cw, items, n=blank, size=10.2, step=st) - 16
        return yy

    # foundation ----------------------------------------------------
    def whoihelp(self):
        top = self.head('Who I', 'help', 'Foundation', 'Picture one real client you liked working with. Write for that person and the right people will recognise themselves.')
        y = self.strip('One past client I would happily work with again')
        self.grid(top, y, [('My best fit client', 'Kind of business, size, stage'), ('What keeps them stuck', 'The problem they would pay to fix'),
                           ('Where they spend time', 'Apps, newsletters, events, groups'), ('Words they use', 'How they describe the problem'),
                           ('What they buy from me', 'The service and the result they want'), ('Not a fit', 'Who I will stop trying to reach')])
        self.done()

    def offer(self):
        top = self.head('My offer and', 'message', 'Foundation', 'If you can say it in one plain sentence, every post gets easier to write.')
        m = self.m; w = self.w; g = 14; cw = (w - g) / 2
        h1 = 104; h2 = 130
        self.lbox(m, top, w, h1, 'In one sentence', hint='I help [who] to [result] by [how].', fill=TINT)
        y = top - h1 - g
        self.lbox(m, y, w, h2, 'Three proofs', hint='Results, numbers, years, names I am allowed to mention', checks=True)
        y -= h2 + g
        yb = self.strip('The one next step I ask people to take')
        self.grid(y, yb, [('I want to be known for', 'Two or three things'), ('I do not want to be known for', 'Work I am moving away from')])
        self.done()

    def pillars(self):
        top = self.head('Content', 'pillars', 'Foundation', 'The three or four subjects you keep coming back to. Each should matter to your client and be easy for you to talk about.')
        yb = self.note('If a post fits none of your pillars, skip it.')
        m = self.m; w = self.w; n = 4; g = 12; bh = (top - yb - g * (n - 1)) / n
        for k in range(n):
            yt = top - k * (bh + g); self.box(m, yt - bh, w, bh)
            self.text(m + 14, yt - 42, '%d' % (k + 1), 'FrI', 30, self.ac)
            x = m + 50; half = (w - 50 - 14 - 18) / 2
            lw = self.label(x, yt - 21, 'Pillar'); self.hl(x + lw + 8, m + w - 14, yt - 23, col=INK)
            for j, lab in enumerate(['Why my client cares', 'Topics that fit']):
                xx = x + j * (half + 18)
                self.caps(xx, yt - 43, lab, size=6.8, col=INK, maxw=half)
                yy = yt - 43 - 22
                while yy > yt - bh + 9: self.hl(xx, xx + half, yy); yy -= 22
        self.done()

    def channels(self):
        top = self.head('Where I', 'show up', 'Foundation', 'List every place you could post. Then tick the two you will really keep up, and let the others rest.')
        yb = self.note('Two channels done well are easier to keep than five.')
        self.table(top, [('Channel', .20), ('Why my clients are here', .34), ('What I post', .22), ('How often', .14), ('Keep', .10)], yb=yb, rh=36, checkcol=4)
        self.done()

    def rhythm(self):
        top = self.head('A week I', 'can keep', 'Foundation', 'Give each job a regular day. A small rhythm you keep beats a big plan you drop.')
        m = self.m; w = self.w; lw_ = 100; cols = ['Make', 'Post', 'Talk to people']; cw = (w - lw_) / 3; bot = 104
        for i, t in enumerate(cols): self.caps(m + lw_ + i * cw + cw / 2, top - 13, t, size=7.4, col=INK, center=True)
        rh = (top - 22 - self.B - bot - 14) / 7
        for r, d in enumerate(self.days):
            y = top - 22 - r * rh
            self.text(m, y - rh / 2 - 4, FULL[d], 'FrM', 12.5, INK, maxw=lw_ - 6)
            for i in range(3): self.box(m + lw_ + i * cw + 3, y - rh + 3, cw - 6, rh - 6, col=LINE, lw=0.8, r=6)
        self.lbox(m, self.B + bot, w, bot, 'My minimum week', hint='What I still do when client work is heavy', fill=TINT)
        self.done()

    def voice(self):
        top = self.head('Voice and', 'look', 'Foundation', 'Decide once, so every post sounds and looks like it came from the same person.')
        self.grid(top, self.B, [('Words I use', 'Plain, warm, exact'), ('Words I avoid', 'Jargon, hype, filler'),
                               ('Colors and fonts', 'Names or codes, so posts match'), ('Picture style', 'Screens, work samples, desk, objects'),
                               ('My bio line', 'Who I help and how, in one breath'), ('My one link', 'Where every profile points')])
        self.done()

    # ideas ---------------------------------------------------------
    def ideabank(self):
        top = self.head('Idea', 'bank', 'Ideas', 'Write ideas down the moment they show up. Sort them later, at your weekly planning.')
        self.table(top, [('Idea', .52), ('Pillar', .18), ('Format', .18), ('Used', .12)], yb=self.B, rh=30, checkcol=3)
        self.done()

    def questions(self):
        top = self.head('Questions', 'clients ask', 'Ideas', 'Every question from a client, a call or an email is a post waiting to be written. Keep their exact words.')
        self.table(top, [('The question', .46), ('Who asked', .18), ('Turn it into', .24), ('Done', .12)], yb=self.B, rh=32, checkcol=3)
        self.done()

    def prompts(self):
        top = self.head('Fifteen', 'prompts', 'Ideas', 'For the weeks when the Idea bank is empty. Each one fits any service.')
        m = self.m; w = self.w
        items = ['A mistake I see clients make before they hire someone like me', 'What a project with me looks like, step by step',
                 'A question I was asked this week, and my answer', 'Before and after: one piece of work and what changed',
                 'A tool or habit that saves me an hour a week', 'What I would do with a small budget in my client\'s place',
                 'Something I believed about my work that turned out wrong', 'Three things to prepare before you brief a freelancer',
                 'A result a client got, told as a short story', 'What my service costs and what moves the price',
                 'A piece of work I admire, and why it works', 'Behind the work: a draft, a sketch or a first version',
                 'A myth about my field, and what is true instead', 'How to tell if you need my service yet',
                 'What I am booking next, and how to reach me']
        yb = self.note('Tick a prompt when you use it. Each one works again with a new example.')
        rh = (top - yb) / len(items)
        for i, t in enumerate(items):
            y = top - i * rh
            self.hl(m, m + w, y, col=INK if i == 0 else LINE, w=1.2 if i == 0 else 0.7)
            self.text(m + 22, y - rh / 2 - 4, '%d' % (i + 1), 'FrI', 14, self.ac, right=True)
            self.text(m + 34, y - rh / 2 - 4, t, 'In', 10.8, INK, maxw=w - 34 - 26)
            self.check(m + w - 15, y - rh / 2 - 6.5)
        self.hl(m, m + w, top - len(items) * rh, col=INK, w=1.2)
        self.done()

    def hooks(self):
        top = self.head('Hooks and', 'first lines', 'Ideas', 'The first line decides whether anyone reads the second. Borrow a shape, change the parts in brackets.')
        self.scriptpage(top, [('Name the problem', 'If your [thing] is [problem], this is probably why.'),
                              ('Share a number', '[Number] things I check before I [task].'),
                              ('Tell a short story', 'Last month a client asked me [question]. Here is what I told them.'),
                              ('Go against the grain', 'You do not need [common advice]. You need [simpler thing].'),
                              ('Show the change', 'Before: [old state]. After: [new state]. Here is what we did.'),
                              ('Ask a question', 'What would change for you if [result] took half the time?')], mine='My line')
        self.done()

    def proof(self):
        top = self.head('Proof', 'bank', 'Ideas', 'Collect results and kind words as they arrive. Showing proof is easier than describing yourself.')
        yb = self.note('Ask before you share a name, a number or a quote. Write down the yes.')
        self.table(top, [('Date', .12), ('Client', .18), ('Result or kind words', .42), ('May I share', .15), ('Used', .13)], yb=yb, rh=34, checkcol=[3, 4])
        self.done()

    def repurpose(self):
        top = self.head('One piece,', 'many posts', 'Ideas', 'Make one big piece, then cut it into smaller ones. Six posts from one idea is a week of content.')
        m = self.m; w = self.w; h1 = 104
        self.lbox(m, top, w, h1, 'The big piece', hint='An article, a case study, a talk, a long post', fill=TINT)
        self.grid(top - h1 - 14, self.B, [('Short post', 'The main point in a few lines'), ('Carousel or thread', 'The steps, one per slide'),
                                         ('Email', 'The story behind it'), ('Short video', 'One tip, said out loud'),
                                         ('Quote card', 'One strong sentence'), ('Portfolio note', 'What it shows about my work')])
        self.done()

    # quarter and month ---------------------------------------------
    def goals(self):
        top = self.head('Ninety day', 'goals', QM, 'Pick one goal for your content and three numbers that show whether you are getting closer.')
        m = self.m; w = self.w; th = 76; g = 14
        self.box(m, top - th, w, th, fill=TINT)
        self.label(m + 14, top - 21, 'In ninety days I want'); self.hl(m + 14, m + w - 14, top - th + 18, col=INK)
        y = top - th - 26
        self.label(m, y, 'Three numbers that matter', col=INK)
        y = self.table(y - 10, [('Number', .43), ('Today', .19), ('Target', .19), ('Day ninety', .19)], rows=4, rh=31,
                       first=[('Example: enquiries a month', '2', '6', '')], italic_first=1)
        yb = self.strip('How I will know it worked')
        self.grid(y - 18, yb, [('I will start', 'One or two things, not ten'), ('I will stop', 'What takes time and gives nothing back')])
        self.done()

    def weeks13(self):
        top = self.head('Thirteen', 'weeks', QM, 'A quarter on one page. One theme a week is plenty.')
        self.table(top, [('Week', .09), ('Starts', .13), ('Theme', .30), ('Big piece', .28), ('Offer or date', .20)], yb=self.B, rows=13,
                   rh=(top - 22 - self.B) / 13, first=['%d' % i for i in range(1, 14)])
        self.done()

    def launch(self):
        top = self.head('Launch', 'plan', QM, 'For a new service, an open slot, a price change or a product. Plan the weeks around it, not only the day.')
        m = self.m; w = self.w; g = 14; sh = 62
        y = self.fields(top - 2, [('What I am promoting', .62), ('Dates', .38)]) - 4
        cw = (w - 2 * g) / 3; h = y - self.B - sh - g
        for i, (a, b) in enumerate([('Before', 'Warm up for two weeks'), ('During', 'The open days'), ('After', 'Thank, follow up, review')]):
            self.lbox(m + i * (cw + g), y, cw, h, a, hint=b, checks=True, step=30)
        self.stats(self.B + sh, ['My goal', 'What happened', 'Next time I will'], h=sh)
        self.done()

    def dates(self):
        top = self.head('Dates worth', 'planning for', QM, 'Busy seasons in your client\'s year, events in your field, your own launches and your days off.')
        self.table(top, [('Date', .14), ('What', .30), ('Content idea', .43), ('Ready', .13)], yb=self.B, rh=32, checkcol=3)
        self.done()

    def mcal(self):
        top = self.head('Month at', 'a glance', QM); m = self.m; w = self.w
        y = self.fields(top - 2, [('Month', .42), ('Theme of the month', .58)]) - 2
        cw = w / 7; rows = 6; rh = (y - 20 - self.B) / rows
        for i, d in enumerate(self.days):
            self.caps(m + i * cw + 5, y - 12, d, size=7.2, col=INK)
        gy = y - 20
        self.c.setStrokeColor(INK); self.c.setLineWidth(1.0); self.c.roundRect(m, gy - rows * rh, w, rows * rh, 7, stroke=1, fill=0)
        for r in range(1, rows): self.hl(m, m + w, gy - r * rh, col=LINE)
        for i in range(1, 7): self.vl(m + i * cw, gy - rows * rh, gy, col=LINE)
        self.done()

    def mthemes(self):
        top = self.head('Month', 'themes', QM, 'Split the month into weeks. Give each week one focus and one bigger piece.')
        y = self.fields(top - 2, [('Month', .4), ('Theme', .6)]) - 4
        y = self.table(y, [('Week', .10), ('Focus', .34), ('Big piece', .32), ('Offer to mention', .24)], rows=5, rh=40, first=['1', '2', '3', '4', '5'])
        self.grid(y - 16, self.B, [('Ideas to use this month', 'From the Idea bank'), ('Proof to share', 'From the Proof bank')], checks=True)
        self.done()

    def mnumbers(self):
        top = self.head('Monthly', 'numbers', QM, 'Once a month, ten minutes. Enquiries and new clients first. Audience size is the least important column.')
        sh = 62
        self.stats(self.B + sh, ['Enquiries this month', 'New clients', 'Best source'], h=sh)
        self.table(top, [('Channel', .24), ('Audience', .16), ('Change', .14), ('Posts', .12), ('Enquiries', .16), ('New clients', .18)], yb=self.B + sh + 16, rh=32)
        self.done()

    def mreview(self):
        top = self.head('Month', 'review', QM, 'Fifteen minutes with a drink you like. Look back first, then forward.')
        sh = 58; g = 14
        self.stats(top, ['Posts published', 'Enquiries', 'New clients'], h=sh)
        self.grid(top - sh - g, self.B, [('Best post, and why', None), ('What fell flat, and why', None), ('Keep doing', None), ('Stop doing', None),
                                        ('Try next month', None), ('The kindest thing a reader said', None)])
        self.done()

    # week ----------------------------------------------------------
    def weekplan(self):
        top = self.head('Week content', 'plan', 'Week'); m = self.m; w = self.w; g = 14; cw = (w - g) / 2; bh = 104
        y = self.fields(top - 2, [('Week of', .4), ('Theme', .6)]) - 4
        yb = self.B + bh + g
        self.table(y, [('Day', .17), ('What I post', .43), ('Channel', .18), ('Made', .11), ('Posted', .11)], rows=7, rh=(y - 22 - yb) / 7,
                   first=[FULL[d] for d in self.days], checkcol=[3, 4])
        self.lbox(m, self.B + bh, cw, bh, 'Big piece of the week', hint='The one that takes real effort', fill=TINT)
        self.lbox(m + cw + g, self.B + bh, cw, bh, 'Conversations to start', hint='Two or three people, by name', fill=TINT)
        self.done()

    def batch(self):
        top = self.head('Batch', 'day', 'Week', 'One sitting, four stages. Finish a stage for every post before you move to the next one.')
        y = self.fields(top - 2, [('Date', .3), ('Posts to make', .3), ('Time I have', .4)]) - 4
        self.grid(y, self.B, [('1. Write', 'Every caption and script, back to back'), ('2. Design or record', 'All the visuals in one go'),
                             ('3. Schedule', 'Load each post, check links and dates'), ('4. Tidy', 'File the sources, bank the new ideas')], checks=True)
        self.done()

    def wcheck(self):
        top = self.head('Weekly content', 'checklist', 'Week', 'Same day every week. Tick as you go, and add your own steps on the empty lines.')
        m = self.m; w = self.w; g = 22; cw = (w - g) / 2
        L = [('Plan', ['Pick the theme from Thirteen weeks', 'Choose posts from the Idea bank', 'Fill in Week content plan']),
             ('Make', ['Write every caption in one sitting', 'Make or collect the visuals', 'Run the Before I post checks']),
             ('Share', ['Schedule or post everything', 'Send the newsletter', 'Add big pieces to Content library'])]
        R = [('Talk', ['Reply to comments and messages', 'Leave five useful comments', 'Follow up with warm leads']),
             ('Count', ['Fill in the Post log', 'Note enquiries and their source'])]
        st = min(44, (top - self.B - 3 * 38 + 16) / 12)
        yl = self.groups(m, top, cw, L, st)
        if yl + 16 < self.B - 1: WARN.append('wcheck overflow %s %.0f' % (self.tag, yl))
        yr = self.groups(m + cw + g, top, cw, R, st)
        self.lbox(m + cw + g, yr + 6, cw, yr + 6 - self.B, 'One thing to try next week', fill=TINT)
        self.done()

    def engage(self):
        top = self.head('Daily', 'conversations', 'Week', 'Posting is half of it. The other half is talking to people. Fifteen minutes a day, with a timer on.')
        m = self.m; w = self.w; bh = 130; yb = self.B + bh + 14
        self.table(top, [('Day', .19), ('Useful comments', .21), ('Replies sent', .18), ('New people met', .20), ('Leads to follow', .22)], rows=7,
                   rh=(top - 22 - yb) / 7, first=[FULL[d] for d in self.days])
        self.lbox(m, self.B + bh, w, bh, 'People to talk to this week', hint='Past clients, peers, people who commented or replied')
        self.done()

    def weekreview(self):
        top = self.head('Week', 'review', 'Week', 'Five minutes. Honest, short and kind.'); m = self.m; w = self.w
        sh = 78
        self.grid(top, self.B + sh + 14, [('What got replies', None), ('What fell flat', None),
                                         ('Enquiries, and where from', 'Names, channels, what they asked'), ('One change for next week', None)])
        self.box(m, self.B, w, sh, fill=TINT, col=TINT)
        self.label(m + 14, self.B + sh - 24, 'I posted', col=INK)
        self.options(m + 96, self.B + sh - 26, ['Nothing', 'Less than planned', 'As planned', 'More'], w - 110)
        self.label(m + 14, self.B + 20, 'It felt', col=INK)
        self.options(m + 96, self.B + 18, ['Heavy', 'Fine', 'Easy', 'Fun'], w - 110)
        self.done()

    # make ----------------------------------------------------------
    def post(self):
        top = self.head('Post', 'planner', 'Make'); m = self.m; w = self.w; g = 14; cw = (w - g) / 2
        y = self.fields(top - 2, [('Date', .3), ('Channel', .35), ('Pillar', .35)]) - 4
        hh = 104; ch = 104
        self.lbox(m, y, w, hh, 'First line', hint='The reason to stop and read', fill=TINT)
        y -= hh + g
        yb = self.strip('Keywords and tags', fill=None)
        bh = y - yb - ch - g
        self.lbox(m, y, w, bh, 'What I want to say', hint='One idea. Three points at most.')
        y -= bh + g
        self.lbox(m, y, cw, ch, 'Next step', hint='One thing I ask the reader to do')
        self.lbox(m + cw + g, y, cw, ch, 'Picture', hint='Screenshot, work sample, graphic or none')
        self.done()

    def carousel(self):
        top = self.head('Carousel', 'planner', 'Make', 'One short line per slide. If a slide needs a paragraph, it is two slides.'); m = self.m; w = self.w
        y = self.fields(top - 2, [('Topic', .6), ('Channel', .4)]) - 4
        ch = 104
        hints = ['The hook', 'The problem', 'Point one', 'Point two', 'Point three', 'An example', 'Recap', 'Next step']
        self.grid(y, self.B + ch + 14, [('Slide %d' % (i + 1), h) for i, h in enumerate(hints)], cols=4, g=10, step=24)
        self.lbox(m, self.B + ch, w, ch, 'Caption', hint='Say the main point again in plain words', fill=TINT)
        self.done()

    def video(self):
        top = self.head('Short video', 'script', 'Make', 'One point per video. Write it, read it out loud once, then record.'); m = self.m; w = self.w
        y = self.fields(top - 2, [('Topic', .5), ('Length', .2), ('Channel', .3)]) - 4
        ch = 104; sh = 58; g = 14
        yb = self.B + sh + g + ch + g
        self.table(y, [('Part', .19), ('What I say', .47), ('What is on screen', .34)], rows=5, rh=(y - 22 - yb) / 5,
                   first=['Hook', 'Problem', 'Point', 'Example', 'Next step'])
        self.lbox(m, self.B + sh + g + ch, w, ch, 'Caption and words on screen', hint='Many people watch without sound')
        self.box(m, self.B, w, sh, fill=TINT, col=TINT)
        self.label(m + 14, self.B + sh - 20, 'Before I record', col=INK)
        self.options(m + 14, self.B + 12, ['Clean lens', 'Good light', 'Quiet room', 'Battery', 'Storage'], w - 28)
        self.done()

    def newsletter(self):
        top = self.head('Newsletter', 'planner', 'Make', 'Write to one reader, as if you were answering their email.'); m = self.m; w = self.w; g = 14; cw = (w - g) / 2
        y = self.fields(top - 2, [('Send date', .3), ('Topic', .7)]) - 4
        s1 = 130; o1 = 104; p1 = 104
        self.lbox(m, y, w, s1, 'Subject lines', hint='Write three, then pick the plainest', fill=TINT, checks=True)
        y -= s1 + g
        self.lbox(m, y, w, o1, 'Opening', hint='A moment, a question or a short story')
        y -= o1 + g
        bh = y - self.B - p1 - g
        self.lbox(m, y, w, bh, 'The useful part', hint='Something the reader can use today')
        self.lbox(m, self.B + p1, cw, p1, 'One link', hint='Where I want readers to go')
        self.lbox(m + cw + g, self.B + p1, cw, p1, 'P.S.', hint='An open slot, an offer, a question')
        self.done()

    def article(self):
        top = self.head('Article', 'outline', 'Make'); m = self.m; w = self.w; g = 14; cw = (w - g) / 2
        y = self.fields(top - 2, [('Working title', 1.0)])
        y = self.fields(y, [('Reader', .5), ('Search phrase', .5)]) - 4
        th = 66; bh = 104
        self.box(m, y - th, w, th, fill=TINT)
        self.label(m + 14, y - 21, 'The one thing the reader takes away'); self.hl(m + 14, m + w - 14, y - th + 16, col=INK)
        y -= th + g + 4
        self.table(y, [('No.', .08), ('Section heading', .40), ('Points and examples', .52)], yb=self.B + bh + g, rh=42, first=['%d' % i for i in range(1, 12)])
        self.lbox(m, self.B + bh, cw, bh, 'Links to add', hint='My own pages and good sources')
        self.lbox(m + cw + g, self.B + bh, cw, bh, 'Where I will share it', checks=True)
        self.done()

    def casestudy(self):
        top = self.head('Case study', 'builder', 'Make', 'A finished project told as a short story: where they started, what you did, what changed.'); m = self.m; w = self.w
        y = self.fields(top - 2, [('Client', .5), ('Project', .5)]) - 4
        sh = 66
        self.grid(y, self.B + sh + 14, [('Where they started', 'The problem, in their words'), ('What I did', 'Steps, choices and why'),
                                       ('What changed', 'Numbers if I have them, words if not'), ('What they said', 'A quote, word for word')])
        self.box(m, self.B, w, sh, fill=TINT, col=TINT)
        self.label(m + 14, self.B + sh - 21, 'The client agreed that I may share', col=INK)
        self.options(m + 14, self.B + 14, ['Their name', 'The numbers', 'The quote', 'Pictures of the work'], w - 28)
        self.done()

    def portfolio(self):
        top = self.head('Portfolio', 'piece', 'Make', 'Show less work and explain it better. A new client wants to see how you think.'); m = self.m; w = self.w; g = 14
        y = self.fields(top - 2, [('Project', .6), ('Year', .4)])
        y = self.fields(y, [('My role', .5), ('Where it will go', .5)]) - 4
        b1 = 104; p1 = 130
        self.lbox(m, y, w, b1, 'The brief in two lines', fill=TINT, hint='What the client needed and why')
        y -= b1 + g
        self.lbox(m, y, w, p1, 'Three pictures to show', hint='The final work, a close detail, a draft or a before', checks=True)
        y -= p1 + g
        self.grid(y, self.B, [('What I am proud of', None), ('What it tells a new client', None)])
        self.done()

    def beforepost(self):
        top = self.head('Before I', 'post', 'Make', 'Thirty seconds, twelve checks. Then post it and close the app.'); m = self.m; w = self.w
        G = [('The words', ['The first line makes sense on its own', 'One idea only', 'It sounds the way I talk', 'Short lines and plenty of space',
                            'Names, dates and numbers are right', 'One clear next step']),
             ('Everything else', ['The picture is sharp and readable on a phone', 'Every link works', 'The client agreed to anything I share about them',
                                  'Words on the picture are also in the caption', 'It is going to the right channel', 'I have ten minutes to reply to comments'])]
        nh = 54
        st = min(40, (top - self.B - nh - 14 - 2 * 38 + 10) / 12)
        self.groups(m, top, w, G, st, blank=0)
        self.c.setFillColor(TINT); self.c.roundRect(m, self.B, w, nh, 7, stroke=0, fill=1)
        self.text(m + w / 2, self.B + nh / 2 - 5, 'Good and posted beats perfect and saved as a draft.', 'FrI', 14.5, INK, center=True, maxw=w - 24)
        self.done()

    # clients -------------------------------------------------------
    def leads(self):
        top = self.head('Lead', 'tracker', 'Clients', 'Everyone who shows interest goes here, however small. Look at this page every week.')
        self.table(top, [('Name', .20), ('Found me through', .21), ('Needs', .24), ('Next step', .17), ('By', .10), ('Won', .08)], yb=self.B, rh=30, checkcol=5)
        self.done()

    def outreach(self):
        top = self.head('Outreach', 'log', 'Clients', 'Five thoughtful messages a week to people you would like to work with. Short, specific and easy to answer.')
        yb = self.note('One friendly follow up after a week is polite, not pushy.')
        self.table(top, [('Who', .22), ('Why them', .30), ('Sent', .12), ('Follow up', .14), ('Reply', .11), ('Call', .11)], yb=yb, rh=30, checkcol=[4, 5])
        self.done()

    def words(self):
        top = self.head('Words for', 'outreach', 'Clients', 'Borrow these, change the parts in brackets, and send before you can overthink it.')
        self.scriptpage(top, [('To a past client', 'Hi [name], I was thinking about [project] this week. How is it doing? I have room for new work in [month] if anything is coming up.'),
                              ('To someone new', 'Hi [name], I liked [specific thing] in your [work]. I help [who] with [what]. If that is ever useful, some of my work is here: [link].'),
                              ('A follow up', 'Hi [name], a quick follow up on my note from last week. No rush at all. Would a short call on [day] be useful?'),
                              ('Asking for kind words', 'Hi [name], I loved working on [project]. Would you write two or three lines about how it went? I would like to share them on my site.'),
                              ('Asking for a referral', 'Hi [name], I have space for one more client in [month]. If you know someone who needs [service], I would be glad of an introduction.')])
        self.done()

    def guest(self):
        top = self.head('Guest', 'spots', 'Clients', 'Podcasts, guest articles, talks, joint posts. A way to meet a whole new audience in one go.')
        self.table(top, [('Show, site or person', .30), ('My idea for them', .34), ('Pitched', .12), ('Reply', .12), ('Date', .12)], yb=self.B, rh=32, checkcol=[2, 3])
        self.done()

    def kindwords(self):
        top = self.head('Kind words', 'requests', 'Clients', 'Ask within a week of finishing, while the client is still happy and remembers the details.')
        yb = self.note('Make it easy: send two or three questions they can answer in a few lines.')
        self.table(top, [('Client', .22), ('Project', .26), ('Asked on', .14), ('Received', .13), ('May share', .13), ('Used', .12)], yb=yb, rh=32, checkcol=[3, 4, 5])
        self.done()

    def sources(self):
        top = self.head('Where clients', 'came from', 'Clients', 'Fill this in every quarter. It is the most useful page in the planner.')
        yb = self.note('Put more hours where clients come from, not where the likes are.')
        self.table(top, [('Source', .30), ('Enquiries', .18), ('Clients', .16), ('Income', .20), ('More time', .16)], yb=yb, rh=34,
                   first=['Referrals', 'Past clients', 'Search', 'Newsletter', 'Social posts', 'Guest spots'], checkcol=4)
        self.done()

    # numbers -------------------------------------------------------
    def postlog(self):
        top = self.head('Post', 'log', 'Numbers', 'One line per post. Replies and enquiries tell you more than likes.')
        self.table(top, [('Date', .12), ('Post', .38), ('Channel', .16), ('Replies', .11), ('Saves', .10), ('Enquiries', .13)], yb=self.B, rh=29)
        self.done()

    def worked(self):
        top = self.head('What', 'worked', 'Numbers', 'Once a month, look through the Post log and write down what it is telling you.')
        y = self.table(top, [('Top three posts', .46), ('Why I think it worked', .54)], rows=3, rh=44)
        self.grid(y - 16, self.B, [('Do more of', None), ('Do less of', None), ('Topics people asked about', None), ('Formats that were easy to make', None)])
        self.done()

    def experiments(self):
        top = self.head('Small', 'experiments', 'Numbers', 'A new format, a new posting day, a new kind of first line. Write down the guess before you start.')
        yb = self.note('Change one thing at a time, and give it four weeks.')
        self.table(top, [('What I will try', .32), ('For how long', .16), ('What happened', .38), ('Keep', .14)], yb=yb, rh=38, checkcol=3)
        self.done()

    # extras --------------------------------------------------------
    def tags(self):
        top = self.head('Keyword and', 'tag sets', 'Extras', 'Group the search phrases and tags you use most, so you can copy a whole set at once.')
        self.grid(top, self.B, [('Set one', 'For which pillar or channel'), ('Set two', 'For which pillar or channel'),
                               ('Set three', 'For which pillar or channel'), ('Set four', 'For which pillar or channel')])
        self.done()

    def profile(self):
        top = self.head('Profile', 'check', 'Extras', 'Twice a year, look at each profile the way a stranger would. Write the profile names above the columns.')
        self.table(top, [('Check', .46), ('Profile 1', .18), ('Profile 2', .18), ('Profile 3', .18)], yb=self.B, rh=36,
                   first=['Says who I help in the first line', 'Clear picture or logo', 'One working link', 'Recent work is pinned at the top',
                          'Contact details are right', 'Same name on every channel', 'Services and prices are current', 'Looks right on a phone'],
                   checkcol=[1, 2, 3])
        self.done()

    def library(self):
        top = self.head('Content', 'library', 'Extras', 'Your best pieces can be shared more than once. New readers have never seen them.')
        self.table(top, [('Piece', .36), ('Where it lives', .30), ('Last shared', .17), ('Share again', .17)], yb=self.B, rh=32)
        self.done()

    def build(self):
        self.n = 1; self.cover(); self.howto(); self.contents()
        self.whoihelp(); self.offer(); self.pillars(); self.channels(); self.rhythm(); self.voice()
        self.ideabank(); self.questions(); self.prompts(); self.hooks(); self.proof(); self.repurpose()
        self.goals(); self.weeks13(); self.launch(); self.dates(); self.mcal(); self.mthemes(); self.mnumbers(); self.mreview()
        self.weekplan(); self.batch(); self.wcheck(); self.engage(); self.weekreview()
        self.post(); self.carousel(); self.video(); self.newsletter(); self.article(); self.casestudy(); self.portfolio(); self.beforepost()
        self.leads(); self.outreach(); self.words(); self.guest(); self.kindwords(); self.sources()
        self.postlog(); self.worked(); self.experiments()
        self.tags(); self.profile(); self.library(); self.lined(); self.dots()
        self.c.save()
        return self.seen


if __name__ == '__main__':
    out = '/home/claude/book/out/content/'
    os.makedirs(out, exist_ok=True)
    MON = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; SUN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    for size, tag, fn in [(letter, 'US Letter', 'US_Letter'), (A4, 'A4', 'A4')]:
        for days, dn in [(MON, 'Monday_Start'), (SUN, 'Sunday_Start')]:
            path = out + 'Content_Planner_%s_%s.pdf' % (fn, dn)
            toc = C(out + '_toc.pdf', size, tag, days).build()
            seen = C(path, size, tag, days, toc).build()
            print(path, 'pages', seen[-1][2])
            if seen[-1][2] != fp.PAGES: WARN.append('page count %d != %d' % (seen[-1][2], fp.PAGES))
    print('WARNINGS', len(WARN))
    for x in sorted(set(WARN)): print(' ', x)
