# The Pricing and Proposal Planner: for freelancers who guess their prices and lose quotes to silence
# (know the floor, set prices, scope, propose, follow up, negotiate, review).
# Reuses class P (focus_planner.py), G (goal_planner.py), C (project_planner.py), M (money_planner.py), L (launch_planner.py)
# and N (first90_planner.py); keep all six.
# Builds 4 PDFs (US Letter and A4, Monday and Sunday start) into /home/claude/book/out/pricing/. Must print WARNINGS 0.
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import focus_planner as fp
from focus_planner import INK, SOFT, LINE, HAIR, CORAL, TINT, TEAL, MUST, SAGE, NAVY, WHITE, FULL, WARN, sw, letter, A4
from first90_planner import N

fp.NAME = 'The Pricing and Proposal Planner'
fp.PAGES = 52
fp.SEC.clear()
fp.SEC.update({'Start here': CORAL, 'My numbers': NAVY, 'My prices': TEAL, 'Scope': MUST, 'Proposal': CORAL, 'Follow up': SAGE,
               'Negotiate': TEAL, 'Review': NAVY, 'Routine': MUST, 'Extras': NAVY})
SEC = fp.SEC

# Page names used inside hints and in How to use; each must be a page title (checked at the end of the build).
NAMED = ['Paid hours, honestly', 'My floor rate', 'Service menu', 'One service, three sizes', 'My price list', 'Enquiry notes', 'Scope on a page',
         'Hours, three guesses', 'Price the project', 'Proposal outline', 'Before I send', 'Proposal tracker', 'Follow up plan', 'Before we talk',
         'Trade, do not drop', 'Quoted against real', 'Pricing hour', 'Proposal week', 'Quarterly price review', 'Won and lost', 'Month by month',
         'Talking about the budget', 'Raising my prices']
PCT = [10, 15, 20, 25, 30, 50]
PRICES = [100, 200, 300, 400, 500, 750, 1000, 1250, 1500, 2000, 2500, 3000, 4000, 5000, 7500, 10000]
RATES = [25, 40, 50, 60, 75, 100, 125, 150]
HOURS = [1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 30, 40, 60, 80]


