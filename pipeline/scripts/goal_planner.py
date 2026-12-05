# The Goal Planner: year review, yearly goals and 90 day plans for freelancers.
# Reuses the page primitives of focus_planner.py (class P). Builds 4 PDFs (US Letter and A4, Monday and Sunday start)
# into /home/claude/book/out/goal/. Must print WARNINGS 0.
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import focus_planner as fp
from focus_planner import P, INK, SOFT, LINE, HAIR, CORAL, TINT, TEAL, MUST, SAGE, NAVY, WHITE, FULL, WARN, sw, letter, A4

fp.NAME = 'The Goal Planner'
fp.PAGES = 52
fp.SEC = {'Start here': CORAL, 'Look back': NAVY, 'Year ahead': TEAL, 'Quarter': SAGE, 'Month': MUST, 'Week': CORAL,
          'Tools': TEAL, 'Review': MUST, 'Extras': NAVY}
SEC = fp.SEC
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


class G(P):
    def __init__(self, *a, **k):
        P.__init__(self, *a, **k)
        self.c.setTitle(fp.NAME + ' for Freelancers (' + self.tag + ')')
        self.c.setSubject('Undated year review, goal and 90 day planner for freelancers. For personal use.')

    # start here ----------------------------------------------------
    def cover(self):
        c = self.c; m = self.m; W, H = self.W, self.H
        c.setFillColor(TINT); c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(CORAL); c.rect(0, H - 16, W, 16, stroke=0, fill=1)
        self.caps(m, H - 62, 'Inkwell and Co', col=INK, size=6.8)
        self.caps(W - m, H - 62, 'Undated, start any month', right=True, col=INK, size=6.8)
        c.setFillColor(INK); c.setFont('Fr', 78)
        c.drawString(m - 4, H - 232, 'The'); c.drawString(m - 4, H - 312, 'Goal')
        c.setFillColor(CORAL); c.setFont('FrI', 78); c.drawString(m - 4, H - 392, 'Planner.')
        self.text(m, H - 434, 'Year review, yearly goals and ninety day plans for freelancers.', 'FrI', 17.4, TEAL, maxw=self.w)
        self.hl(m, W - m, H - 462, col=INK, w=1.3)
        x = m
        for i, t in enumerate(['Look back.', 'Choose three.', 'Plan ninety days.']):
            self.sq(x, H - 496, 9, [CORAL, MUST, TEAL][i]); x += 17
            x += self.text(x, H - 497, t, 'FrM', 15.5, INK) + 24
        if x - 24 > W - m: WARN.append('cover strip too wide ' + self.tag)
        secs = [('Look back', 'The year in twelve boxes, numbers, clients, lessons', NAVY), ('Year ahead', 'Income goal, three goals, four quarters, time off', TEAL),
                ('Quarter', 'Ninety day goals, thirteen weeks, money, capacity', SAGE), ('Month', 'Calendar, month plan, money check, small steps', MUST),
                ('Week', 'Week plan, scorecard, hour for the business', CORAL), ('Tools', 'Goal ladder, rates, yes or no, words for bigger asks', TEAL),
                ('Review', 'Halfway check, wins, lessons, goals scorecard', MUST), ('Extras', 'Hundred steps, income chart, rewards, notes', NAVY)]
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
        y = self.para(m, y, w, 'When you work for yourself, nobody hands you a target or a review. Client deadlines fill every week and your own plans '
                      'wait. This planner gives those plans a regular slot: an honest look at the year behind you, three goals for the one ahead, '
                      'and ninety days at a time to move them.', 'Fr', 13.4, 20, INK)
        y -= 16
        steps = [('Look back before you plan', 'The Look back pages take about an hour. Real numbers from last year make better goals than a fresh guess.'),
                 ('Find your money number', 'My income goal works back from the pay you want to what each working week has to bring in.'),
                 ('Choose three goals, not ten', 'Three goals for the year. Everything else goes on My not doing list.'),
                 ('Plan one quarter at a time', 'Ninety day goals and Thirteen weeks turn a yearly goal into one main move a week.'),
                 ('Keep a small weekly rhythm', 'Week plan on your first working day, Weekly scorecard as you go, Week review to close.')]
        for i, (t, b) in enumerate(steps):
            self.text(m, y - 8, '%d' % (i + 1), 'FrI', 32, self.ac)
            self.text(m + 40, y, t, 'FrM', 14.5, INK)
            y = self.para(m + 40, y - 18, w - 40, b, 'In', 10.8, 15.5, SOFT) - 15 - (self.H - 792) / 8
        g = 14; cw = (w - g) / 2; bh = 104
        rh_ = [('Every week', 'Thirty minutes', 'Week plan and Week review.'), ('Every month', 'Forty minutes', 'Month plan, money, review.'),
               ('Every quarter', 'Two hours', 'Quarter review, new goals.')]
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
                                        ('Good to know', 'This planner helps you set and follow your own goals. It cannot promise income or clients. '
                                         'The money pages are planning sums and are not tax or financial advice.')]):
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
        find = [('I do not know where to start', 'The year in twelve boxes'), ('I need a money number', 'My income goal'), ('The goal feels too big', 'Goal ladder'),
                ('I say yes to everything', 'Yes or no'), ('I want to charge more', 'Raise my rates'), ('I have lost the thread', 'Halfway check')]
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

    def mgrid(self, yt, yb, names=None, step=22, g=10):
        """Twelve month boxes, 3 x 4. names None: an empty 'Month' field to fill in (undated)."""
        m = self.m; cols = 3; rows = 4
        cw = (self.w - g * (cols - 1)) / cols; bh = (yt - yb - g * (rows - 1)) / rows
        for i in range(12):
            x = m + (i % cols) * (cw + g); y = yt - (i // cols) * (bh + g)
            self.box(x, y - bh, cw, bh)
            if names: self.label(x + 12, y - 19, names[i], maxw=cw - 24)
            else:
                lw = self.label(x + 12, y - 19, 'Month'); self.hl(x + 12 + lw + 6, x + cw - 12, y - 21, col=INK)
            yy = y - 26 - step + 2
            while yy > y - bh + 9:
                self.hl(x + 12, x + cw - 12, yy); yy -= step

    def yesno(self, x, y, r=7):
        """Two circles with Yes and No, right aligned block starting at x."""
        for k, t in enumerate(['Yes', 'No']):
            xx = x + k * 52
            self.circ(xx + r, y + 3.6, r); self.text(xx + 2 * r + 5, y, t, 'In', 10.2, INK)

    # look back -----------------------------------------------------
    def yearboxes(self):
        top = self.head('The year in', 'twelve boxes', 'Look back', 'Open your calendar, invoices and photos. For each month write what you made, who you worked with and how it felt.')
        self.mgrid(top, self.B, MONTHS)
        self.done()

    def yearnumbers(self):
        top = self.head('The year in', 'numbers', 'Look back', 'Take the figures from your invoices or your bank. Round numbers are fine. You are looking for the shape of the year.')
        sh = 62
        self.stats(self.B + sh, ['Best month, and why', 'Slowest month, and why', 'Average month'], h=sh)
        self.table(top, [('Month', .22), ('Income', .19), ('Costs', .17), ('Days off', .14), ('Main client or project', .28)], rows=12,
                   rh=(top - 22 - self.B - sh - 16) / 13, first=MONTHS, total='The whole year')
        self.done()

    def clients(self):
        top = self.head('Clients,', 'looked at honestly', 'Look back', 'List everyone you worked for. Then tick who you would gladly work with again and who you would not.')
        yb = self.note('Two or three clients usually bring most of the income. Know which ones.')
        self.table(top, [('Client', .24), ('Work I did', .26), ('Income', .15), ('Paid on time', .14), ('Again', .10), ('No more', .11)], yb=yb, rh=30, checkcol=[3, 4, 5])
        self.done()

    def timewent(self):
        top = self.head('Where my', 'time went', 'Look back', 'A rough split is enough. Give each kind of work a share of your week out of ten.')
        m = self.m; w = self.w; g = 14
        y = self.table(top, [('Kind of work', .30), ('Share of my week', .19), ('What it gave me', .31), ('More', .10), ('Less', .10)], rows=8, rh=34,
                       first=['Paid client work', 'Finding new clients', 'Admin and money', 'Learning', 'My own projects', 'Unpaid extras and favors'], checkcol=[3, 4])
        self.grid(y - 16, self.B, [('Work that gave me energy', None), ('Work that drained me', None)])
        self.done()

    def worked(self):
        top = self.head('What worked,', 'what did not', 'Look back', 'Be specific. "Sending the invoice on the day I finish" is more use to you than "be more organised".')
        self.grid(top, self.B, [('What worked', 'Habits, tools, decisions, kinds of client'), ('What did not', 'And what it cost me'),
                               ('Where new clients came from', 'Referrals, past clients, search, posts'), ('Where I lost time or money', 'Late payers, extra rounds, low rates'),
                               ('What I learned to do', 'New skills, new kinds of work'), ('What I avoided', 'And still need to face')])
        self.done()

    def proud(self):
        top = self.head('Proud of,', 'done with', 'Look back', 'The last page before you plan. Close the year properly, then turn over.')
        yb = self.strip('The year in one sentence')
        self.grid(top, yb, [('Five things I am proud of', 'Large or small'), ('Hard moments', 'And what got me through them'),
                           ('I am leaving behind', 'Habits, clients, worries, kinds of work'), ('I am taking with me', 'What I want more of next year')])
        self.done()

    # year ahead ----------------------------------------------------
    def goodyear(self):
        top = self.head('A good year', 'looks like', 'Year ahead', 'Describe twelve months from now as if it has already gone well. Write in plain detail, not in slogans.')
        self.grid(top, self.B, [('The work I do', 'Kinds of project, my best days'), ('The clients I work with', 'Who they are, how they treat me'),
                               ('Money', 'What comes in and what I keep'), ('Time and rest', 'Hours, days off, holidays'),
                               ('What I am better at', 'Skills, tools, confidence'), ('Life outside work', 'People, health, home, things I enjoy')])
        self.done()

    def incomegoal(self):
        top = self.head('My income', 'goal', 'Year ahead', 'Work down the page. Use last year\'s figures from The year in numbers where you have them.')
        m = self.m; w = self.w; sh = 62; bw = 150
        rows = [('A', 'Pay I want to take home this year', 'What I pay myself, after tax and costs', False),
                ('B', 'Tax and savings to set aside', 'Use your own rate, or ask an accountant', False),
                ('C', 'Business costs for the year', 'Software, equipment, fees, insurance, training', False),
                ('D', 'Income I need to earn', 'A plus B plus C', True),
                ('E', 'Weeks I plan to work', '52 minus holidays, sick days and quiet weeks', False),
                ('F', 'Income for each working week', 'D divided by E', True),
                ('G', 'Income for each month', 'D divided by 12', True)]
        yb = self.B + sh + 16
        rh = (top - yb) / len(rows)
        for i, (k, a, b, res) in enumerate(rows):
            y = top - i * rh
            self.hl(m, m + w, y, col=INK, w=1.2 if i == 0 else 0.7)
            self.text(m, y - rh / 2 - 11, k, 'FrI', 30, self.ac)
            self.text(m + 40, y - rh / 2 + 3, a, 'FrM', 13.5, INK, maxw=w - 40 - bw - 12)
            self.text(m + 40, y - rh / 2 - 13, b, 'FrI', 10.2, SOFT, maxw=w - 40 - bw - 12)
            self.box(m + w - bw, y - rh / 2 - 17, bw, 34, r=6, fill=TINT if res else None)
        self.hl(m, m + w, top - len(rows) * rh, col=INK, w=1.2)
        self.stats(self.B + sh, ['Floor: the least I need', 'Target: a good year', 'Stretch: a great year'], h=sh)
        self.done()

    def threegoals(self):
        top = self.head('Three goals', 'for the year', 'Year ahead', 'Three is enough. Write each goal so that a stranger could tell whether you reached it.')
        m = self.m; w = self.w; g = 12; n = 3; bh = (top - self.B - g * (n - 1)) / n
        for k in range(n):
            yt = top - k * (bh + g); self.box(m, yt - bh, w, bh, fill=TINT if k == 0 else None)
            self.text(m + 14, yt - 44, '%d' % (k + 1), 'FrI', 32, self.ac)
            x = m + 52; iw = w - 52 - 14
            lw = self.label(x, yt - 22, 'Goal'); self.hl(x + lw + 8, x + iw, yt - 24, col=INK)
            self.hl(x, x + iw, yt - 50, col=INK)
            half = (iw - 18) / 2; y2 = yt - 76
            for j, lab in enumerate(['Why it matters to me', 'How I will measure it']):
                xx = x + j * (half + 18)
                self.caps(xx, y2, lab, size=6.8, col=INK, maxw=half)
                yy = y2 - 22
                while yy > yt - bh + 34: self.hl(xx, xx + half, yy); yy -= 22
            self.field(x, yt - bh + 14, 'By when', half); self.field(x + half + 18, yt - bh + 14, 'First step', half)
        self.done()

    def fourquarters(self):
        top = self.head('Four', 'quarters', 'Year ahead', 'Spread the three goals over the year. One theme a quarter keeps you from starting everything in the first month.')
        m = self.m; w = self.w; g = 14; cw = (w - g) / 2; bh = (top - self.B - g) / 2
        for i in range(4):
            x = m + (i % 2) * (cw + g); yt = top - (i // 2) * (bh + g)
            self.box(x, yt - bh, cw, bh)
            self.text(x + 14, yt - 36, 'Quarter %d' % (i + 1), 'FrM', 17, INK)
            self.sq(x + cw - 22, yt - 34, 8, [CORAL, MUST, TEAL, SAGE][i])
            iw = cw - 28; y = yt - 62
            self.field(x + 14, y, 'Months', iw); y -= 28
            self.field(x + 14, y, 'Theme', iw); y -= 30
            self.caps(x + 14, y, 'Main goal for these ninety days', size=6.8, col=self.ac, maxw=iw); y -= 24
            self.hl(x + 14, x + 14 + iw, y, col=INK); y -= 26
            self.hl(x + 14, x + 14 + iw, y); y -= 26
            self.caps(x + 14, y, 'Dates, launches and time off', size=6.8, col=INK, maxw=iw)
            rem = y - (yt - bh + 16); nl = max(2, int(rem / 23)); st = rem / nl
            for q in range(nl): self.hl(x + 14, x + 14 + iw, y - (q + 1) * st)
        self.done()

    def yearglance(self):
        top = self.head('Year at', 'a glance', 'Year ahead', 'Start with any month. Add deadlines, launches, busy seasons, tax dates and time off as you learn them.')
        self.mgrid(top, self.B)
        self.done()

    def timeoff(self):
        top = self.head('Time off and', 'big dates', 'Year ahead', 'Book the rest first. If it is not on this page, client work will fill it.')
        yb = self.note('Tell regular clients about time off a month ahead. Most will plan around you.')
        self.table(top, [('Dates', .18), ('What', .34), ('Tell clients by', .20), ('Told', .10), ('Out of office set', .18)], yb=yb, rh=32, checkcol=[3, 4])
        self.done()

    def notdoing(self):
        top = self.head('My not', 'doing list', 'Year ahead', 'Every goal needs room. Write down what you will stop, drop or say no to this year, and what it frees up.')
        yb = self.note('A yes to one of your three goals is a no to something on this page.')
        self.table(top, [('I will stop', .36), ('Because', .34), ('It frees up', .30)], yb=yb, rh=36,
                   first=[('Example: unpaid test projects', 'they rarely turn into paid work', 'three days a quarter')], italic_first=1)
        self.done()

    # quarter -------------------------------------------------------
    def qgoals(self):
        top = self.head('Ninety day', 'goals', 'Quarter', 'One quarter, up to three goals, each tied to a goal for the year. Print this page four times.')
        m = self.m; w = self.w; th = 76
        y = self.fields(top - 2, [('Quarter', .3), ('From', .35), ('To', .35)]) - 4
        self.box(m, y - th, w, th, fill=TINT)
        self.label(m + 14, y - 21, 'By the end of these ninety days'); self.hl(m + 14, m + w - 14, y - th + 18, col=INK)
        y -= th + 26
        self.label(m, y, 'How I will know', col=INK)
        y = self.table(y - 10, [('Goal', .40), ('Measure', .21), ('Today', .13), ('Target', .13), ('Day ninety', .13)], rows=4, rh=32,
                       first=[('Example: two retainer clients', 'signed retainers', '0', '2', '')], italic_first=1)
        yb = self.strip('What I will give up to make room')
        self.grid(y - 18, yb, [('Projects that move these goals', 'Three at most'), ('What could get in the way', 'And who or what can help')])
        self.done()

    def goalpage(self):
        top = self.head('Goal on', 'a page', 'Quarter', 'One page for each ninety day goal. Keep it where you can see it.')
        m = self.m; w = self.w; g = 14; cw = (w - g) / 2
        y = self.fields(top - 2, [('Goal', .68), ('Due', .32)]) - 4
        mh = 190; ch = 104
        bh = y - self.B - mh - ch - 2 * g
        self.lbox(m, y, cw, bh, 'Why now', hint='What changes when this is done')
        self.lbox(m + cw + g, y, cw, bh, 'Done looks like', hint='So I know when to stop')
        y -= bh + g
        self.box(m, y - mh, w, mh, fill=TINT, col=TINT)
        self.label(m + 14, y - 21, 'Four milestones', col=INK); self.caps(m + w - 14, y - 21, 'By when', col=INK, size=6.8, right=True)
        for k in range(4):
            yy = y - 54 - k * 36
            self.check(m + 14, yy); self.text(m + 38, yy + 1, '%d' % (k + 1), 'FrI', 18, self.ac)
            self.hl(m + 58, m + w - 120, yy, col=INK); self.hl(m + w - 104, m + w - 14, yy, col=INK)
        y -= mh + g
        self.lbox(m, y, cw, ch, 'The first step', hint='Small enough to do this week')
        self.lbox(m + cw + g, y, cw, ch, 'When it is done I will', hint='A reward worth looking forward to')
        self.done()

    def weeks13(self):
        top = self.head('Thirteen', 'weeks', 'Quarter', 'A quarter on one page. One main move a week toward your goals, next to the client work you already know about.')
        self.table(top, [('Week', .08), ('Starts', .12), ('Main move toward a goal', .36), ('Client work due', .34), ('Done', .10)], yb=self.B, rows=13,
                   rh=(top - 22 - self.B) / 13, first=['%d' % i for i in range(1, 14)], checkcol=4)
        self.done()

    def qmoney(self):
        top = self.head('Quarter', 'money plan', 'Quarter', 'Take the monthly figure from My income goal. Write what is already booked, then plan how to close the gap.')
        m = self.m; w = self.w; g = 14; cw = (w - g) / 2
        y = self.table(top, [('Month', .22), ('Target', .18), ('Already booked', .22), ('Gap', .18), ('Real income', .20)], rows=3, rh=38, total='The quarter')
        self.grid(y - 16, self.B, [('Ways to close the gap', 'Past clients, a higher rate, a new offer'), ('Money I am still owed', 'Client, amount, due date'),
                                  ('Costs coming this quarter', 'Tax, renewals, equipment'), ('To set aside', 'Tax pot, buffer, time off')], checks=True)
        self.done()

    def capacity(self):
        top = self.head('Work and', 'capacity', 'Quarter', 'Before you promise yourself a goal, check that the hours exist. List what is already booked for the quarter.')
        sh = 62; yb = self.note('Leave about a fifth of your week unbooked. Goals need room, and so do surprises.') + sh + 2
        self.stats(yb - 2, ['Hours I can work a week', 'Hours already booked', 'Hours left for my goals'], h=sh, fill=None)
        self.table(top, [('Client or project', .34), ('Starts', .13), ('Ends', .13), ('Hours a week', .18), ('Fee', .22)], yb=yb + 12, rh=30)
        self.done()

    def qglance(self):
        top = self.head('Quarter at', 'a glance', 'Quarter', 'Three months side by side. Write the month names above the columns.')
        m = self.m; w = self.w; lw_ = 96; cw = (w - lw_) / 3
        rowsn = [('Goal moves', 1.3), ('Client deadlines', 1.3), ('Money dates', 1.0), ('Time off', 0.8), ('Keep in mind', 0.8)]
        y = top - 4
        for i in range(3):
            x = m + lw_ + i * cw
            lw = self.caps(x + 6, y - 10, 'Month', size=6.9, col=INK); self.hl(x + 6 + lw + 6, x + cw - 6, y - 12, col=INK)
        y -= 24
        unit = (y - self.B) / sum(k for _, k in rowsn)
        for name, k in rowsn:
            h = unit * k
            self.text(m, y - 20, name, 'FrM', 11.6, INK, maxw=lw_ - 8)
            for i in range(3):
                self.box(m + lw_ + i * cw + 3, y - h + 3, cw - 6, h - 6, col=LINE, lw=0.8, r=6)
            y -= h
        self.done()

    def qreview(self):
        top = self.head('Quarter', 'review', 'Quarter', 'An hour, away from your desk if you can. Fill this in before you set the next ninety day goals.')
        sh = 58; g = 14
        self.stats(top, ['Income this quarter', 'Goals reached', 'Days off taken'], h=sh)
        self.grid(top - sh - g, self.B, [('What moved', 'Proof, numbers, finished things'), ('What stalled, and why', None),
                                        ('Best client or project', 'And how to find more like it'), ('What I would not repeat', None),
                                        ('Still the right goals?', 'Keep, change or drop'), ('Carrying into next quarter', None)])
        self.done()

    # month ---------------------------------------------------------
    def mcal(self):
        top = self.head('Month at', 'a glance', 'Month'); m = self.m; w = self.w
        y = self.fields(top - 2, [('Month', .42), ('Focus of the month', .58)]) - 2
        cw = w / 7; rows = 6; rh = (y - 20 - self.B) / rows
        for i, d in enumerate(self.days):
            self.caps(m + i * cw + 5, y - 12, d, size=7.2, col=INK)
        gy = y - 20
        self.c.setStrokeColor(INK); self.c.setLineWidth(1.0); self.c.roundRect(m, gy - rows * rh, w, rows * rh, 7, stroke=1, fill=0)
        for r in range(1, rows): self.hl(m, m + w, gy - r * rh, col=LINE)
        for i in range(1, 7): self.vl(m + i * cw, gy - rows * rh, gy, col=LINE)
        self.done()

    def mplan(self):
        top = self.head('Month', 'plan', 'Month', 'Twenty minutes at the start of the month, with Thirteen weeks open next to you.')
        m = self.m; w = self.w; th = 70
        y = self.fields(top - 2, [('Month', .34), ('Income target', .38), ('Days off', .28)]) - 4
        self.box(m, y - th, w, th, fill=TINT)
        self.label(m + 14, y - 21, 'If one thing goes right this month, let it be'); self.hl(m + 14, m + w - 14, y - th + 17, col=INK)
        y -= th + 16
        y = self.table(y, [('Step toward a goal', .52), ('Which goal', .20), ('By', .16), ('Done', .12)], rows=6, rh=30, checkcol=3)
        self.grid(y - 16, self.B, [('Client work due', 'Project and date'), ('Also this month', 'Admin, renewals, people to contact')], checks=True)
        self.done()

    def mmoney(self):
        top = self.head('Month money', 'check', 'Month', 'Fifteen minutes on the last working day. Four numbers at the top, then the detail.')
        sh = 58
        self.stats(top, ['Target', 'Invoiced', 'Paid to me', 'Set aside'], h=sh)
        yb = self.strip('One money job for next month')
        self.table(top - sh - 16, [('Client', .26), ('For', .26), ('Invoiced', .16), ('Paid', .14), ('Still owed', .18)], yb=yb, rh=30, total='Totals')
        self.done()

    def steps(self):
        top = self.head('Small steps', 'tracker', 'Month', 'Results arrive late. Track the actions you control: pitches sent, hours of deep work, days you stopped on time.')
        m = self.m; w = self.w; lw_ = 150; n = 31; cw = (w - lw_) / n; rows = 7; bot = 96
        y = self.fields(top - 2, [('Month', .42)]) - 2
        for i in range(n):
            self.text(m + lw_ + i * cw + cw / 2, y - 12, '%d' % (i + 1), 'InM', 6.4, INK, center=True)
        gy = y - 18; rh = (gy - self.B - bot - 14) / rows
        for r in range(rows):
            yy = gy - r * rh
            self.hl(m, m + lw_ - 10, yy - rh / 2 - (cw - 2.4) / 2, col=INK)
            for i in range(n):
                self.box(m + lw_ + i * cw + 1.2, yy - rh / 2 - (cw - 2.4) / 2, cw - 2.4, cw - 2.4, col=LINE, lw=0.7, r=2)
        self.caps(m, gy + 6, 'Action', size=6.9, col=INK)
        self.lbox(m, self.B + bot, w, bot, 'What the month shows', hint='Which actions were easy to keep, and which need to be smaller', fill=TINT)
        self.done()

    def mreview(self):
        top = self.head('Month', 'review', 'Month', 'Fifteen minutes with a drink you like. Look back first, then forward.')
        sh = 58; g = 14
        self.stats(top, ['Income', 'Goal steps done', 'Days off'], h=sh)
        self.grid(top - sh - g, self.B, [('What moved my goals', None), ('What got in the way', None), ('Keep doing', None), ('Stop doing', None),
                                        ('One thing to try next month', None), ('Something good that happened', None)])
        self.done()

    # week ----------------------------------------------------------
    def weekplan(self):
        top = self.head('Week', 'plan', 'Week'); m = self.m; w = self.w
        y = self.fields(top - 2, [('Week of', .38), ('Week number', .28), ('Hours for goals', .34)]) - 2
        ph = 112
        self.box(m, y - ph, w, ph, fill=TINT)
        self.label(m + 14, y - 20, 'Three moves toward my goals. Client work goes below.', maxw=w - 28)
        for k in range(3):
            yy = y - 46 - k * 26
            self.text(m + 14, yy - 4, '%d' % (k + 1), 'FrI', 19, self.ac); self.hl(m + 36, m + w - 14, yy - 4, col=INK)
        y -= ph + 12
        dw = 92; half = (w - dw) / 2
        self.caps(m + dw, y - 2, 'Client work', size=6.8, col=INK); self.caps(m + dw + half + 12, y - 2, 'Goal work', size=6.8, col=self.ac)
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

    def scorecard(self):
        top = self.head('Weekly', 'scorecard', 'Week', 'Pick up to six actions you control and a weekly target for each. Count them every day. Results follow actions.')
        m = self.m; w = self.w; bh = 104; g = 14; cw = (w - g) / 2
        y = self.fields(top - 2, [('Week of', .42)]) - 4
        cols = [('Action I control', .31), ('Target', .11)] + [(d, .062) for d in self.days] + [('Total', .146)]
        yb = self.B + bh + g
        self.table(y, cols, rows=6, rh=(y - 22 - yb) / 6, first=[('Example: pitches sent', '5')], italic_first=1)
        self.lbox(m, self.B + bh, cw, bh, 'Results this week', hint='Replies, calls, signed work, income', fill=TINT)
        self.lbox(m + cw + g, self.B + bh, cw, bh, 'What I will change', hint='A smaller target is still a target', fill=TINT)
        self.done()

    def bizhour(self):
        top = self.head('An hour for', 'the business', 'Week', 'Same day every week, before client work starts. You are the only person who will ever book this meeting.')
        m = self.m; w = self.w; g = 22; cw = (w - g) / 2
        y = self.fields(top - 2, [('My day', .5), ('Time', .5)]) - 6
        L = [('Look', ['Read my three goals for the year', 'Open Thirteen weeks and find this week', 'Check the calendar two weeks ahead']),
             ('Money', ['Send invoices for finished work', 'Chase invoices past their due date', 'Move tax money to the tax pot'])]
        R = [('Plan', ['Choose three moves toward my goals', 'Block the hours for them first', 'Fill in Week plan']),
             ('Close', ['Fill in Week review for last week', 'Add up the Weekly scorecard', 'Add one line to the Wins list'])]
        st = min(40, (y - self.B - 2 * 38 + 16) / 8.6)
        yl = self.groups(m, y, cw, L, st)
        if yl + 16 < self.B - 1: WARN.append('bizhour overflow %s %.0f' % (self.tag, yl))
        yr = self.groups(m + cw + g, y, cw, R, st)
        yb = min(yl, yr) + 6
        if yb - self.B > 60:
            self.lbox(m, yb, cw, yb - self.B, 'Decided today', fill=TINT)
            self.lbox(m + cw + g, yb, cw, yb - self.B, 'A question to sit with', fill=TINT)
        else: WARN.append('bizhour no room for boxes ' + self.tag)
        self.done()

    def today(self):
        top = self.head('Today, toward', 'the goal', 'Week', 'For the days you set aside for your own plans. Do the goal step first, before the inbox.'); m = self.m; w = self.w
        self.field(m, top - 2, 'Date', w * 0.42)
        y = top - 26; oh = 118
        self.box(m, y - oh, w, oh, fill=TINT)
        self.label(m + 16, y - 22, 'One step toward a goal')
        self.text(m + 16, y - 39, 'Small enough to finish today. Done before I open my email.', 'FrI', 10.6, SOFT, maxw=w - 32)
        self.check(m + 16, y - oh + 24, 20); self.hl(m + 48, m + w - 16, y - oh + 24, col=INK, w=0.9)
        y -= oh + 22
        self.label(m, y, 'Client work today'); y -= 6
        for k in range(4):
            y -= 30; self.check(m, y); self.hl(m + 22, m + w, y)
        y -= 30
        g = 14; cw = (w - g) / 2; fh = 46; h = y - self.B - fh - 10
        self.lbox(m, y, cw, h, 'Calls and appointments', step=28)
        self.lbox(m + cw + g, y, cw, h, 'Can wait', hint='Things I am allowed to leave', step=28)
        self.field(m, self.B + 14, 'Hours on my goal', w * 0.44)
        self.field(m + w * 0.56, self.B + 14, 'I stopped work at', w * 0.44)
        self.done()

    def weekreview(self):
        top = self.head('Week', 'review', 'Week', 'Five minutes. Honest, short and kind.'); m = self.m; w = self.w
        sh = 78
        self.grid(top, self.B + sh + 14, [('What moved', 'Steps done, replies, finished things'), ('What got in the way', None),
                                         ('A win, however small', None), ('One change for next week', None)])
        self.box(m, self.B, w, sh, fill=TINT, col=TINT)
        self.label(m + 14, self.B + sh - 24, 'Goal moves done', col=INK)
        self.options(m + 136, self.B + sh - 26, ['None', 'One', 'Two', 'All three'], w - 150)
        self.label(m + 14, self.B + 20, 'My workload', col=INK)
        self.options(m + 136, self.B + 18, ['Too little', 'About right', 'Too much'], w - 150)
        self.done()

    # tools ---------------------------------------------------------
    def ladder(self):
        top = self.head('Goal', 'ladder', 'Tools', 'For a goal that feels too big. Start at the bottom with where you are today, and write one rung at a time.')
        m = self.m; w = self.w; dw = 104; lx = m + 34
        y = self.fields(top - 2, [('Goal', 1.0)]) - 6
        rows = [('The goal, reached', 'What is true on that day'), ('Step 5', None), ('Step 4', None), ('Step 3', None), ('Step 2', None),
                ('Step 1', 'Something I can do this week'), ('Where I am today', 'Honest starting point')]
        rh = (y - self.B) / len(rows)
        self.vl(m + 10, y - rh / 2, y - rh * (len(rows) - 0.5), col=INK, w=1.2)
        for i, (a, b) in enumerate(rows):
            yy = y - i * rh; cy = yy - rh / 2
            self.circ(m + 10, cy, 8, fill=self.ac if i in (0, len(rows) - 1) else WHITE)
            self.text(lx, cy + 10, a, 'FrM', 13, INK)
            if b: self.text(lx + sw(a, 'FrM', 13) + 10, cy + 10, b, 'FrI', 10, SOFT, maxw=w - 34 - dw - 24 - sw(a, 'FrM', 13))
            self.hl(lx, m + w - dw - 14, cy - 12, col=INK if i in (0, len(rows) - 1) else LINE)
            self.box(m + w - dw, cy - 17, dw, 34, r=6, fill=TINT if i == 0 else None)
            self.caps(m + w - dw + 8, cy + 7, 'Date', size=5.8, col=SOFT)
            if i: self.hl(lx, m + w, yy, col=HAIR)
        self.done()

    def obstacles(self):
        top = self.head('What could', 'get in the way', 'Tools', 'Name the obstacles on a calm day and decide your answer now. Most of them are easy to predict.')
        yb = self.note('An obstacle with a plan is a task. An obstacle without one is a worry.')
        self.table(top, [('What could stop me', .30), ('The early sign', .31), ('What I will do', .39)], yb=yb, rh=40,
                   first=[('Example: a rush job lands', 'I skip my goal hours twice', 'move them to Friday morning'),
                          ('Example: a slow month', 'bookings under half my target', 'write to five past clients')], italic_first=2)
        self.done()

    def rates(self):
        top = self.head('Raise my', 'rates', 'Tools', 'New clients get the new rate from today. Regular clients get a date and a friendly note. Wording is on Words for bigger asks.')
        m = self.m
        y = self.fields(top - 2, [('My rate now', .30), ('My new rate', .30), ('New clients from', .40)]) - 4
        yb = self.note('Give regular clients four to six weeks of notice, in writing.')
        self.table(y, [('Client', .26), ('Pays now', .15), ('New rate', .15), ('From', .14), ('Told on', .14), ('Agreed', .16)], yb=yb, rh=30, checkcol=5)
        self.done()

    def dream(self):
        top = self.head('Clients I', 'would love', 'Tools', 'Write real names. A list of twenty people you want to work with is a plan. "More clients" is a wish.')
        self.table(top, [('Client or company', .25), ('Why them', .23), ('Who could introduce me', .27), ('First step', .15), ('Done', .10)], yb=self.B, rh=30, checkcol=4)
        self.done()

    def streams(self):
        top = self.head('Where income', 'comes from', 'Tools', 'Write each source as a rough share out of ten, now and where you want it in a year.')
        m = self.m; w = self.w
        y = self.table(top, [('Source of income', .30), ('Share now', .15), ('Share I want', .17), ('Next step', .38)], rows=8, rh=34,
                       first=['One off projects', 'Retainers and repeat work', 'Day rate or hourly work', 'Products and templates', 'Teaching and talks'])
        yb = self.strip('If my biggest client left tomorrow, I would')
        self.grid(y - 16, yb, [('The source I want to grow', 'And why it suits me'), ('The source I rely on too much', 'And how to spread the risk')])
        self.done()

    def skills(self):
        top = self.head('Skills', 'to build', 'Tools', 'Choose one or two for the year. Pick the skills that let you charge more or enjoy the work more.')
        yb = self.note('Put the learning hours in Week plan, or they will not happen.')
        self.table(top, [('Skill', .24), ('What it makes possible', .30), ('How I will learn it', .24), ('By', .12), ('Done', .10)], yb=yb, rh=44, checkcol=4)
        self.done()

    def buffer(self):
        top = self.head('Savings', 'buffer', 'Tools', 'Money set aside for slow months makes it easier to say no to the wrong work. Color one box for each twentieth saved.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('Goal amount', .30), ('Months of costs it covers', .44), ('By', .26)]) - 6
        n = 10; g = 6; bw = (w - g * (n - 1)) / n; bh = 44
        for r in range(2):
            for i in range(n):
                k = r * n + i + 1
                x = m + i * (bw + g); yy = y - r * (bh + g)
                self.box(x, yy - bh, bw, bh, r=5, fill=TINT if k == 20 else None)
                self.text(x + bw / 2, yy - bh / 2 - 4, '%d' % (k * 5), 'FrI', 12.5, SOFT, center=True)
        y -= 2 * bh + g + 20
        self.text(m, y, 'Each box is five percent of the goal.', 'FrI', 10.2, SOFT)
        y -= 22
        self.table(y, [('Date', .16), ('Paid in', .20), ('Total so far', .22), ('Where it came from', .42)], yb=self.B, rh=29)
        self.done()

    def decide(self):
        top = self.head('Yes or', 'no', 'Tools', 'Run every new project through these eight questions before you answer. Sleep on anything that scores under five.')
        m = self.m; w = self.w; sh = 86
        y = self.fields(top - 2, [('Project', .44), ('Client', .30), ('Fee', .26)]) - 4
        qs = ['Does it pay my rate, or more?', 'Does it move one of my three goals?', 'Do I have the hours without dropping something?',
              'Would I be glad to show this work?', 'Is the brief clear enough to price?', 'Is the client easy to reach and quick to answer?',
              'Is the deadline realistic?', 'Would I still say yes if I were fully booked?']
        yb = self.B + sh + 14; rh = (y - yb) / len(qs)
        for i, q in enumerate(qs):
            yy = y - i * rh
            self.hl(m, m + w, yy, col=INK, w=1.2 if i == 0 else 0.7)
            self.text(m + 20, yy - rh / 2 - 5, '%d' % (i + 1), 'FrI', 17, self.ac, right=True)
            self.text(m + 34, yy - rh / 2 - 4, q, 'In', 11.2, INK, maxw=w - 34 - 116)
            self.yesno(m + w - 100, yy - rh / 2 - 4)
        self.hl(m, m + w, y - len(qs) * rh, col=INK, w=1.2)
        self.box(m, self.B, w, sh, fill=TINT, col=TINT)
        lw = self.label(m + 14, self.B + sh - 24, 'Yes answers', col=INK)
        self.box(m + 14 + lw + 10, self.B + sh - 34, 44, 26, r=5, fill=WHITE)
        self.text(m + w - 14, self.B + sh - 24, 'Under five: raise the price, change the terms or pass.', 'FrI', 10.4, INK, right=True, maxw=w - lw - 100)
        self.label(m + 14, self.B + 20, 'My answer', col=INK)
        self.options(m + 110, self.B + 18, ['Yes', 'Yes, at a higher fee', 'Not now', 'No, thank you'], w - 124)
        self.done()

    def asks(self):
        top = self.head('Words for', 'bigger asks', 'Tools', 'Borrow these, change the parts in brackets, and send before you can overthink it.')
        self.scriptpage(top, [('A new rate for a regular client', 'Hi [name], from [date] my rate for new work will be [new rate]. Work already agreed stays at the current rate. I am glad to talk it through.'),
                              ('Turning repeat work into a retainer', 'We have worked together [number] times this year. Would a monthly arrangement of [hours or tasks] for [fee] make planning easier for you?'),
                              ('The budget is too low', 'Thank you for sharing the budget. For [fee] I can do [smaller scope]. The full project as described would be [full fee].'),
                              ('Asking for a deposit', 'To book the dates I ask for [share] of the fee up front. The rest is due on [date or milestone].'),
                              ('Saying no and keeping the door open', 'This one is not the right fit for me at the moment. If [kind of work] comes up later, I would love to hear about it.')])
        self.done()

    # review --------------------------------------------------------
    def halfway(self):
        top = self.head('Halfway', 'check', 'Review', 'Six months in, or any time the year has drifted. Reread Three goals for the year first.')
        yb = self.strip('The one goal that matters most for the rest of the year')
        self.grid(top, yb, [('Goal 1: where it stands', 'Keep, change or drop'), ('Goal 2: where it stands', 'Keep, change or drop'),
                           ('Goal 3: where it stands', 'Keep, change or drop'), ('Income so far against target', 'And what explains the gap'),
                           ('What surprised me', None), ('What I will do differently', None)])
        self.done()

    def wins(self):
        top = self.head('Wins', 'list', 'Review', 'One line a week. Read the whole page before you price your next project.')
        self.table(top, [('Date', .14), ('The win', .46), ('What made it happen', .40)], yb=self.B, rh=30)
        self.done()

    def lessons(self):
        top = self.head('Lessons', 'log', 'Review', 'A late payment, a project that grew, a client who was not a fit. Write it down once so you only pay for it once.')
        self.table(top, [('Date', .12), ('What happened', .30), ('What it cost', .18), ('What I will do next time', .40)], yb=self.B, rh=40)
        self.done()

    def goalscore(self):
        top = self.head('Goals', 'scorecard', 'Review', 'At the end of the year, write the result next to each goal. A missed target with a clear lesson still counts.')
        m = self.m; w = self.w
        y = self.table(top, [('Goal', .34), ('Target', .18), ('Result', .18), ('Reached', .12), ('Carry on', .18)], rows=3, rh=44, checkcol=[3, 4])
        y -= 22
        self.label(m, y, 'Income', col=INK)
        y = self.table(y - 10, [('', .34), ('Floor', .22), ('Target', .22), ('Stretch', .22)], rows=2, rh=34, first=['My three figures', 'What I earned'])
        yb = self.strip('Next year in one sentence')
        self.grid(y - 16, yb, [('What made the difference', None), ('What I would tell myself a year ago', None)])
        self.done()

    # extras --------------------------------------------------------
    def hundred(self):
        top = self.head('Hundred', 'steps', 'Extras', 'Choose one action and do it a hundred times: a pitch, a post, an hour of practice. Color a circle each time.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('I am counting', .62), ('Started on', .38)]) - 8
        yb = self.note('You do not need to feel ready. You need to color the next circle.')
        n = 10; cw = w / n; rh = (y - yb) / n; r = min(cw, rh) / 2 - 5
        for k in range(100):
            cx = m + (k % n) * cw + cw / 2; cy = y - (k // n) * rh - rh / 2
            last = (k + 1) % 25 == 0
            self.circ(cx, cy, r, fill=TINT if last else None, col=INK if last else LINE, lw=1.0 if last else 0.8)
            self.text(cx, cy - 3.4, '%d' % (k + 1), 'FrI', 9.6, INK if last else SOFT, center=True)
        self.done()

    def chart(self):
        top = self.head('Income', 'chart', 'Extras', 'Write your own scale on the left and the months along the bottom. Color a bar at the end of each month.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('Year', .26), ('Each line is worth', .37), ('Monthly target', .37)]) - 8
        yb = self.note('Draw your monthly target as a line across the chart.')
        ax = 54; bot = yb + 26; levels = 10; gh = (y - bot) / levels; cw = (w - ax) / 12
        for k in range(levels + 1):
            yy = bot + k * gh
            self.hl(m + ax, m + w, yy, col=INK if k == 0 else HAIR, w=1.1 if k == 0 else 0.7)
            if k: self.hl(m, m + ax - 10, yy - 3, col=LINE)
        self.vl(m + ax, bot, y, col=INK, w=1.1)
        for i in range(12):
            x = m + ax + i * cw
            if i: self.vl(x, bot, y, col=HAIR)
            self.hl(x + 5, x + cw - 5, bot - 18, col=INK)
        self.vl(m + w, bot, y, col=HAIR)
        self.done()

    def rewards(self):
        top = self.head('Rewards', 'and rest', 'Extras', 'Decide the reward before you start. Freelancers skip this part, and then wonder why the goal felt flat.')
        yb = self.note('Small and certain beats large and someday.')
        self.table(top, [('When I', .40), ('I will', .40), ('Reached on', .20)], yb=yb, rh=38,
                   first=[('Example: sign the first retainer', 'take Friday off', '')], italic_first=1)
        self.done()

    def corner(self):
        top = self.head('People in', 'my corner', 'Extras', 'Working alone does not have to mean planning alone. Write names, then tell one of them your three goals.')
        yb = self.strip('The person I will tell my goals to, and when')
        self.grid(top, yb, [('Peers', 'Freelancers at my stage, to compare notes'), ('A step ahead', 'People doing what I want to do next'),
                           ('Send work my way', 'Clients and friends who refer me'), ('Keep me steady', 'People who ask how I am, not how busy')])
        self.done()

    def build(self):
        self.n = 1; self.cover(); self.howto(); self.contents()
        self.yearboxes(); self.yearnumbers(); self.clients(); self.timewent(); self.worked(); self.proud()
        self.goodyear(); self.incomegoal(); self.threegoals(); self.fourquarters(); self.yearglance(); self.timeoff(); self.notdoing()
        self.qgoals(); self.goalpage(); self.weeks13(); self.qmoney(); self.capacity(); self.qglance(); self.qreview()
        self.mcal(); self.mplan(); self.mmoney(); self.steps(); self.mreview()
        self.weekplan(); self.scorecard(); self.bizhour(); self.today(); self.weekreview()
        self.ladder(); self.obstacles(); self.rates(); self.dream(); self.streams(); self.skills(); self.buffer(); self.decide(); self.asks()
        self.halfway(); self.wins(); self.lessons(); self.goalscore()
        self.hundred(); self.chart(); self.rewards(); self.corner(); self.lined(); self.dots()
        self.c.save()
        return self.seen


if __name__ == '__main__':
    out = '/home/claude/book/out/goal/'
    os.makedirs(out, exist_ok=True)
    MON = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; SUN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    for size, tag, fn in [(letter, 'US Letter', 'US_Letter'), (A4, 'A4', 'A4')]:
        for days, dn in [(MON, 'Monday_Start'), (SUN, 'Sunday_Start')]:
            path = out + 'Goal_Planner_%s_%s.pdf' % (fn, dn)
            toc = G(out + '_toc.pdf', size, tag, days).build()
            seen = G(path, size, tag, days, toc).build()
            print(path, 'pages', seen[-1][2])
            if seen[-1][2] != fp.PAGES: WARN.append('page count %d != %d' % (seen[-1][2], fp.PAGES))
    print('WARNINGS', len(WARN))
    for x in sorted(set(WARN)): print(' ', x)
