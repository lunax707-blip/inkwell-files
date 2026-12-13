# The Money and Admin Planner: invoices, tax, bills and paperwork for freelancers, week by week and month by month.
# Reuses class P (focus_planner.py), G (goal_planner.py) and C (project_planner.py); keep all three files.
# Builds 4 PDFs (US Letter and A4, Monday and Sunday start) into /home/claude/book/out/money/. Must print WARNINGS 0.
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import focus_planner as fp
import goal_planner as gp
import project_planner as pp
from focus_planner import INK, SOFT, LINE, HAIR, CORAL, TINT, TEAL, MUST, SAGE, NAVY, WHITE, FULL, WARN, sw, letter, A4
from goal_planner import MONTHS
from project_planner import C

fp.NAME = 'The Money and Admin Planner'
fp.PAGES = 52
fp.SEC = {'Start here': CORAL, 'Set up': NAVY, 'Week': TEAL, 'Month': MUST, 'Invoices': CORAL, 'Tax': SAGE, 'Year': TEAL,
          'Admin': MUST, 'Extras': NAVY}
SEC = fp.SEC


class M(C):
    def __init__(self, *a, **k):
        C.__init__(self, *a, **k)
        self.c.setTitle(fp.NAME + ' for Freelancers (' + self.tag + ')')
        self.c.setSubject('Undated money and admin planner for freelancers: invoices, tax, bills and paperwork. For personal use.')

    # start here ----------------------------------------------------
    def cover(self):
        c = self.c; m = self.m; W, H = self.W, self.H
        c.setFillColor(TINT); c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(NAVY); c.rect(0, H - 16, W, 16, stroke=0, fill=1)
        self.caps(m, H - 62, 'Inkwell and Co', col=INK, size=6.8)
        self.caps(W - m, H - 62, 'Undated, start in any month', right=True, col=INK, size=6.8)
        c.setFillColor(INK); c.setFont('Fr', 78)
        c.drawString(m - 4, H - 232, 'The Money'); c.drawString(m - 4, H - 312, 'and Admin')
        c.setFillColor(CORAL); c.setFont('FrI', 78); c.drawString(m - 4, H - 392, 'Planner.')
        self.text(m, H - 434, 'For freelancers. Invoices, tax, bills and paperwork.', 'FrI', 18.4, TEAL, maxw=self.w)
        self.hl(m, W - m, H - 462, col=INK, w=1.3)
        x = m
        for i, t in enumerate(['Know it.', 'Plan it.', 'Pay yourself.']):
            self.sq(x, H - 496, 9, [CORAL, MUST, TEAL][i]); x += 17
            x += self.text(x, H - 497, t, 'FrM', 15.5, INK) + 24
        secs = [('Set up', 'Money map, my numbers, pay plan, money rules', NAVY), ('Week', 'Money hour, money week, invoices to send', TEAL),
                ('Month', 'Plan, logs, month close, pay day, cash ahead', MUST), ('Invoices', 'Tracker, checklist, late payments, wording', CORAL),
                ('Tax', 'Tax pot, dates, quarters, costs by category', SAGE), ('Year', 'Year at a glance, chart, clients, buffer', TEAL),
                ('Admin', 'Folders, renewals, equipment, yearly admin', MUST), ('Extras', 'Waiting on, notes, dot grid', NAVY)]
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
        y = self.para(m, y, w, 'Freelance money is rarely a problem of sums. It is a problem of timing and of small jobs nobody reminds you to do: '
                      'the invoice not sent, the tax share not moved, the letter not opened. This planner gives each of those jobs a page and a day.',
                      'Fr', 13.4, 20, INK)
        y -= 16
        steps = [('Fill in Set up once', 'Money map, My numbers and the Pay myself plan take one quiet hour and guide everything after.'),
                 ('Keep one money hour a week', 'Weekly money hour is the checklist. Money week and the two invoice lists sit next to it.'),
                 ('Print a month set each month', 'Month plan, the two logs, Month close and Month in numbers follow one month to its end.'),
                 ('Move the tax share on the day you are paid', 'Tax pot keeps the count. Tax dates and Quarter summary keep the deadlines calm.'),
                 ('Look at the whole year twice', 'Year at a glance and Income chart show the shape of your income. Plan the buffer from it.')]
        for i, (t, b) in enumerate(steps):
            self.text(m, y - 8, '%d' % (i + 1), 'FrI', 32, self.ac)
            self.text(m + 40, y, t, 'FrM', 14.5, INK)
            y = self.para(m + 40, y - 18, w - 40, b, 'In', 10.8, 15.5, SOFT) - 15 - (self.H - 792) / 8
        g = 14; cw = (w - g) / 2; bh = 104
        rh_ = [('Every week', 'One hour', 'Money hour, invoices, inbox.'), ('Every month', 'Thirty minutes', 'Month close, then Pay day.'),
               ('Every quarter', 'One hour', 'Quarter summary, tax dates.')]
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
                                        ('Good to know', 'This planner helps you stay organized. It is not tax, legal or financial advice. '
                                         'Tax rules differ from country to country, so check yours or ask an accountant.')]):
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
        find = [('An invoice is late', 'Late payment plan'), ('Can I pay myself?', 'Pay day'), ('Will I run short?', 'Cash ahead'),
                ('Tax is due soon', 'Tax time checklist'), ('Paper is piling up', 'Paperwork inbox'), ('How was the year?', 'Year at a glance')]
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
    def lettered(self, top, yb, rows, bw=150):
        """Rows A, B, C with a title, an italic hint and an amount box; result rows get a tinted box."""
        m = self.m; w = self.w; rh = (top - yb) / len(rows)
        for i, (k, a, b, res) in enumerate(rows):
            y = top - i * rh
            self.hl(m, m + w, y, col=INK, w=1.2 if i == 0 else 0.7)
            self.text(m, y - rh / 2 - 11, k, 'FrI', 30, self.ac)
            self.text(m + 40, y - rh / 2 + 3, a, 'FrM', 13.5, INK, maxw=w - 40 - bw - 12)
            self.text(m + 40, y - rh / 2 - 13, b, 'FrI', 10.2, SOFT, maxw=w - 40 - bw - 12)
            self.box(m + w - bw, y - rh / 2 - 17, bw, 34, r=6, fill=TINT if res else None)
        self.hl(m, m + w, top - len(rows) * rh, col=INK, w=1.2)
        if rh < 44: WARN.append('lettered rows tight p%d %s %.0f' % (self.n, self.tag, rh))

    def tickpage(self, y, L, R, lab1, lab2):
        """Four printed checklists in two columns, then two tinted boxes for what is left."""
        m = self.m; w = self.w; g = 22; cw = (w - g) / 2
        st = min(40, (y - self.B - 2 * 38 + 16) / 8.6)
        yl = self.groups(m, y, cw, L, st); yr = self.groups(m + cw + g, y, cw, R, st)
        yb = min(yl, yr) + 6
        if yb - self.B > 60:
            self.lbox(m, yb, cw, yb - self.B, lab1, fill=TINT)
            self.lbox(m + cw + g, yb, cw, yb - self.B, lab2, fill=TINT)
        else: WARN.append('tickpage no room for boxes p%d %s' % (self.n, self.tag))

    def arrow(self, x, y, s=5):
        """Small filled arrowhead pointing right, tip at x, y."""
        c = self.c; c.setFillColor(INK); p = c.beginPath()
        p.moveTo(x, y); p.lineTo(x - s * 1.5, y + s); p.lineTo(x - s * 1.5, y - s); p.close(); c.drawPath(p, stroke=0, fill=1)

    # set up --------------------------------------------------------
    def moneymap(self):
        top = self.head('Money', 'map', 'Set up', 'Where money lands, and where it goes next. Draw the path once and every payment knows the way.')
        m = self.m; w = self.w
        pots = ['Tax pot', 'Business costs', 'My pay', 'Buffer']
        ph = 50; pg_ = 10; fh = 4 * ph + 3 * pg_; y = top - 4; yc = y - fh / 2
        aw = w * .19; bx = m + w * .27; bwid = w * .27; px = m + w * .64; pw = w * .36
        self.box(m, yc - 34, aw, 68, fill=TINT)
        self.caps(m + aw / 2, yc + 6, 'A client', col=INK, size=7.4, center=True); self.caps(m + aw / 2, yc - 9, 'pays', col=INK, size=7.4, center=True)
        self.hl(m + aw, bx - 2, yc, col=INK, w=1.0); self.arrow(bx - 1, yc)
        self.box(bx, yc - 62, bwid, 124)
        self.label(bx + 12, yc + 40, 'Business account', maxw=bwid - 20)
        for k, lab in enumerate(['Bank', 'Ends in']):
            yy = yc + 8 - k * 34
            lw = self.caps(bx + 12, yy, lab, col=INK, size=6.6); self.hl(bx + 12, bx + bwid - 12, yy - 20, col=INK)
        sx = bx + bwid + (px - bx - bwid) / 2
        self.hl(bx + bwid, sx, yc, col=INK, w=1.0)
        self.vl(sx, y - fh + ph / 2, y - ph / 2, col=INK, w=1.0)
        for i, lab in enumerate(pots):
            yy = y - i * (ph + pg_)
            self.hl(sx, px - 2, yy - ph / 2, col=INK, w=1.0); self.arrow(px - 1, yy - ph / 2)
            self.box(px, yy - ph, pw, ph, fill=TINT if i == 2 else None)
            self.label(px + 12, yy - 20, lab, col=INK)
            self.hl(px + 12, px + pw - 74, yy - ph + 13, col=INK)
            self.hl(px + pw - 62, px + pw - 30, yy - ph + 13, col=INK)
            self.text(px + pw - 26, yy - ph + 13, '%', 'FrI', 13, self.ac)
        y -= fh + 22
        yb = self.note('A free second account is enough for a tax pot. The money only has to sit apart.')
        self.table(y, [('Account', .24), ('Bank', .20), ('Used for', .36), ('I check it', .20)], yb=yb, rh=30)
        self.done()

    def mynumbers(self):
        top = self.head('My', 'numbers', 'Set up', 'The figures every other page leans on. Use an average of the last three months if you are not sure.')
        sh = 62
        self.lettered(top, self.B + sh + 16, [
            ('A', 'What my life costs each month', 'Home, food, transport, family, insurance', False),
            ('B', 'What my business costs each month', 'Software, fees, workspace, equipment', False),
            ('C', 'Tax to set aside each month', 'Your own rate, or ask an accountant', False),
            ('D', 'My minimum month', 'A plus B plus C', True),
            ('E', 'A good month', 'D plus savings and something for the buffer', True),
            ('F', 'Income I can count on', 'Retainers and work that repeats', False),
            ('G', 'The gap to close each month', 'D minus F', True)])
        self.stats(self.B + sh, ['Lowest month last year', 'Best month last year', 'Average month'], h=sh)
        self.done()

    def payplan(self):
        top = self.head('Pay myself', 'plan', 'Set up', 'Decide the split once. Then every payment is divided the same way, on the same day, without a debate.')
        m = self.m; w = self.w
        y = self.table(top, [('Pot', .24), ('Share of each payment', .26), ('Goes to this account', .30), ('Moved', .20)], rows=5, rh=32,
                       first=['Tax', 'Business costs', 'My pay', 'Buffer', ''], total='Together: 100 percent')
        y -= 20
        y = self.fields(y, [('My pay day is', .34), ('I pay myself', .33), ('Starting in', .33)]) - 4
        yb = self.note('A steady pay day from uneven income is what the buffer is for.')
        self.grid(y, yb, [('In a strong month', 'Where the extra goes, in order'), ('In a slow month', 'What I cut first, and what the buffer covers'),
                          ('I raise my pay when', 'For example: three months of costs saved'), ('I review this plan', 'Twice a year is enough')])
        self.done()

    def yeardates(self):
        top = self.head('A year of', 'money dates', 'Set up', 'Tax deadlines, renewals, insurance, yearly fees. Write each one in its month, then set a reminder a week before.')
        self.mgrid(top, self.B, MONTHS)
        self.done()

    def lives(self):
        top = self.head('Where', 'everything lives', 'Set up', 'One line for each kind of paper or file. The next time someone asks for a document, you will know where to look.')
        yb = self.note('Never write passwords on this page. Write where your password manager is.')
        self.table(top, [('What', .28), ('Where it is, on paper and on screen', .50), ('Checked', .22)], yb=yb, rh=30,
                   first=['Contracts', 'Invoices I sent', 'Receipts and bills', 'Bank statements', 'Tax returns', 'Tax office letters', 'Insurance papers',
                          'Business registration', 'Client files', 'Backups'])
        self.done()

    def rules(self):
        top = self.head('My money', 'rules', 'Set up', 'Seven decisions to make once, on a calm day. A rule you wrote down is easier to keep than one you only meant.')
        self.numrows(top, self.B, [('Invoices', 'When I send them, and my payment terms'), ('Late payments', 'When I remind, and what I add'),
                                   ('Deposits', 'How much, and for which projects'), ('Tax money', 'The share I move, and when'),
                                   ('My pay', 'The day and the amount'), ('Spending', 'What I check before I buy for the business'),
                                   ('Money hour', 'The day and the time, every week')])
        self.done()

    # week ----------------------------------------------------------
    def moneyhour(self):
        top = self.head('Weekly', 'money hour', 'Week', 'One hour, one timer, the same day every week. Start at the top and stop when it rings.')
        m = self.m; w = self.w; g = 22; cw = (w - g) * 0.56; rw = w - g - cw
        y = self.fields(top - 2, [('My money day', .5), ('Time', .5)]) - 4
        items = ['Send invoices for finished work', 'Tick off invoices that were paid', 'Chase invoices past their due date', 'Log income and move the tax share',
                 'Log expenses and file the receipts', 'Check bills due in the next ten days', 'Look at Cash ahead', 'Empty the Paperwork inbox']
        self.sq(m, y - 9, 8); self.caps(m + 15, y - 8, 'Every week', size=8, col=INK); self.hl(m, m + cw, y - 16, col=INK, w=1.0)
        self.checklist(m, y - 22, cw, items, ybot=self.B, size=10.4, step=28)
        x = m + cw + g
        self.lbox(x, y, rw, y - self.B, 'This week only', hint='Odd jobs that came up', checks=True, step=28)
        self.done()

    def moneyweek(self):
        top = self.head('Money', 'week', 'Week'); m = self.m
        y = self.fields(top - 2, [('Week of', .36), ('In the account on day one', .64)]) - 4
        y = self.table(y, [('Day', .20), ('Came in', .17), ('Went out', .17), ('Money job I did', .46)], rows=7, rh=29,
                       first=[FULL[d] for d in self.days], total='This week')
        self.grid(y - 16, self.B, [('To invoice this week', None), ('To chase this week', None)], checks=True)
        self.done()

    def tosend(self):
        top = self.head('Invoices', 'to send', 'Week', 'Write the line the moment a piece of work is finished, so nothing done goes unbilled.')
        yb = self.note('Finished on Friday, invoiced on Friday. Waiting earns nothing.')
        self.table(top, [('Client', .22), ('For', .30), ('Amount', .16), ('Work done on', .18), ('Sent', .14)], yb=yb, rh=30, checkcol=4)
        self.done()

    def chase(self):
        top = self.head('Payments', 'to chase', 'Week', 'Every invoice past its due date moves here. Follow the Late payment plan, one step at a time.')
        self.table(top, [('Client', .21), ('Invoice', .13), ('Amount', .14), ('Was due', .12), ('Reminder 1', .14), ('Reminder 2', .14), ('Paid', .12)],
                   yb=self.B, rh=30, checkcol=6, total='Still owed to me')
        self.done()

    def inbox(self):
        top = self.head('Paperwork', 'inbox', 'Week', 'Letters, forms, emails with something attached. Anything that needs a decision gets one line here.')
        yb = self.note('Touch each paper once: pay it, answer it, file it or bin it.')
        self.table(top, [('Date', .12), ('What arrived', .36), ('It needs', .26), ('By', .12), ('Done', .14)], yb=yb, rh=30, checkcol=4)
        self.done()

    # month ---------------------------------------------------------
    def mplan(self):
        top = self.head('Month', 'plan', 'Month'); m = self.m; w = self.w
        y = self.fields(top - 2, [('Month', .36), ('My minimum month', .34), ('Target', .30)]) - 6
        self.label(m, y, 'Money I expect', col=INK)
        y = self.table(y - 10, [('From', .30), ('For', .34), ('Amount', .18), ('Likely date', .18)], rows=6, rh=26, total='Expected')
        y -= 22
        self.label(m, y, 'Bills and costs due', col=INK)
        yb = self.strip('The one money job that matters most this month')
        self.table(y - 10, [('What', .46), ('Amount', .18), ('Due', .18), ('Paid', .18)], yb=yb, rh=26, checkcol=3, total='Due')
        self.done()

    def incomelog(self):
        top = self.head('Income', 'log', 'Month'); sh = 62
        y = self.fields(top - 2, [('Month', .40), ('My tax share', .30), ('Target', .30)]) - 4
        self.stats(self.B + sh, ['Received', 'Moved to the tax pot', 'Against my target'], h=sh)
        self.table(y, [('Date', .13), ('Client', .27), ('Invoice', .14), ('Amount', .16), ('To tax pot', .16), ('Moved', .14)], yb=self.B + sh + 16, rh=29,
                   checkcol=5, total='Total')
        self.done()

    def expenselog(self):
        top = self.head('Expense', 'log', 'Month')
        y = self.fields(top - 2, [('Month', .40), ('Budget for costs', .60)]) - 4
        yb = self.note('Tick Rebill for a cost the client pays back, and add it to the next invoice.')
        self.table(y, [('Date', .12), ('What', .30), ('Category', .20), ('Amount', .14), ('Receipt', .12), ('Rebill', .12)], yb=yb, rh=28,
                   checkcol=[4, 5], total='Total')
        self.done()

    def bills(self):
        top = self.head('Bills and', 'subscriptions', 'Month', 'Everything that renews on its own. Go through the list every three months with a pen.')
        yb = self.note('Not opened in a month? Cancel it. You can always come back.')
        self.table(top, [('Name', .28), ('Cost', .13), ('How often', .16), ('Renews on', .17), ('Auto pay', .13), ('Keep', .13)], yb=yb, rh=30,
                   checkcol=[4, 5], total='Each month')
        self.done()

    def mclose(self):
        top = self.head('Month', 'close', 'Month', 'Thirty minutes in the first week of the new month. Tick the four lists, then fill in Month in numbers.')
        y = self.fields(top - 2, [('Month', .5), ('Closed on', .5)]) - 6
        L = [('Income', ['Every payment is in the Income log', 'Tax share moved to the tax pot', 'Unpaid invoices chased']),
             ('Costs', ['Every expense is in the Expense log', 'Receipts filed', 'Rebill costs added to invoices'])]
        R = [('Bank', ['Statement read line by line', 'Unknown charges looked up', 'Bills for next month noted']),
             ('Pay', ['Pay day page filled in', 'Buffer topped up or used', 'Year at a glance updated'])]
        self.tickpage(y, L, R, 'Still open', 'Carry into next month')
        self.done()

    def mnumbers(self):
        top = self.head('Month in', 'numbers', 'Month', 'Seven figures, taken from the logs and not from memory. Ten minutes, right after Month close.')
        sh = 62
        self.lettered(top, self.B + sh + 16, [
            ('A', 'Income received', 'The total of the Income log', False),
            ('B', 'Business costs paid', 'The total of the Expense log', False),
            ('C', 'Tax share set aside', 'My tax share of A', False),
            ('D', 'What the month really earned', 'A minus B minus C', True),
            ('E', 'What I paid myself', 'From the Pay day page', False),
            ('F', 'Into the buffer, or out of it', 'D minus E', True),
            ('G', 'Invoices still unpaid', 'The total of Payments to chase', False)])
        self.stats(self.B + sh, ['Against last month', 'Biggest cost', 'Best paying client'], h=sh)
        self.done()

    def payday(self):
        top = self.head('Pay', 'day', 'Month', 'Run this page each time you pay yourself. Five minutes, and the guessing is over.')
        sh = 62
        y = self.fields(top - 2, [('Date', .30), ('Month', .34), ('Planned pay', .36)]) - 6
        self.lettered(y, self.B + sh + 16, [
            ('A', 'In the business account today', 'Look it up, do not guess', False),
            ('B', 'Bills due before the next pay day', 'From Month plan and Bills and subscriptions', False),
            ('C', 'Tax share not moved yet', 'It should be zero. If not, move it now', False),
            ('D', 'Kept back for the weeks ahead', 'Look at Cash ahead', False),
            ('E', 'What I can pay myself', 'A minus B minus C minus D', True),
            ('F', 'What I pay myself today', 'The planned pay, if E allows it', True)])
        self.stats(self.B + sh, ['From the buffer', 'Into the buffer', 'Next pay day'], h=sh)
        self.done()

    def cashahead(self):
        top = self.head('Cash', 'ahead', 'Month', 'The next eight weeks, one row each. Start with what is in the account, add what you are sure will arrive, take off what must be paid.')
        y = self.table(top, [('Week of', .15), ('Start', .14), ('Coming in', .15), ('Going out', .15), ('End', .14), ('Watch out for', .27)], rows=8, rh=32)
        yb = self.note('A week that ends below zero is an early warning, and early is good.')
        self.grid(y - 16, yb, [('Large costs coming', 'Tax, insurance, equipment'), ('If a week looks short', 'Chase, move a bill, use the buffer')])
        self.done()

    def mreview(self):
        top = self.head('Money month', 'review', 'Month', 'Four short answers while the month is still fresh. Skip the blame and look for the pattern.')
        yb = self.strip('One thing I will do differently next month')
        self.grid(top, yb, [('What went well', None), ('What surprised me', 'A bill, a late payer, a very good week'),
                           ('Where the money went', 'The three biggest costs'), ('What I put off', 'And the smallest first step')])
        self.done()

    # invoices ------------------------------------------------------
    def invtracker(self):
        top = self.head('Invoice', 'tracker', 'Invoices', 'Every invoice of the year in number order, with no gaps. The last row tells you the next number.')
        self.table(top, [('No.', .09), ('Date', .12), ('Client', .22), ('For', .22), ('Amount', .14), ('Due', .10), ('Paid on', .11)], yb=self.B, rh=29,
                   total='Total invoiced')
        self.done()

    def invcheck(self):
        top = self.head('Invoice', 'checklist', 'Invoices', 'What an invoice must show differs from country to country. Check the rules where you live, then add them below.')
        yb = self.strip('My payment terms, in one sentence')
        on = ['My name or business name, and address', 'The client name and address', 'Invoice number and date', 'What the work was, in plain words',
              'The amount, and tax if it applies', 'The due date', 'How to pay me']
        before = ['The figures match the quote', 'Costs to rebill are included', 'Order number added, if they use one', 'Goes to the person who pays',
                  'Saved as a PDF with a clear name', 'Written into the Invoice tracker', 'Reminder set for the due date']
        self.twolists(top - 4, yb, ('On every invoice', on, CORAL), ('Before I press send', before, TEAL))
        self.done()

    def lateplan(self):
        top = self.head('Late payment', 'plan', 'Invoices', 'Decide the steps now, while nobody owes you anything. Then follow them every time, for every client.')
        yb = self.strip('What my contract says about late payment')
        self.numrows(top, yb, [('On the due date', 'Check the account before anything else'), ('Three days late', 'A friendly reminder with the invoice attached'),
                               ('Ten days late', 'A firmer reminder that asks for a date'), ('Three weeks late', 'A phone call, then a short written summary'),
                               ('One month late', 'A final notice, and open work is paused')])
        self.done()

    def paidwords(self):
        top = self.head('Words for', 'getting paid', 'Invoices', 'Borrow these, change the parts in brackets, and send before you can overthink it.')
        self.scriptpage(top, [('Sending the invoice', 'Attached is invoice [number] for [project]. The total is [amount], due on [date]. Payment details are on the invoice. Thank you for the work together.'),
                              ('A friendly reminder', 'A quick note that invoice [number] for [amount] was due on [date]. I have attached it again in case it got lost. Could you tell me when it will be paid?'),
                              ('A firmer reminder', 'Invoice [number] is now [days] days past its due date. Please send the payment by [date], or tell me today if something is holding it up.'),
                              ('Pausing the work', 'I have paused work on [project] until invoice [number] is settled. As soon as the payment arrives I will pick it up again and confirm new dates.'),
                              ('They ask to pay later', 'I understand. I can split invoice [number] into [count] payments of [amount], due on [dates]. Please confirm in writing and I will send the new schedule.')])
        self.done()

    def clientpay(self):
        top = self.head('How my', 'clients pay', 'Invoices', 'One line per client. After a few invoices this page shows who pays on time and who needs a deposit.')
        yb = self.note('A client who always pays late gets a deposit, shorter terms or a higher price.')
        self.table(top, [('Client', .22), ('Terms', .13), ('Usually pays in', .19), ('Pays by', .16), ('Who to write to', .30)], yb=yb, rh=30)
        self.done()

    def deposits(self):
        top = self.head('Deposits and', 'retainers', 'Invoices', 'Money that arrives before the work. Track it apart from income you have already earned.')
        yb = self.note('Paid in advance is not earned yet. Leave it in the account until the work is done.')
        self.table(top, [('Client', .22), ('For', .25), ('Amount', .15), ('Due', .12), ('Received', .13), ('Worked off', .13)], yb=yb, rh=30, checkcol=[4, 5])
        self.done()

    # tax -----------------------------------------------------------
    def taxpot(self):
        top = self.head('Tax', 'pot', 'Tax', 'Move the share on the day a payment arrives, and write the new total. The pot should only shrink when tax is paid.')
        y = self.fields(top - 2, [('Year', .22), ('My tax share', .34), ('Pot is kept at', .44)]) - 4
        yb = self.note('The tax pot is not yours. It is only staying with you for a while.')
        self.table(y, [('Date', .14), ('Income received', .22), ('Share to move', .20), ('Moved', .12), ('Pot total now', .32)], yb=yb, rh=28, checkcol=3)
        self.done()

    def taxdates(self):
        top = self.head('Tax', 'dates', 'Tax', 'Every country has its own dates. Look them up once, write them here, and stop carrying them in your head.')
        y = self.table(top, [('What is due', .36), ('Date', .14), ('Amount', .16), ('Reminder set', .18), ('Done', .16)], rows=8, rh=29, checkcol=[3, 4])
        self.grid(y - 16, self.B, [('What I must keep, and how long', 'Ask once and write it here'), ('Who helps me', 'Accountant, tax office, helpline')])
        self.done()

    def quarter(self):
        top = self.head('Quarter', 'summary', 'Tax', 'Three months on one page, copied from Month in numbers. Useful every quarter, even if you file once a year.')
        y = self.fields(top - 2, [('Quarter', .5), ('Year', .5)]) - 4
        y = self.table(y, [('Month', .22), ('Income', .19), ('Costs', .19), ('Tax set aside', .21), ('Paid myself', .19)], rows=3, rh=34, total='Quarter total')
        yb = self.strip('One question for my accountant')
        self.grid(y - 16, yb, [('Tax paid this quarter', 'Amount, date and reference'), ('Still to pay or file', 'With the date'),
                               ('Biggest costs', 'Anything unusual this quarter'), ('Against last quarter', 'Up, down, and why')])
        self.done()

    def categories(self):
        top = self.head('Costs by', 'category', 'Tax', 'Add up the Expense logs once a quarter. At tax time this page is most of the work, already done.')
        yb = self.note('Which costs you may deduct depends on where you live. Ask before you assume.')
        self.table(top, [('Category', .32), ('Q1', .13), ('Q2', .13), ('Q3', .13), ('Q4', .13), ('Year', .16)], yb=yb, rh=29, total='Total',
                   first=['Software and subscriptions', 'Equipment', 'Workspace', 'Phone and internet', 'Travel', 'Training and books',
                          'Fees and insurance', 'Marketing', 'Helpers and suppliers', 'Bank and payment fees'])
        self.done()

    def travel(self):
        top = self.head('Travel', 'log', 'Tax', 'Business trips by car, train or plane. Write the reason on the same day. Nobody remembers it in spring.')
        self.table(top, [('Date', .12), ('From and to', .32), ('Reason', .28), ('Distance', .14), ('Cost', .14)], yb=self.B, rh=29, total='Total')
        self.done()

    def accountant(self):
        top = self.head('Questions for', 'my accountant', 'Tax', 'Collect them through the year and ask them in one go. One good meeting costs less than five emails.')
        yb = self.note('No accountant? Take the same list to a tax helpline or a freelancer group.')
        self.table(top, [('Question', .44), ('Answer', .44), ('Done', .12)], yb=yb, rh=42, checkcol=2)
        self.done()

    def taxtime(self):
        top = self.head('Tax time', 'checklist', 'Tax', 'Start four weeks before the deadline. With the pages of this planner filled in, it is an afternoon.')
        y = self.fields(top - 2, [('Tax year', .5), ('Deadline', .5)]) - 6
        L = [('Income', ['Invoice tracker complete', 'Income logs match the bank', 'Other income written down']),
             ('Costs', ['Costs by category added up', 'A receipt for every large cost', 'Travel log added up'])]
        R = [('Papers', ['Bank statements for the year', 'Last year\'s return to hand', 'Letters from the tax office']),
             ('After filing', ['Copy of the return saved', 'Payment date in my calendar', 'Tax share checked for next year'])]
        self.tickpage(y, L, R, 'Still missing', 'To ask about')
        self.done()

    # year ----------------------------------------------------------
    def yearglance(self):
        top = self.head('Year at', 'a glance', 'Year', 'One row per month, copied from Month in numbers. Start with any month. Twelve rows later you can see your year.')
        sh = 62; yb = self.B + sh + 16
        self.table(top, [('Month', .20), ('Income', .16), ('Costs', .16), ('Tax pot', .16), ('Paid myself', .16), ('Buffer', .16)], rows=12,
                   rh=(top - 22 - yb) / 13, total='Year')
        self.stats(self.B + sh, ['Best month', 'Lowest month', 'Average month'], h=sh)
        self.done()

    def chart(self):
        top = self.head('Income', 'chart', 'Year', 'Write your own scale on the left and the months along the bottom. Color a bar at the end of each month.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('Year', .26), ('Each line is worth', .37), ('My minimum month', .37)]) - 8
        yb = self.note('Draw your minimum month as a line across the chart.')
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

    def byclient(self):
        top = self.head('Income by', 'client', 'Year', 'Add up each client once a quarter. This page shows who really pays for your year.')
        yb = self.note('If one client is more than half of the year, finding a second one is your next project.')
        self.table(top, [('Client', .30), ('Q1', .13), ('Q2', .13), ('Q3', .13), ('Q4', .13), ('Year', .18)], yb=yb, rh=30, total='Total')
        self.done()

    def buffer(self):
        top = self.head('Savings', 'buffer', 'Year', 'Money set aside for slow months, so one late invoice is not an emergency. Color one box for each twentieth saved.')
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
        self.table(y, [('Date', .16), ('In or out', .20), ('Total now', .22), ('Why', .42)], yb=self.B, rh=29)
        self.done()

    def bigbuys(self):
        top = self.head('Big', 'purchases', 'Year', 'A laptop, a camera, a course, a chair. Plan them here so they come out of savings and not out of a good week.')
        yb = self.note('Wait thirty days before buying anything that costs more than a day of your work.')
        self.table(top, [('What', .26), ('Why I need it', .28), ('Cost', .13), ('Buy by', .13), ('Saved', .10), ('Bought', .10)], yb=yb, rh=36, checkcol=[4, 5])
        self.done()

    def yreview(self):
        top = self.head('Money year', 'review', 'Year', 'An hour at the end of the year with Year at a glance next to you.')
        yb = self.strip('One money goal for next year')
        self.grid(top, yb, [('What I earned, and from whom', None), ('What it cost to earn it', None), ('My best money decision', None),
                           ('My most expensive mistake', None), ('What I will stop paying for', None), ('What I will charge more for', None)])
        self.done()

    # admin ---------------------------------------------------------
    def foldermap(self):
        top = self.head('Folder', 'map', 'Admin', 'One structure for paper and for the computer. Choose the names once and use the same ones everywhere.')
        yb = self.note('Name files the same way every time: date first, then client, then what it is.')
        self.table(top, [('Folder', .28), ('What goes in', .48), ('Keep for', .24)], yb=yb, rh=32,
                   first=['Clients', 'Invoices sent', 'Receipts and bills', 'Bank', 'Tax', 'Contracts', 'Insurance', 'Templates'])
        self.done()

    def renewals(self):
        top = self.head('Contracts and', 'renewals', 'Admin', 'Insurance, domain names, licenses, memberships, a lease. Anything that carries on unless you stop it.')
        yb = self.note('The notice date matters more than the renewal date. Put that one in your calendar.')
        self.table(top, [('What', .26), ('With', .20), ('Cost', .12), ('Renews on', .15), ('Notice by', .15), ('Reviewed', .12)], yb=yb, rh=32, checkcol=5)
        self.done()

    def equipment(self):
        top = self.head('Equipment', 'list', 'Admin', 'For insurance, for tax, and for the day something breaks. Add a line each time you buy a tool for work.')
        self.table(top, [('Item', .30), ('Bought on', .16), ('Cost', .14), ('Warranty until', .20), ('Receipt kept', .20)], yb=self.B, rh=30, checkcol=4)
        self.done()

    def details(self):
        top = self.head('Business', 'details', 'Admin', 'What every form and every new client asks for. Copy from here instead of searching for it again.')
        yb = self.note('Keep this page at home, not in your bag.')
        self.grid(top, yb, [('Name and address', 'Exactly as on my invoices'), ('Registration and tax numbers', 'As far as they apply to me'),
                           ('Payment details', 'What a client needs to pay me'), ('Insurance', 'Provider, policy number, phone'),
                           ('Accountant or adviser', 'Name, email, phone'), ('My standard terms', 'Payment days, deposit, late payment')])
        self.done()

    def away(self):
        top = self.head('If I am', 'away', 'Admin', 'For a holiday, an illness or an emergency. Fill it in once and tell one person you trust where it is.')
        yb = self.note('Update this page before every long break.')
        self.grid(top, yb, [('Clients to tell', 'Name, and how to reach them'), ('Work in progress', 'What is open, and where the files are'),
                           ('Money that is due', 'Invoices out, bills that must be paid'), ('Who can step in', 'A freelancer I trust, and their number'),
                           ('Where things are', 'Folder map, this planner, keys'), ('Away message', 'Dates, and who to write to')])
        self.done()

    def yearadmin(self):
        top = self.head('Yearly', 'admin', 'Admin', 'Twelve jobs that come round once a year. Three per quarter is easier than twelve in one bad week.')
        y = self.fields(top - 2, [('Year', .5), ('My admin day each quarter', .5)]) - 6
        L = [('First quarter', ['This year\'s rates decided', 'Tax dates written down', 'A new Invoice tracker started']),
             ('Second quarter', ['Insurance cover reviewed', 'Unused subscriptions cancelled', 'Last year archived and backed up'])]
        R = [('Third quarter', ['Tax pot checked against the year', 'Big purchases planned', 'Contract and terms reread']),
             ('Fourth quarter', ['Every open invoice chased', 'Money year review filled in', 'Time off booked for next year'])]
        self.tickpage(y, L, R, 'Jobs of my own', 'Moved to next year')
        self.done()

    def safety(self):
        top = self.head('Backup and', 'safety check', 'Admin', 'Twice a year, twenty minutes. Tick what is true today, then fix one thing that is not.')
        yb = self.strip('The one thing I will fix, and the date of my next check')
        backups = ['Work files copied to a second place', 'Backup tested by opening a file', 'Invoices and receipts included', 'Receipt photos saved off the phone',
                   'Finished projects archived', 'Filled planner pages scanned']
        safe = ['Password manager in use', 'Two step login on email and bank', 'Bank alerts switched on', 'Logins from past clients removed',
                'Devices lock by themselves', 'Someone I trust knows where this is']
        self.twolists(top - 4, yb, ('Backups', backups, TEAL), ('Safety', safe, CORAL))
        self.done()

    # extras --------------------------------------------------------
    def waiting(self):
        top = self.head('Waiting', 'on', 'Extras', 'Forms, refunds, answers, signatures. Anything you asked for and have not received yet.')
        yb = self.note('Write the chase date when you ask. Then you can stop thinking about it.')
        self.table(top, [('Who', .20), ('What I am waiting for', .38), ('Asked on', .14), ('Chase on', .14), ('Got it', .14)], yb=yb, rh=30, checkcol=4)
        self.done()

    def build(self):
        self.n = 1; self.cover(); self.howto(); self.contents()
        self.moneymap(); self.mynumbers(); self.payplan(); self.yeardates(); self.lives(); self.rules()
        self.moneyhour(); self.moneyweek(); self.tosend(); self.chase(); self.inbox()
        self.mplan(); self.incomelog(); self.expenselog(); self.bills(); self.mclose(); self.mnumbers(); self.payday(); self.cashahead(); self.mreview()
        self.invtracker(); self.invcheck(); self.lateplan(); self.paidwords(); self.clientpay(); self.deposits()
        self.taxpot(); self.taxdates(); self.quarter(); self.categories(); self.travel(); self.accountant(); self.taxtime()
        self.yearglance(); self.chart(); self.byclient(); self.buffer(); self.bigbuys(); self.yreview()
        self.foldermap(); self.renewals(); self.equipment(); self.details(); self.away(); self.yearadmin(); self.safety()
        self.waiting(); self.lined(); self.dots()
        self.c.save()
        return self.seen


if __name__ == '__main__':
    out = '/home/claude/book/out/money/'
    os.makedirs(out, exist_ok=True)
    MON = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; SUN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    for size, tag, fn in [(letter, 'US Letter', 'US_Letter'), (A4, 'A4', 'A4')]:
        for days, dn in [(MON, 'Monday_Start'), (SUN, 'Sunday_Start')]:
            path = out + 'Money_and_Admin_Planner_%s_%s.pdf' % (fn, dn)
            toc = M(out + '_toc.pdf', size, tag, days).build()
            seen = M(path, size, tag, days, toc).build()
            print(path, 'pages', seen[-1][2])
            if seen[-1][2] != fp.PAGES: WARN.append('page count %d != %d' % (seen[-1][2], fp.PAGES))
    print('WARNINGS', len(WARN))
    for x in sorted(set(WARN)): print(' ', x)