def pct(p, k):
    n = p * k
    return '{:,}'.format(n // 100) if n % 100 == 0 else '{:,.2f}'.format(n / 100)


class R(N):
    FIND = [('I do not know my rate', 'My floor rate'), ('They asked for a quick price', 'Talking about the budget'),
            ('I always guess too few hours', 'Hours, three guesses'), ('No answer to my proposal', 'Follow up plan'),
            ('They want a discount', 'Trade, do not drop'), ('Time to raise my prices', 'Raising my prices')]

    def __init__(self, *a, **k):
        N.__init__(self, *a, **k)
        self.c.setTitle(fp.NAME + ' for Freelancers (' + self.tag + ')')
        self.c.setSubject('Undated planner for freelancers: set your rates, scope projects, write proposals, follow up and review your prices. For personal use.')

    # start here ----------------------------------------------------
    def cover(self):
        c = self.c; m = self.m; W, H = self.W, self.H
        c.setFillColor(TINT); c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(NAVY); c.rect(0, H - 16, W, 16, stroke=0, fill=1)
        self.caps(m, H - 62, 'Inkwell and Co', col=INK, size=6.8)
        self.caps(W - m, H - 62, 'Undated, start on any day', right=True, col=INK, size=6.8)
        c.setFillColor(INK); c.setFont('Fr', 78)
        c.drawString(m - 4, H - 232, 'The Pricing'); c.drawString(m - 4, H - 312, 'and Proposal')
        c.setFillColor(CORAL); c.setFont('FrI', 78); c.drawString(m - 4, H - 392, 'Planner.')
        if sw('and Proposal', 'Fr', 78) > self.w: WARN.append('cover title too wide ' + self.tag)
        self.text(m, H - 434, 'For freelancers. Know your number, say it, stand by it.', 'FrI', 18.4, TEAL, maxw=self.w)
        self.hl(m, W - m, H - 462, col=INK, w=1.3)
        x = m
        for i, t in enumerate(['Price.', 'Propose.', 'Follow up.']):
            self.sq(x, H - 496, 9, [CORAL, MUST, TEAL][i]); x += 17
            x += self.text(x, H - 497, t, 'FrM', 15.5, INK) + 24
        secs = [('My numbers', 'Floor rate, paid hours, what others charge', NAVY), ('My prices', 'Menu, three sizes, extras, rules, price list', TEAL),
                ('Scope', 'Enquiry notes, questions, hours, the price', MUST), ('Proposal', 'Outline, stages, options, terms, a last check', CORAL),
                ('Follow up', 'Tracker, a thirty day plan, words to use', SAGE), ('Negotiate', 'Limits, trades, calm words, yes and no', TEAL),
                ('Review', 'Won and lost, real rate, price review', NAVY), ('Routine', 'Proposal week, pricing hour, twenty boxes', MUST)]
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
        y = self.para(m, y, w, 'Pricing goes wrong in two places: before the quote, when the number is a guess, and after it, when nobody follows up. '
                      'This planner slows down the first and puts dates on the second, one page at a time.',
                      'Fr', 13.4, 20, INK)
        y -= 16
        steps = [('Know your floor', 'Paid hours, honestly and My floor rate give you the figure under which you are paying to work.'),
                 ('Set your prices', 'Service menu, One service, three sizes and My price list put every price in one place, decided on a calm day.'),
                 ('Scope before you quote', 'Enquiry notes, Scope on a page and Hours, three guesses come before Price the project, never after it.'),
                 ('Propose and follow up', 'Proposal outline, Before I send, Proposal tracker and Follow up plan carry a quote from draft to answer.'),
                 ('Talk, then learn', 'Before we talk and Trade, do not drop prepare the price talk. Quoted against real shows what to change next time.')]
        for i, (t, b) in enumerate(steps):
            self.text(m, y - 8, '%d' % (i + 1), 'FrI', 32, self.ac)
            self.text(m + 40, y, t, 'FrM', 14.5, INK)
            y = self.para(m + 40, y - 18, w - 40, b, 'In', 10.8, 15.5, SOFT) - 15 - (self.H - 792) / 8
        g = 14; cw = (w - g) / 2; bh = 104
        rh_ = [('For each enquiry', 'Six short pages', 'The Scope section.'), ('Every week', 'One hour', 'Pricing hour, Proposal week.'),
               ('Every quarter', 'One review', 'Quarterly price review.')]
        yt = y + 2 - (self.H - 792) / 8; g3 = 12; bw = (w - 2 * g3) / 3; rhh = yt - (self.B + bh + 14) - 24
        self.label(m, yt - 4, 'A rhythm that fits beside client work', col=INK)
        for i, (t1, t2, t3) in enumerate(rh_):
            x = m + i * (bw + g3); self.box(x, yt - 18 - rhh, bw, rhh)
            self.caps(x + 12, yt - 18 - 20, t1, size=6.8, col=INK)
            self.text(x + 12, yt - 18 - rhh / 2 - 8, t2, 'FrI', 15.5, self.ac, maxw=bw - 20)
            self.text(x + 12, yt - 18 - rhh + 13, t3, 'In', 9.2, SOFT, maxw=bw - 20)
        if rhh < 70: WARN.append('howto rhythm too short %s %.0f' % (self.tag, rhh))
        for i, (lab, txt) in enumerate([('Printing', 'Print at 100 percent or choose "fit to page". The margins leave room for a hole punch. '
                                         'The pages also work in any tablet app that lets you write on a PDF.'),
                                        ('Good to know', 'This planner organizes your pricing. It cannot promise clients or income, and it is not '
                                         'legal or tax advice. Check the rules where you live.')]):
            x = m + i * (cw + g); self.box(x, self.B, cw, bh, fill=TINT, col=TINT)
            self.label(x + 14, self.B + bh - 22, lab)
            yy = self.para(x + 14, self.B + bh - 40, cw - 28, txt, 'In', 9.8, 14, INK)
            if yy < self.B + 2: WARN.append('howto box overflow ' + self.tag)
        self.done()

    def contents(self):
        top = self.head('What is', 'inside', 'Start here', toc=False); m = self.m; w = self.w
        g = 30; cw = (w - g) / 2; lead = 13.0; gh = 22; gg = 6
        groups = []
        for s, t, n in self.toc:
            if not groups or groups[-1][0] != s: groups.append((s, []))
            groups[-1][1].append((t, n))
        heights = [gh + lead * len(g_[1]) + gg for g_ in groups]
        split = min(range(1, max(2, len(groups))), key=lambda k: max(sum(heights[:k]), sum(heights[k:])))
        fh = 92
        if max(sum(heights[:split]), sum(heights[split:])) - 12 > top - 8 - self.B - fh - 8: WARN.append('contents overflow ' + self.tag)
        pg = {t: n for _, t, n in self.toc}
        self.box(m, self.B, w, fh, fill=TINT, col=TINT)
        self.label(m + 14, self.B + fh - 20, 'Find your page fast', col=INK)
        fg = 18; fw = (w - 28 - 2 * fg) / 3
        for i, (a_, b_) in enumerate(self.FIND):
            x = m + 14 + (i % 3) * (fw + fg); yy = self.B + fh - 39 - (i // 3) * 30
            self.text(x, yy, a_, 'FrI', 10.8, INK, maxw=fw)
            tw = self.text(x, yy - 12.5, b_, 'In', 8.8, SOFT)
            self.text(x + fw, yy - 12.5, '%02d' % pg.get(b_, 0), 'FrI', 10, self.ac, right=True)
            if tw + 16 > fw: WARN.append('find too wide: ' + b_ + ' ' + self.tag)
            if self.toc and b_ not in pg: WARN.append('find missing: ' + b_)
        if self.toc:
            for nm in NAMED:
                if nm not in pg: WARN.append('named page missing: ' + nm)
        col = 0; y = top - 8
        for gi, (s, items) in enumerate(groups):
            if gi == split: col = 1; y = top - 8
            x = m + col * (cw + g)
            self.sq(x, y - 1.5, 7, SEC[s])
            self.caps(x + 14, y - 1, s, size=7.4, col=INK)
            self.hl(x, x + cw, y - 9, col=INK, w=0.9)
            y -= gh
            for t, n in items:
                self.text(x, y, t, 'In', 10.2, INK, maxw=cw - 24); self.text(x + cw, y, '%02d' % n, 'FrI', 10.8, SEC[s], right=True)
                y -= lead
            y -= gg
        self.done()

    # new parts -----------------------------------------------------
    def tries(self, y, ph, label, n=3, two=True):
        """Tinted box with numbered tries; two writing lines for each when two is True. Returns the y under the box."""
        m = self.m; w = self.w
        self.box(m, y - ph, w, ph, fill=TINT)
        self.label(m + 14, y - 20, label, maxw=w - 28)
        st = (ph - 44) / n
        for k in range(n):
            yy = y - 34 - k * st
            self.text(m + 14, yy - 22, '%d' % (k + 1), 'FrI', 19, self.ac)
            self.hl(m + 36, m + w - 14, yy - 22, col=INK)
            if two: self.hl(m + 36, m + w - 14, yy - 22 - min(24, st / 2), col=INK)
        return y - ph

    def lookup(self, top, yb, corner, heads, rows, cell, rowlab, blank=None):
        """Printed number table: zebra rows, first column in the serif, values right aligned. blank adds an empty last column."""
        m = self.m; w = self.w; c = self.c
        n = len(heads) + (1 if blank else 0); fw = w * 0.15; cw = (w - fw) / n; hh = 26
        rh = (top - hh - yb) / len(rows)
        for i in range(len(rows)):
            if i % 2 == 0:
                c.setFillColor(TINT); c.rect(m, top - hh - (i + 1) * rh, w, rh, stroke=0, fill=1)
        self.hl(m, m + w, top, col=INK, w=1.2)
        self.caps(m + 4, top - 16.5, corner, size=6.9, col=INK, sp=0.9, maxw=fw - 8)
        for j, h in enumerate(heads + ([blank] if blank else [])):
            self.caps(m + fw + (j + 1) * cw - 9, top - 16.5, h, size=7.4 if j < len(heads) else 6.6, col=self.ac if j < len(heads) else INK,
                      sp=0.9, right=True, maxw=cw - 8)
            self.vl(m + fw + j * cw, top - hh - len(rows) * rh, top - hh, col=HAIR if j else LINE)
        self.hl(m, m + w, top - hh, col=INK, w=0.7)
        for i, r in enumerate(rows):
            y = top - hh - i * rh
            self.text(m + 4, y - rh / 2 - 4, rowlab(r), 'FrM', 11.6, INK, maxw=fw - 8)
            for j in range(len(heads)):
                self.text(m + fw + (j + 1) * cw - 9, y - rh / 2 - 3.6, cell(r, j), 'In', 10.4, INK, right=True, maxw=cw - 12)
        self.hl(m, m + w, top - hh - len(rows) * rh, col=INK, w=1.2)
        if rh < 22: WARN.append('lookup rows tight p%d %s %.0f' % (self.n, self.tag, rh))

    # my numbers ----------------------------------------------------
    def p_stand(self):
        top = self.head('Where my', 'prices stand', 'My numbers', 'Tick only what is true today. Nothing here is a verdict. It shows where the next pages will help you most.')
        yb = self.strip('The price question I most want settled')
        how = ['I know my lowest workable rate', 'I know my paid hours in a usual week', 'My prices are written down in one place',
               'I raised a price in the last twelve months', 'I quote in writing, with an end date', 'I know how many quotes get a yes']
        feel = ['I can say my price without apologizing', 'I rarely discount on the spot', 'I know what I will not do for the money',
                'I follow up on the quotes I send', 'I can say no to work under my floor', 'Most projects pay what I planned']
        self.twolists(top - 4, yb, ('How I price now', how, NAVY), ('How it goes', feel, CORAL))
        self.done()

    def p_hours(self):
        top = self.head('Paid hours,', 'honestly', 'My numbers', 'For two ordinary weeks, note the hours you worked and the hours a client paid for. '
                        'The gap is often wider than it feels, and your floor rate depends on it.')
        sh = 62; yb = self.B + sh + 16
        rh = (top - 22 - yb) / 15
        self.table(top, [('Day', .17), ('Hours worked', .17), ('Hours paid for', .18), ('Where the rest went', .48)], rows=14, rh=rh,
                   first=[FULL[d] for d in self.days] * 2, total='Two weeks')
        self.hl(self.m, self.m + self.w, top - 22 - 7 * rh, col=INK, w=1.0)
        self.stats(self.B + sh, ['Paid hours in a week', 'Weeks I work in a year', 'Paid hours in a year'], h=sh)
        self.done()

    def p_floor(self):
        top = self.head('My floor', 'rate', 'My numbers', 'The floor is the rate under which you are paying to work. It is not your price. Your price starts above it.')
        sh = 62
        self.lettered(top, self.B + sh + 16, [
            ('A', 'What I pay myself in a year', 'Enough to live on, before tax', False),
            ('B', 'Business costs in a year', 'Software, equipment, insurance, fees, training', False),
            ('C', 'Tax and savings to set aside', 'Check what applies where you live', False),
            ('D', 'What the business must bring in', 'A plus B plus C', True),
            ('E', 'Paid hours in a year', 'From Paid hours, honestly', False),
            ('F', 'My floor rate for an hour', 'D divided by E', True),
            ('G', 'My floor rate for a day', 'F times the paid hours in one of my days', True)])
        self.stats(self.B + sh, ['The rate I quote from', 'Worked out on', 'Work it out again on'], h=sh)
        self.done()

    def p_others(self):
        top = self.head('What others', 'charge', 'My numbers', 'Ask peers, read public price lists, look at job boards and surveys in your field. '
                        'Note the source and the date. You are after a range, not one number to copy.')
        yb = self.note('A market price is a range. Find its low, middle and high, then decide where you stand.')
        self.table(top, [('Who or where', .24), ('Service', .24), ('Price or rate', .17), ('What is included', .23), ('Seen on', .12)], yb=yb, rh=34)
        self.done()

    def p_worth(self):
        top = self.head('What it is', 'worth to them', 'My numbers', 'Pick one service and one kind of client. A price is easier to say when you know what the work changes for the person paying.')
        y = self.fields(top - 2, [('Service', .5), ('Kind of client', .5)]) - 4
        yb = self.strip('In one sentence: what this work is worth to them')
        self.grid(y, yb, [('What it costs them not to do it', 'Lost time, lost sales, a problem that stays'), ('What they gain when it is done', 'Money, time, fewer worries'),
                          ('What they would pay elsewhere', 'An agency, an employee, another freelancer'), ('What makes my way safer', 'Experience, process, proof'),
                          ('How they would measure it', 'A number, a date, a reaction'), ('What a past client said', 'Their words, not mine')])
        self.done()

    def p_ways(self):
        top = self.head('Five ways', 'to charge', 'My numbers', 'No way is right for every job. Pay by the hour punishes you for getting faster. '
                        'A project price rewards it, but only when the scope is clear.')
        yb = self.strip('My main way to charge from now on, and why')
        self.table(top, [('Way to charge', .20), ('Fits when', .27), ('The risk for me', .25), ('I will use it for', .28)], rows=5, rh=(top - 22 - yb) / 5,
                   first=[['By the hour', 'The work is open ended'], ['By the day', 'Workshops, work on site'], ['By the project', 'Scope and end are clear'],
                          ['By the month', 'Steady, repeating work'], ['By the piece', 'Many similar items']])
        self.done()

    # my prices -----------------------------------------------------
    def p_menu(self):
        top = self.head('Service', 'menu', 'My prices', 'Everything you sell, on one page. The floor price is the hours times your floor rate. Your price sits above it, never on it.')
        yb = self.note('If a service has no price yet, it is not on the menu yet.')
        self.table(top, [('Service', .24), ('The client gets', .31), ('Hours it takes', .16), ('Floor price', .14), ('My price', .15)], yb=yb, rh=36)
        self.done()

    def p_sizes(self):
        top = self.head('One service,', 'three sizes', 'My prices', 'Three sizes turn "yes or no" into "which one". Make the middle one the size you would advise, '
                        'and price the large one so that you would be glad to do it.')
        y = self.fields(top - 2, [('Service', 1.0)]) - 4
        yb = self.strip('The size I expect most clients to choose')
        self.table(y, [('', .22), ('Small', .26), ('Middle', .26), ('Large', .26)], rows=6, rh=(y - 22 - yb) / 6,
                   first=['What they get', 'What is left out', 'Hours for me', 'Delivered in', 'Price', 'Best for'])
        self.done()

    def p_extras(self):
        top = self.head('Extras,', 'with a price', 'My prices', 'The things clients ask for on top. Price them now, and the answer to "could you also" becomes "yes, that is this much".')
        yb = self.note('An extra with a price is a choice. An extra without one becomes a free favor.')
        self.table(top, [('Extra', .27), ('What it covers', .33), ('Hours', .10), ('Price', .14), ('Offer it when', .16)], yb=yb, rh=34,
                   first=['Rush delivery', 'Extra round of changes', 'Extra meeting or call', 'Source files', 'Support after delivery'])
        self.done()

    def p_rules(self):
        top = self.head('My pricing', 'rules', 'My prices', 'Decide these on a calm day, so that you do not have to decide them in the middle of a call. A rule you wrote down is easier to keep.')
        self.numrows(top, self.B, [('Smallest job I take', 'An amount under which I say no kindly'), ('Rush work', 'What counts as rush, and what it adds'),
                                   ('Deposit', 'How much, and when work starts'), ('Discounts', 'When, how much, and what I ask in return'),
                                   ('Friends and good causes', 'Full price, a set rate, or a gift on purpose'),
                                   ('Changes', 'How many rounds, and the price after that')])
        self.done()

    def p_list(self):
        top = self.head('My price', 'list', 'My prices', 'The clean copy. Keep it where you answer enquiries and quote from it every time, so that the same work costs the same on a good day and on a bad one.')
        y = self.fields(top - 2, [('Valid from', .34), ('Review on', .33), ('Currency', .33)]) - 4
        yb = self.strip('Usual deposit, and days to pay')
        self.table(y, [('Service or extra', .40), ('Unit', .16), ('Price', .20), ('Never below', .24)], yb=yb, rh=30)
        self.done()

    def p_raise(self):
        top = self.head('Raising', 'my prices', 'My prices', 'New clients get the new price from today. Clients you already have get notice in writing. Plan it here, one client at a time.')
        m = self.m; w = self.w
        y = self.table(top, [('Client or service', .28), ('Price now', .14), ('New price', .14), ('From', .12), ('Told on', .12), ('Their answer', .20)], rows=6, rh=30)
        ph = 80; y -= 14
        self.box(m, y - ph, w, ph, fill=TINT, col=TINT)
        self.label(m + 14, y - 22, 'Words you can borrow', col=INK)
        yy = self.para(m + 14, y - 42, w - 28, 'From [date] my rate for [service] will be [new price]. Work we have already agreed stays at the current rate. '
                       'Thank you for the work we do together.', 'FrI', 11.6, 17, INK)
        if yy < y - ph + 4: WARN.append('raise words overflow ' + self.tag)
        self.grid(y - ph - 14, self.B, [('Why now', 'Costs, skill, demand, time since the last rise'), ('If a client says no', 'What I will offer, and where I stop')])
        self.done()

    # scope ---------------------------------------------------------
    def p_enquiry(self):
        top = self.head('Enquiry', 'notes', 'Scope', 'One page for each new enquiry. Fill it in during the first call or right after the first message, before memory tidies it up.')
        y = self.fields(top - 2, [('Name', .36), ('Company', .34), ('Date', .30)])
        y = self.fields(y - 2, [('Came through', .5), ('Reply by', .5)]) - 4
        yb = self.strip('Next step, and by when')
        self.grid(y, yb, [('What they asked for', 'In their words'), ('What they need it for', 'The reason behind the request'),
                          ('Dates', 'Start, deadline, anything fixed'), ('Money', 'A budget, a range, or nothing said yet'),
                          ('Who decides', 'And who else has a say'), ('My first feeling', 'Good fit, not sure, no')])
        self.done()

    def p_questions(self):
        top = self.head('Questions', 'before I quote', 'Scope', 'Ask before you name a number. A quote written on half the facts is a guess you will have to live with.')
        yb = self.strip('The answer that will change my price most')
        work = ['What should be different when it is done', 'What is fixed, and what is open', 'Who gives feedback, and who signs off',
                'What I will receive, and by when', 'What has been tried before', 'What would make this a success']
        money = ['Is there a budget or a range in mind', 'Who approves the spend', 'How and when invoices are paid', 'Whether a deposit is possible',
                 'Whether others are quoting too', 'When they will decide']
        self.twolists(top - 4, yb, ('About the work', work, MUST), ('About the money', money, TEAL))
        self.done()

    def p_budget(self):
        top = self.head('Talking about', 'the budget', 'Scope', 'Borrow these, change the parts in brackets, and say them out loud once before the call. Then stop talking and let them answer.')
        self.scriptpage(top, [('Asking for the budget', 'So that I suggest something that fits: is there a budget or a range you are working with for this?'),
                              ('When they will not say', 'That is fine. Projects like this usually land between [low] and [high] with me, depending on scope. Is that the range you had in mind?'),
                              ('When it is too low', 'Thank you for being open about it. For that budget I could do [smaller scope]. The full project as described would be nearer [figure].'),
                              ('When they want a quick figure', 'I would rather give you a figure I can stand behind. Give me until [day] and I will send it in writing, with what is included.'),
                              ('Saying the price out loud', 'For [scope] the price is [figure]. That includes [two things]. Shall I send it over in writing today?')])
        self.done()

    def p_scope(self):
        top = self.head('Scope', 'on a page', 'Scope', 'The price is only as clear as the scope. Write it so that a stranger could tell what is in and what is out.')
        y = self.fields(top - 2, [('Client', .40), ('Project', .60)]) - 4
        yb = self.strip('If the scope grows, this is how we handle it')
        self.grid(y, yb, [('Included', 'What I will deliver, item by item'), ('Not included', 'Say it now, not in week three'),
                          ('I assume that', 'Texts are final, access is given, one contact'), ('I need from them', 'Files, answers, approvals, and by when'),
                          ('Rounds of changes', 'How many, and what counts as a round'), ('Done means', 'How we both know it is finished')])
        self.done()

    def p_guess(self):
        top = self.head('Hours,', 'three guesses', 'Scope', 'List every stage, also the ones nobody sees. Guess each one three times. '
                        'The spread between best and worst shows how much you do not know yet.')
        yb = self.note('Plan with a figure between likely and worst case. The best case is a hope, not a plan.')
        self.table(top, [('Stage or task', .40), ('Best case', .15), ('Likely', .15), ('Worst case', .15), ('I plan with', .15)], yb=yb, rh=30,
                   first=['Calls, emails and admin', 'Changes after feedback'], total='Total hours')
        self.done()

    def p_price(self):
        top = self.head('Price', 'the project', 'Scope', 'Seven lines, top to bottom. Work it out here before you write it up, and check the result against your floor.')
        y = self.fields(top - 2, [('Client', .40), ('Project', .60)]) - 6
        sh = 62
        self.lettered(y, self.B + sh + 16, [
            ('A', 'Hours I plan with', 'The total from Hours, three guesses', False),
            ('B', 'My rate for this work', 'From My price list, never under the floor', False),
            ('C', 'Price of my time', 'A times B', True),
            ('D', 'Buffer for what I cannot see', 'Ten to twenty percent of C', False),
            ('E', 'Costs I pass on', 'Stock, fonts, printing, helpers', False),
            ('F', 'Extras they asked for', 'Rush, extra rounds, source files', False),
            ('G', 'The price', 'C plus D plus E plus F', True)])
        self.stats(self.B + sh, ['The figure I will quote', 'My floor for this job', 'Deposit'], h=sh)
        self.done()

    def p_pass(self):
        top = self.head('Quote', 'or pass', 'Scope', 'Not every enquiry needs a proposal. Give each line 0, 1 or 2. Ten or more: write it. Six to nine: ask more first. Five or less: thank them and pass.')
        yb = self.strip('My decision, and what I will tell them')
        self.table(top, [('Question', .56), ('0, 1 or 2', .14), ('Note', .30)], rows=7, rh=(top - 22 - yb) / 8, total='Total out of 14',
                   first=['The work is the kind I want more of', 'The budget can meet my price', 'The scope is clear enough to price',
                          'The person I talk to can decide', 'The dates fit my calendar', 'They were easy to deal with so far', 'It could lead to more work'])
        self.done()

    # proposal ------------------------------------------------------
    def p_outline(self):
        top = self.head('Proposal', 'outline', 'Proposal', 'Seven short parts, in this order. Notes are enough here. One or two pages are plenty for most projects, '
                        'and the client should find the price without searching.')
        self.numrows(top, self.B, [('Their situation', 'The problem, in their words'), ('The result', 'What will be different afterwards'),
                                   ('What I will do', 'Included, and what is not'), ('How it runs', 'Stages, dates, what I need from them'),
                                   ('The price', 'One figure or three options, and when to pay'), ('Why me', 'One similar project and its result'),
                                   ('Next step', 'How to say yes, and until when')])
        self.done()

    def p_first(self):
        top = self.head('The first', 'paragraph', 'Proposal', 'A client decides in the first lines whether you understood them. Start with their situation, not with yourself.')
        y = self.fields(top - 2, [('Client', .40), ('Project', .60)]) - 4
        yb = self.strip('The version I am using')
        ph = 184
        self.grid(y, yb + ph + 14, [('What they told me', 'Their words, as close as I can recall'), ('What is at stake for them', 'A date, a cost, a worry')])
        self.tries(yb + ph, ph, 'Three tries at the first two sentences')
        self.done()

    def p_stages(self):
        top = self.head('Stages', 'and dates', 'Proposal', 'Dates make a proposal believable, and they show the client their own part. Write what you need from them beside each stage.')
        y = self.fields(top - 2, [('Client', .40), ('Project', .60)]) - 6
        self.timeline(y, self.B, [('Start', 'Agreement signed, deposit paid, files received'), ('First version', 'What they will see, and in what form'),
                                  ('Feedback', 'From whom, in one reply, within how many days'), ('Second version', 'The changes from the first round'),
                                  ('Final delivery', 'Files, formats, handover'), ('Final invoice', 'Sent on delivery, due within how many days')])
        self.done()

    def p_options(self):
        top = self.head('Three', 'options', 'Proposal', 'One price invites a yes or a no. Three invite a choice. Recommend one in plain words, and never offer an option you would regret doing.')
        y = self.fields(top - 2, [('Client', .40), ('Project', .60)]) - 4
        yb = self.strip('The option I recommend, and the reason in one line')
        self.table(y, [('', .22), ('Option 1', .26), ('Option 2', .26), ('Option 3', .26)], rows=5, rh=(y - 22 - yb) / 5,
                   first=['Name', 'Included', 'Not included', 'Delivered by', 'Price'])
        self.done()

    def p_terms(self):
        top = self.head('Terms,', 'in plain words', 'Proposal', 'Tick what your proposal or agreement says. This page is a memory aid and not legal advice. Rules differ by country, so check the ones where you live.')
        yb = self.strip('Terms I will not work without')
        money = ['Deposit, and when work starts', 'When the rest is invoiced', 'Days to pay', 'What happens when payment is late', 'Costs the client pays directly',
                 'How long the price holds']
        work = ['Rounds of changes included', 'Price of work beyond the scope', 'What I need, and by when', 'What happens if the project stops',
                'Who owns the work, and from when', 'Whether I may show it']
        self.twolists(top - 4, yb, ('Money', money, CORAL), ('Work', work, TEAL))
        self.done()

    def p_note(self):
        top = self.head('Words for', 'the cover note', 'Proposal', 'The short message that carries the proposal. It names the scope, the price and the date, so the answer can be one line.')
        self.scriptpage(top, [('Sending the proposal', 'Thank you for the call on [day]. The proposal is attached. It covers [scope] for [price], with a start on [date]. I can hold that start until [date].'),
                              ('When there are three options', 'I have set out three ways to do this. I would choose the middle one, because [reason]. Tell me which fits, or what you would change.'),
                              ('Naming the next step', 'To go ahead, reply with a yes to option [number]. I will then send the agreement and the deposit invoice the same day.'),
                              ('When I am over their budget', 'The full scope comes to more than the figure you mentioned. Option 1 stays inside it. I have listed what it leaves out, so you can decide.'),
                              ('A short version', 'As promised: scope, dates and price on one page. The price holds until [date]. If you have questions, call me any time.')])
        self.done()

    def p_send(self):
        top = self.head('Before', 'I send', 'Proposal', 'One slow pass before it leaves. A wrong name or a sum that does not add up costs more trust than a higher price.')
        Lg = [('It is clear', ['Their problem comes first', 'The price is easy to find', 'Included and not included are listed']),
              ('It is right', ['Names and figures checked twice', 'The sums add up', 'The dates fit my calendar'])]
        Rg = [('It can be accepted', ['One clear way to say yes', 'An end date for the price', 'Payment terms are stated']),
              ('It is cared for', ['Read aloud once', 'Saved as a PDF with a clear name', 'Follow up date in my calendar'])]
        self.tickpage(top - 4, Lg, Rg, 'Still to fix', 'Sent on, and how')
        self.done()

    def p_sketch(self):
        top = self.head('Proposal', 'sketch', 'Proposal', 'Draw where each part will sit before you open a template. A reader should find the price and the next step within ten seconds.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('Client', .40), ('Project', .60)]) - 6
        yb = self.note('One page is often enough. If it needs two, the price belongs on the first.')
        g = 22; pw = w * 0.58; rw = w - pw - g
        self.caps(m, y - 2, 'The page', size=6.8, col=INK)
        self.box(m, yb, pw, y - 12 - yb, r=5)
        self.dotarea(m + 14, yb + 14, pw - 28, y - 26)
        x = m + pw + g
        self.sq(x, y - 9, 8); self.caps(x + 15, y - 8, 'Parts to place', size=8, col=INK); self.hl(x, x + rw, y - 16, col=INK, w=1.0)
        items = ['Client name and title', 'Their situation', 'The result', 'What I will do', 'Stages and dates', 'The price', 'Terms in short', 'Next step',
                 'My contact details']
        st = min(30, (y - 24 - yb - 96) / len(items))
        yy = self.checklist(x, y - 24, rw, items, size=10.2, step=st)
        self.lbox(x, yy - 8, rw, yy - 8 - yb, 'First thing they see', fill=TINT)
        if yy - 8 - yb < 70: WARN.append('sketch box short %s %.0f' % (self.tag, yy - 8 - yb))
        self.done()

    # follow up -----------------------------------------------------
    def p_tracker(self):
        top = self.head('Proposal', 'tracker', 'Follow up', 'Every proposal you send gets a row. In the last column write W for won, L for lost or N for no answer.')
        yb = self.note('A proposal without a follow up date is a wish. Write the date on the day you send it.')
        self.table(top, [('Client', .20), ('Project', .22), ('Sent on', .11), ('Value', .12), ('Holds until', .13), ('Follow up', .12), ('Result', .10)], yb=yb, rh=30)
        self.done()

    def p_plan(self):
        top = self.head('Follow up', 'plan', 'Follow up', 'Silence is not a no yet. People are busy, and your proposal is not their only task. Four polite notes, spaced out, are ordinary business.')
        y = self.fields(top - 2, [('Client', .40), ('Proposal sent on', .60)]) - 6
        self.timeline(y, self.B, [('Same day', 'Proposal sent, first follow up date set'), ('Day 3', 'A short check that it arrived, with one helpful detail'),
                                  ('Day 7', 'A question that is easy to answer'), ('Day 14', 'A reminder that the price and the start date run out'),
                                  ('Day 30', 'A kind last note that closes the file'), ('After that', 'A hello in three months, with no proposal attached')])
        self.done()

    def p_fwords(self):
        top = self.head('Words for', 'following up', 'Follow up', 'Short, kind and easy to answer. Each one gives the reader a reason to reply that is not guilt. Change the parts in brackets.')
        self.scriptpage(top, [('Day 3', 'A quick check that the proposal reached you. If anything in it is unclear, a two line reply is enough and I will explain.'),
                              ('Day 7', 'I have kept [start date] free for your project. Is there a question I can answer, or someone else who should see the proposal?'),
                              ('Day 14', 'The price and the start date in my proposal hold until [date]. After that I would need to check my calendar again. Would you like to go ahead?'),
                              ('Day 30', 'I have not heard back, so I will close this proposal for now. If the project returns, write to me any time and we will pick it up.'),
                              ('When they say not now', 'Thank you for telling me. May I check in again in [month]? Until then I wish you well with [their project].')])
        self.done()

    def p_asked(self):
        top = self.head('Questions', 'clients ask', 'Follow up', 'The same six questions come back with almost every proposal. Write your answers once, and you never have to invent them under pressure.')
        yb = self.note('Answer the question that was asked, in two sentences. Then stop.')
        self.table(top, [('They ask', .34), ('My answer, short and calm', .66)], rows=8, rh=(top - 22 - yb) / 8,
                   first=['Why does it cost that much', 'Can you do it for less', 'Can you start sooner', 'What if we need changes', 'Can we pay at the end',
                          'Can you do a test first'])
        self.done()

    # negotiate -----------------------------------------------------
    def p_before(self):
        top = self.head('Before', 'we talk', 'Negotiate', 'Ten minutes before a price talk. Decide your limits while you are calm, and you will not have to find them while someone waits.')
        y = self.fields(top - 2, [('Client', .38), ('Project', .36), ('Talk on', .26)]) - 4
        yb = self.strip('I will walk away if')
        self.grid(y, yb, [('The price I quoted', 'And what it includes'), ('My floor for this job', 'Under this I say no'),
                          ('What they may ask for', 'Less money, more work, more time to pay'), ('What I can take out', 'Scope that lowers the price fairly'),
                          ('What I can add instead', 'Something small that costs me little'), ('What I want in return', 'Faster payment, a longer term, a referral')])
        self.done()

    def p_trade(self):
        top = self.head('Trade,', 'do not drop', 'Negotiate', 'When the price goes down, something else has to change with it: the scope, the dates or the terms. Fill in your trades before you need them.')
        yb = self.note('A price that drops for no reason tells the client the first price was not real.')
        self.table(top, [('If they ask for', .30), ('I can offer', .35), ('And I ask for', .35)], rows=8, rh=(top - 22 - yb) / 8,
                   first=['A lower price', 'A faster delivery', 'More rounds of changes', 'Payment at the end', 'A small extra for free'])
        self.done()

    def p_hard(self):
        top = self.head('Words for', 'hard moments', 'Negotiate', 'Five things clients say, and a calm reply to each. Say yours slowly, then wait. The pause does more work than the words.')
        self.scriptpage(top, [('That is more than we expected', 'I understand. Which part matters most to you? I can show you what the price would be if we left [part] out or did it later.'),
                              ('Can you give us a discount', 'I keep my prices the same for every client. If the budget is fixed, I can take out [part], which brings it to [figure].'),
                              ('Someone else is cheaper', 'That may well be. My price covers [what makes it safe]. If that matters less for this project, the other offer could be the right one.'),
                              ('Could you do a free sample', 'I do not work unpaid, but I can do a small paid first step: [step] for [price]. If you go on, it counts toward the project.'),
                              ('There will be more work later', 'I would be glad of that. When the next project is agreed, I can offer a price for both. For this one the price is [figure].')])
        self.done()

    def p_talk(self):
        top = self.head('Price talk', 'notes', 'Negotiate', 'Write during the call or right after it. Then send a short summary the same day, so that both sides hold the same version.')
        y = self.fields(top - 2, [('Client', .40), ('Date', .25), ('With', .35)]) - 4
        yb = self.strip('Written summary sent on')
        self.grid(y, yb, [('What they said', 'As close to their words as I can'), ('What I said', 'Figures, dates, limits'),
                          ('What we agreed', 'To send back in writing today'), ('Still open', 'Who answers, and by when')])
        self.done()

    def p_yes(self):
        top = self.head('When it', 'is a yes', 'Negotiate', 'A yes on a call is a good start. It becomes a project when the points below are written down and the first payment has arrived, if you ask for one.')
        yb = self.strip('Thank you sent on, and the day they will next hear from me')
        wr = ['Scope, as in the proposal', 'Price, and what would change it', 'Deposit and payment dates', 'Start date and delivery date', 'Rounds of changes',
              'Who signs off the work']
        d1 = ['Agreement signed by both sides', 'Deposit invoice sent', 'Deposit received', 'Files and access in hand', 'Dates in my calendar',
              'Row updated in Proposal tracker']
        self.twolists(top - 4, yb, ('Put in writing', wr, TEAL), ('Done before day one', d1, CORAL))
        self.done()

    def p_no(self):
        top = self.head('When it', 'is a no', 'Negotiate', 'A no to a proposal is not a no to you. Ask once, kindly, what decided it. Many people will tell you, and the answer improves the next proposal.')
        y = self.fields(top - 2, [('Client', .38), ('Project', .36), ('Value', .26)]) - 4
        yb = self.strip('Thank you sent on, and when I will say hello again')
        self.grid(y, yb, [('What they said', 'The reason given'), ('What I think decided it', 'Price, timing, fit, someone they knew'),
                          ('What I would change', 'In the scope, the price or the proposal'), ('What I would keep', 'It was right, only not for them')])
        self.done()

    # review --------------------------------------------------------
    def p_wonlost(self):
        top = self.head('Won', 'and lost', 'Review', 'Move each proposal here when it is decided. After ten rows patterns show: the kind of client who says yes, and the reason that keeps coming back.')
        sh = 62; yb = self.B + sh + 16
        self.table(top, [('Client and project', .29), ('Value', .12), ('Won', .08), ('Lost', .08), ('Reason, in a few words', .27), ('Came through', .16)],
                   yb=yb, rh=30, checkcol=[2, 3])
        self.stats(self.B + sh, ['Proposals decided', 'Won', 'Share won'], h=sh)
        self.done()

    def p_months(self):
        top = self.head('Month', 'by month', 'Review', 'One row a month, from Proposal tracker and Won and lost. Share won is won divided by sent. Twelve rows show whether a price change helped, which no single month can.')
        yb = self.note('If nearly every quote gets a yes, your prices may have room to rise.')
        self.table(top, [('Month', .18), ('Sent', .12), ('Won', .12), ('Value sent', .20), ('Value won', .20), ('Share won', .18)], rows=12,
                   rh=(top - 22 - yb) / 13, total='Twelve months')
        self.done()

    def p_real(self):
        top = self.head('Quoted', 'against real', 'Review', 'Fill in a row when a project ends. This is the page that makes your next estimate better than your last one.')
        yb = self.note('Real rate is the price divided by the hours worked. Your next quote should learn from it.')
        self.table(top, [('Project', .26), ('Price', .13), ('Hours quoted', .155), ('Hours worked', .155), ('Real rate', .13), ('Over my floor', .17)],
                   yb=yb, rh=32, checkcol=5)
        self.done()

    def p_review(self):
        top = self.head('Quarterly', 'price review', 'Review', 'An hour every three months. Have Won and lost, Month by month and Quoted against real beside you before you change anything.')
        y = self.fields(top - 2, [('Date', .28), ('Next review', .34), ('Share won since then', .38)]) - 4
        sh = 78
        self.twoopts(sh, [('My prices feel', ['Too low', 'About right', 'High for now']), ('Clients say yes', ['Too easily', 'Often enough', 'Too rarely'])])
        self.grid(y, self.B + sh + 14, [('What sold well', 'Services, sizes, extras'), ('What nobody chose', 'Change it, rename it or drop it'),
                                       ('Where I earned under my floor', 'From Quoted against real'), ('What costs me more now', 'Tools, tax, living'),
                                       ('One price to raise', 'By how much, and from when'), ('One thing to stop offering', 'Or to offer only at full price')])
        self.done()

    def p_history(self):
        top = self.head('Price', 'history', 'Review', 'Every change to My price list gets a row, also the small ones. In a year this page answers the question of when you last raised a price.')
        yb = self.note('Keep the old prices. They show how far you have come.')
        self.table(top, [('Date', .13), ('Service', .27), ('Old price', .14), ('New price', .14), ('Why', .32)], yb=yb, rh=34)
        self.done()

    def p_learned(self):
        top = self.head('What I', 'have learned', 'Review', 'Once a quarter, after the price review. Short answers. Read the last one before you write the next proposal.')
        self.numrows(top, self.B, [('Estimates', 'Where my hours were off, and why'), ('Clients', 'Who paid well and was good to work with'),
                                   ('Proposals', 'What the winning ones had in common'), ('Talks', 'A sentence that worked, and one that did not'),
                                   ('Next', 'One change to my prices or my process')])
        self.done()

    # routine -------------------------------------------------------
    def p_week(self):
        top = self.head('Proposal', 'week', 'Routine'); m = self.m; w = self.w
        y = self.fields(top - 2, [('Week of', .34), ('Open proposals', .32), ('Enquiries waiting', .34)]) - 2
        ph = 112
        self.box(m, y - ph, w, ph, fill=TINT)
        self.label(m + 14, y - 20, 'Three things my quotes need this week', maxw=w - 28)
        for k in range(3):
            yy = y - 46 - k * 26
            self.text(m + 14, yy - 4, '%d' % (k + 1), 'FrI', 19, self.ac); self.hl(m + 36, m + w - 14, yy - 4, col=INK)
        y -= ph + 12
        dw = 92; half = (w - dw) / 2
        self.caps(m + dw, y - 2, 'To write or send', size=6.8, col=INK); self.caps(m + dw + half + 12, y - 2, 'Follow up with', size=6.8, col=CORAL)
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

    def p_hour(self):
        top = self.head('Pricing', 'hour', 'Routine', 'One hour a week keeps quotes moving and prices honest. Same day, same time, door closed.')
        yb = self.strip('My pricing hour is on, at')
        wk = ['Answer every open enquiry', 'Send the proposals that are due', 'Follow up where a date has come', 'Update Proposal tracker',
              'Move decided ones to Won and lost', 'Note real hours for finished work']
        mo = ['Fill in a row of Month by month', 'Read the reason for each no', 'Check my prices against the floor', 'Look at what others charge',
              'Tidy my proposal template', 'Thank a client who said yes']
        self.twolists(top - 4, yb, ('Every week', wk, MUST), ('Once a month', mo, TEAL))
        self.done()

    def p_twenty(self):
        top = self.head('Twenty', 'proposals', 'Routine', 'One box for each proposal you send. Write the client and the value inside, and color it when it is decided. '
                        'A tinted box is a moment to work out the share you won.')
        y = self.fields(top - 2, [('Started on', .30), ('Box 10 reached on', .35), ('Box 20 reached on', .35)]) - 6
        yb = self.note('Sending counts, whatever the answer. A proposal that was never sent cannot be won.')
        bh = self.boxes(y, yb, 20, 4, tint=(5, 10, 15, 20), g=8, big=16)
        if bh < 50: WARN.append('twenty boxes short %s %.0f' % (self.tag, bh))
        self.done()

    # extras --------------------------------------------------------
    def p_percent(self):
        top = self.head('Percent', 'at a glance', 'Extras', 'Deposits, buffers, discounts and rush fees without a calculator. Find the price in the first column and read across. The figures work in any currency.')
        yb = self.note('Price not listed? Add two rows: for 1,200 take the row for 1,000 plus the row for 200.')
        self.lookup(top, yb, 'Price', ['%d%%' % k for k in PCT], PRICES, lambda p, j: pct(p, PCT[j]), lambda p: '{:,}'.format(p))
        self.done()

    def p_rate(self):
        top = self.head('Hours', 'times rate', 'Extras', 'A quick check for estimates: hours down the side, hourly rate along the top. The figures work in any currency. The last column is for your own rate.')
        yb = self.note('Hours times rate is the price of your time. Buffer, costs and extras come on top.')
        self.lookup(top, yb, 'Hours', ['%d' % r for r in RATES], HOURS, lambda h, j: '{:,}'.format(h * RATES[j]), lambda h: '%d' % h, blank='Mine')
        self.done()

    def build(self):
        self.n = 1; self.cover(); self.howto(); self.contents()
        self.p_stand(); self.p_hours(); self.p_floor(); self.p_others(); self.p_worth(); self.p_ways()
        self.p_menu(); self.p_sizes(); self.p_extras(); self.p_rules(); self.p_list(); self.p_raise()
        self.p_enquiry(); self.p_questions(); self.p_budget(); self.p_scope(); self.p_guess(); self.p_price(); self.p_pass()
        self.p_outline(); self.p_first(); self.p_stages(); self.p_options(); self.p_terms(); self.p_note(); self.p_send(); self.p_sketch()
        self.p_tracker(); self.p_plan(); self.p_fwords(); self.p_asked()
        self.p_before(); self.p_trade(); self.p_hard(); self.p_talk(); self.p_yes(); self.p_no()
        self.p_wonlost(); self.p_months(); self.p_real(); self.p_review(); self.p_history(); self.p_learned()
        self.p_week(); self.p_hour(); self.p_twenty()
        self.p_percent(); self.p_rate()
        self.lined()
        self.c.save()
        return self.seen


if __name__ == '__main__':
    out = '/home/claude/book/out/pricing/'
    os.makedirs(out, exist_ok=True)
    MON = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; SUN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    for size, tag, fn in [(letter, 'US Letter', 'US_Letter'), (A4, 'A4', 'A4')]:
        for days, dn in [(MON, 'Monday_Start'), (SUN, 'Sunday_Start')]:
            path = out + 'Pricing_and_Proposal_Planner_%s_%s.pdf' % (fn, dn)
            toc = R(out + '_toc.pdf', size, tag, days).build()
            seen = R(path, size, tag, days, toc).build()
            print(path, 'pages', seen[-1][2])
            if seen[-1][2] != fp.PAGES: WARN.append('page count %d != %d' % (seen[-1][2], fp.PAGES))
    print('WARNINGS', len(WARN))
    for x in sorted(set(WARN)): print(' ', x)
