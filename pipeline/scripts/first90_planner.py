# The First 90 Days Planner: for new freelancers, from day one to a steady start (set up, first clients, first payments).
# Reuses class P (focus_planner.py), G (goal_planner.py), C (project_planner.py), M (money_planner.py) and L (launch_planner.py); keep all five.
# Builds 4 PDFs (US Letter and A4, Monday and Sunday start) into /home/claude/book/out/first90/. Must print WARNINGS 0.
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import focus_planner as fp
import launch_planner as lp
from focus_planner import INK, SOFT, LINE, HAIR, CORAL, TINT, TEAL, MUST, SAGE, NAVY, WHITE, FULL, WARN, sw, letter, A4
from launch_planner import L

fp.NAME = 'The First 90 Days Planner'
fp.PAGES = 52
fp.SEC.clear()
fp.SEC.update({'Start here': CORAL, 'Ground': NAVY, 'Offer': TEAL, 'Presence': SAGE, 'Clients': CORAL, 'Money': MUST, 'Ninety days': TEAL,
               'Week': NAVY, 'After': MUST, 'Extras': NAVY})
SEC = fp.SEC


class N(L):
    def __init__(self, *a, **k):
        L.__init__(self, *a, **k)
        self.c.setTitle(fp.NAME + ' for New Freelancers (' + self.tag + ')')
        self.c.setSubject('Undated planner for the first ninety days of freelancing: set up, first clients, first payments. For personal use.')

    # start here ----------------------------------------------------
    def cover(self):
        c = self.c; m = self.m; W, H = self.W, self.H
        c.setFillColor(TINT); c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(CORAL); c.rect(0, H - 16, W, 16, stroke=0, fill=1)
        self.caps(m, H - 62, 'Inkwell and Co', col=INK, size=6.8)
        self.caps(W - m, H - 62, 'Undated, start on any day', right=True, col=INK, size=6.8)
        c.setFillColor(INK); c.setFont('Fr', 78)
        c.drawString(m - 4, H - 232, 'The First'); c.drawString(m - 4, H - 312, '90 Days')
        c.setFillColor(CORAL); c.setFont('FrI', 78); c.drawString(m - 4, H - 392, 'Planner.')
        self.text(m, H - 434, 'For new freelancers. From day one to a steady start.', 'FrI', 18.4, TEAL, maxw=self.w)
        self.hl(m, W - m, H - 462, col=INK, w=1.3)
        x = m
        for i, t in enumerate(['Set up.', 'Find work.', 'Get paid.']):
            self.sq(x, H - 496, 9, [CORAL, MUST, TEAL][i]); x += 17
            x += self.text(x, H - 497, t, 'FrM', 15.5, INK) + 24
        secs = [('Ground', 'Why, starting numbers, ninety day map, set up', NAVY), ('Offer', 'Offer on a page, minimum rate, three sizes', TEAL),
                ('Presence', 'Profile check, portfolio, case study, proof', SAGE), ('Clients', 'People I know, leads, messages, quotes', CORAL),
                ('Money', 'First invoice, logs, tax pot, paying myself', MUST), ('Ninety days', 'Month plan, day tracker, three checks', TEAL),
                ('Week', 'Week plan, today, check in, quiet week', NAVY), ('After', 'Project review, words, the next ninety days', MUST)]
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
        y = self.para(m, y, w, 'The first three months of freelancing are rarely short of work to do. They are short of order. Everything seems urgent at once: '
                      'a name, a price, a website, a client. This planner puts those jobs in a line, so each day has one clear next step.',
                      'Fr', 13.4, 20, INK)
        y -= 16
        steps = [('Know where you start', 'Why I am doing this, Where I start and Ninety day map give you a reason, your numbers and a route.'),
                 ('Decide what you sell, and for how much', 'My offer on a page, My minimum rate and Three sizes turn a skill into something a client can buy.'),
                 ('Have something to show', 'Proof before clients, Portfolio plan and Profile check get you ready to be looked at.'),
                 ('Talk to people, every week', 'People I know, Lead list and Fifty messages keep the asking going when it feels awkward.'),
                 ('Count, then adjust', 'The checks on day 30, day 60 and day 90 show what is working, in numbers and in your own words.')]
        for i, (t, b) in enumerate(steps):
            self.text(m, y - 8, '%d' % (i + 1), 'FrI', 32, self.ac)
            self.text(m + 40, y, t, 'FrM', 14.5, INK)
            y = self.para(m + 40, y - 18, w - 40, b, 'In', 10.8, 15.5, SOFT) - 15 - (self.H - 792) / 8
        g = 14; cw = (w - g) / 2; bh = 104
        rh_ = [('Every work day', 'One message', 'Today page, Fifty messages.'), ('Every week', 'Twenty minutes', 'Week plan, check in.'),
               ('Every thirty days', 'One hour', 'Numbers, then the check.')]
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
                                        ('Good to know', 'This planner organizes your start. It cannot promise clients or income, and it is not '
                                         'legal or tax advice. Rules differ by country, so check yours.')]):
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
        find = [('What should I charge?', 'My minimum rate'), ('Nobody knows I exist', 'People I know'), ('I have nothing to show', 'Proof before clients'),
                ('A client wants a price', 'Quote on a page'), ('No work this week', 'A quiet week'), ('Is it working?', 'Day 90 check')]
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
            y -= gh
            for t, n in items:
                self.text(x, y, t, 'In', 10.2, INK, maxw=cw - 24); self.text(x + cw, y, '%02d' % n, 'FrI', 10.8, SEC[s], right=True)
                y -= lead
            y -= gg
        self.done()

    # helpers -------------------------------------------------------
    def plan3(self, top, yb, cols, step=27):
        """Three tall columns: colored square, caps heading, italic hint, printed tick items, then empty tick lines."""
        m = self.m; g = 16; cw = (self.w - 2 * g) / 3
        for i, (lab, hint, col, items) in enumerate(cols):
            x = m + i * (cw + g)
            self.sq(x, top - 10, 8, col); self.caps(x + 15, top - 9, lab, size=8, col=INK, maxw=cw - 16)
            self.hl(x, x + cw, top - 17, col=INK, w=1.0)
            self.text(x, top - 33, hint, 'FrI', 10.2, SOFT, maxw=cw)
            y = top - 60; k = 0
            while y > yb + 4:
                self.check(x, y)
                if k < len(items): self.text(x + 20, y + 3, items[k], 'In', 9.6, INK, maxw=cw - 20)
                else: self.hl(x + 20, x + cw, y)
                y -= step; k += 1
            if k < len(items) + 3: WARN.append('plan3 too few empty rows p%d %s' % (self.n, self.tag))

    def boxes(self, y, yb, n, cols, tint, g=7, big=15):
        """A grid of numbered boxes to date or color. tint: numbers that get a tinted box."""
        m = self.m; w = self.w; rows = (n + cols - 1) // cols
        bw = (w - g * (cols - 1)) / cols; bh = (y - yb - g * (rows - 1)) / rows
        for k in range(n):
            x = m + (k % cols) * (bw + g); yy = y - (k // cols) * (bh + g)
            t = (k + 1) in tint
            self.box(x, yy - bh, bw, bh, r=5, fill=TINT if t else None)
            self.text(x + 6, yy - big - 2, '%d' % (k + 1), 'FrI', big, self.ac if t else SOFT)
        return bh

    def twoopts(self, sh, rows):
        """Tinted box at the bottom with two rows of printed choices."""
        m = self.m; w = self.w
        self.box(m, self.B, w, sh, fill=TINT, col=TINT)
        (l1, o1), (l2, o2) = rows
        self.label(m + 14, self.B + sh - 24, l1, col=INK, maxw=130)
        self.options(m + 150, self.B + sh - 26, o1, w - 164)
        self.label(m + 14, self.B + 20, l2, col=INK, maxw=130)
        self.options(m + 150, self.B + 18, o2, w - 164)

    # ground --------------------------------------------------------
    def why(self):
        top = self.head('Why I am', 'doing this', 'Ground', 'Ten minutes before anything else. On a slow week this is the page you will want to read again.')
        y = self.fields(top - 2, [('Today', .34), ('Day one of my ninety days', .66)]) - 4
        yb = self.strip('In one sentence: what I want my working life to look like a year from now')
        self.grid(y, yb, [('Why I want to freelance', 'Freedom, money, the work, a change'), ('Why now', 'What changed, or what I am done with'),
                          ('What I am giving up', 'A salary, colleagues, certainty'), ('What would make it worth it', 'Even if the first months are thin')])
        self.done()

    def startfrom(self):
        top = self.head('Where', 'I start', 'Ground', 'Seven honest numbers. They decide how fast you need paid work and how choosy you can be. Use pencil.')
        sh = 62
        self.lettered(top, self.B + sh + 16, [
            ('A', 'What I need each month to live', 'Rent, food, bills, a little fun', False),
            ('B', 'What the business costs each month', 'Tools, software, insurance, fees', False),
            ('C', 'What I must bring in each month', 'A plus B, before tax', True),
            ('D', 'Savings I can lean on', 'Only money I am willing to use', False),
            ('E', 'Months my savings cover', 'D divided by C', True),
            ('F', 'Other income while I start', 'A part time job, a partner, benefits', False),
            ('G', 'Hours a week I can give this', 'Be honest about the rest of life', False)])
        self.stats(self.B + sh, ['Still employed until', 'The month I want full pay', 'My savings floor'], h=sh)
        self.done()

    def skills(self):
        top = self.head('What I', 'can sell', 'Ground', 'List everything people have paid you for, or thanked you for, in a job or outside it. Do not judge yet.')
        yb = self.note('The skill that feels too easy to charge for is often the one to sell first.')
        self.table(top, [('What I can do', .30), ('Who needed it before', .26), ('Proof I can show', .24), ('Enjoy', .10), ('Sell', .10)], yb=yb, rh=32,
                   checkcol=[3, 4])
        self.done()

    def map90(self):
        top = self.head('Ninety day', 'map', 'Ground', 'The whole start on one page. Tick what is done, cross out what does not fit you and add your own lines.')
        yb = self.note('This is a usual order, not a test. Paid work may arrive early. Take it, then come back.')
        self.plan3(top - 2, yb, [
            ('Days 1 to 30', 'Set up and get ready to be seen', CORAL,
             ['Starting numbers written', 'Rules where I live checked', 'Offer on a page', 'Minimum rate worked out', 'Two pieces of proof begun',
              'Profile says what I do', 'Twenty people told']),
            ('Days 31 to 60', 'Talk to people, send quotes', MUST,
             ['Lead list of thirty names', 'Five messages a week', 'Every message followed up', 'First calls held', 'First quote sent',
              'Case study written', 'Day 30 check done']),
            ('Days 61 to 90', 'Deliver, get paid, repeat', TEAL,
             ['First project delivered', 'First invoice sent', 'Tax pot started', 'Testimonial asked for', 'Referral asked for',
              'Day 60 check done', 'Next ninety days planned'])])
        self.done()

    def setup(self):
        top = self.head('Set up', 'checklist', 'Ground', 'The dull jobs, once. What you must do to register and pay tax depends on your country, so find out first and write it here.')
        y = self.fields(top - 2, [('Where I found the rules', .62), ('Checked on', .38)]) - 6
        Lg = [('Legal and tax', ['Found out how to register where I live', 'Asked what tax I must set aside', 'Read my job contract for side work rules']),
              ('Money', ['A separate account for work money', 'A simple way to send invoices', 'One place for every receipt'])]
        Rg = [('Tools', ['Work email with a tidy signature', 'Backup for my files, tested once', 'An agreement template I understand']),
              ('Being found', ['One page that says what I do', 'Three pieces of work to show', 'Profile updated where clients look'])]
        self.tickpage(y, Lg, Rg, 'Still open', 'Who I can ask')
        self.done()

    def rules(self):
        top = self.head('How I', 'will work', 'Ground', 'Nobody sets your hours now. Decide them yourself before a client does it for you.')
        yb = self.strip('The one rule I will not break')
        self.grid(top, yb, [('My working hours', 'Start, stop, days off'), ('Where I work', 'Desk, library, shared space'),
                           ('How clients reach me', 'And how fast I answer'), ('What I say no to', 'Work, prices, ways of working'),
                           ('How I look after myself', 'Movement, food, rest, daylight'), ('Who I talk to about work', 'Friends, a group, a mentor')])
        self.done()

    # offer ---------------------------------------------------------
    def offerpage(self):
        top = self.head('My offer', 'on a page', 'Offer', 'If your offer does not fit on this page yet, a client cannot repeat it to a colleague. Rewrite it as often as you need.')
        y = self.fields(top - 2, [('What I call myself', .5), ('Main service', .5)]) - 4
        yb = self.strip('The promise: after working with me, the client has')
        self.grid(y, yb, [('Who it is for', 'One kind of client, one line'), ('Who it is not for', 'Saying no builds trust'),
                          ('What they get', 'Things they can hold or use'), ('How it works', 'Steps from yes to finished'),
                          ('What it costs', 'From, or a range'), ('Why me', 'Experience, speed, a point of view')])
        self.done()

    def client(self):
        top = self.head('The client', 'I want', 'Offer', 'One real kind of client is easier to find than everyone. Think of a person or a company you know and write about them.')
        yb = self.strip('Three of them by name')
        self.grid(top, yb, [('Who they are', 'Size, field, the person who hires'), ('What they struggle with', 'The moment they look for help'),
                           ('What they tried before', 'And why it did not work'), ('What a good result looks like', 'In their words, not mine'),
                           ('Where they look for help', 'Sites, groups, people they ask'), ('What makes them hesitate', 'Price, time, trust')])
        self.done()

    def menu(self):
        top = self.head('Services', 'list', 'Offer', 'Everything you could offer, then a tick beside the two or three you will lead with. A short list is easier to buy from.')
        yb = self.note('You can do more than you offer. The list is for the client, not for your pride.')
        self.table(top, [('Service', .26), ('The client gets', .30), ('Takes me', .14), ('Price from', .16), ('Lead with', .14)], yb=yb, rh=34, checkcol=4)
        self.done()

    def minrate(self):
        top = self.head('My minimum', 'rate', 'Offer', 'Seven lines, top to bottom. The result is a floor, not a market price. Under it, you are paying to work.')
        sh = 62
        self.lettered(top, self.B + sh + 16, [
            ('A', 'What I need to live on in a year', 'Line A of Where I start, times 12', False),
            ('B', 'Business costs in a year', 'Line B of Where I start, times 12', False),
            ('C', 'Tax and savings to set aside', 'Ask what applies where you live', False),
            ('D', 'What I must bring in', 'A plus B plus C', True),
            ('E', 'Weeks I will work', '52 minus holidays, sick days, quiet weeks', False),
            ('F', 'Paid hours in a working week', 'Often about half of the hours worked', False),
            ('G', 'My minimum hourly rate', 'D divided by E, then divided by F', True)])
        self.stats(self.B + sh, ['Minimum day rate', 'The rate I will quote', 'What others charge'], h=sh)
        self.done()

    def packages(self):
        top = self.head('Three', 'sizes', 'Offer', 'The same service in three sizes gives a client a choice between your offers, not between you and someone else.')
        yb = self.strip('The size I will offer first, and to whom')
        self.table(top, [('', .25), ('Small', .25), ('Middle', .25), ('Large', .25)], rows=5, rh=(top - 22 - yb) / 5,
                   first=['What the client gets', 'What is not included', 'Time it takes me', 'Price', 'Best for'])
        self.done()

    def describe(self):
        top = self.head('What I do,', 'in plain words', 'Offer', 'Six short answers. The fourth is the one you will say at every introduction, so say it out loud first.')
        self.numrows(top, self.B, [('I help', 'Who, in words they would use'), ('To', 'The job I do for them'),
                                   ('So that', 'The result they care about'), ('In one sentence', 'Would a friend understand it?'),
                                   ('When someone asks', 'The short spoken version'), ('Short bio', 'Three lines for a profile')])
        self.done()

    def portfolio(self):
        top = self.head('Portfolio', 'plan', 'Offer', 'Choose the work that shows the service you want to sell, not everything you have ever made.')
        yb = self.note('Three strong pieces say more than twelve ordinary ones.')
        self.table(top, [('Piece of work', .30), ('Shows that I can', .34), ('Have it', .12), ('To make', .12), ('Online', .12)], yb=yb, rh=34,
                   checkcol=[2, 3, 4])
        self.done()

    # presence ------------------------------------------------------
    def findme(self):
        top = self.head('Where clients', 'find me', 'Presence', 'Two places kept up to date beat six that are half empty. Choose where your clients already look.')
        y = self.table(top, [('Place', .22), ('Who looks there', .28), ('What they see first', .32), ('Up to date', .18)], rows=5, rh=36, checkcol=3)
        yb = self.note('You do not need a full website on day one. One clear page is enough.')
        self.grid(y - 16, yb, [('My two main places', 'And why these'), ('Places I will leave for now', 'So I stop feeling bad about them')])
        self.done()

    def profile(self):
        top = self.head('Profile', 'check', 'Presence', 'Read your profile and your portfolio page as a busy stranger would, on a phone, in one minute.')
        yb = self.strip('Checked by someone outside my field, on')
        prof = ['Says who I help in the first line', 'Says what I do in plain words', 'Same name and picture everywhere', 'One clear way to contact me',
                'Spelling checked by someone else', 'Old jobs that do not fit removed']
        port = ['Best piece first', 'Each piece says what the problem was', 'Each piece says what I did', 'Results or kind words where I have them',
                'Reads well on a phone', 'Ends with how to hire me']
        self.twolists(top - 4, yb, ('My profile', prof, TEAL), ('My portfolio page', port, CORAL))
        self.done()

    def casestudy(self):
        top = self.head('Case study', 'outline', 'Presence', 'One page for each piece of work you want to show. Six short answers here, then write it up in your own voice.')
        self.numrows(top, self.B, [('The client', 'Who they are, in one line'), ('The problem', 'What was not working'),
                                   ('What I did', 'Steps, choices, time'), ('The result', 'A number, a change, a reaction'),
                                   ('Their words', 'Ask before you quote'), ('What to show', 'Images, links, before and after')])
        self.done()

    def proof(self):
        top = self.head('Proof before', 'clients', 'Presence', 'No clients yet does not mean nothing to show. Pick two of these four and finish them in the first month.')
        yb = self.strip('The first piece I will finish, and by when')
        self.grid(top, yb, [('A project I set myself', 'A real problem, solved as if paid'), ('Work for someone I know', 'A small job at a fair price'),
                           ('From my last job', 'Only what I am allowed to show'), ('Teaching what I know', 'A post, a guide, a short talk')], checks=True)
        self.done()

    # clients -------------------------------------------------------
    def network(self):
        top = self.head('People', 'I know', 'Clients', 'Old colleagues, managers, classmates, friends, family. Tell each of them what you now do. You are not asking for a favor.')
        yb = self.note('They may not need you. They may know someone who does.')
        self.table(top, [('Name', .22), ('How we know each other', .26), ('Might need or know', .22), ('Told', .10), ('Replied', .10), ('Thanked', .10)],
                   yb=yb, rh=30, checkcol=[3, 4, 5])
        self.done()

    def leads(self):
        top = self.head('Lead', 'list', 'Clients', 'Companies and people who fit The client I want. Add five a week and write why each one is on the list.')
        yb = self.note('A reason to write beats a perfect message. Find the reason first.')
        self.table(top, [('Company or person', .26), ('Why them', .28), ('Contact', .21), ('Sent', .10), ('Follow up on', .15)], yb=yb, rh=30, checkcol=3)
        self.done()

    def words(self):
        top = self.head('Words for', 'reaching out', 'Clients', 'Borrow these, change the parts in brackets, and send before you can overthink it.')
        self.scriptpage(top, [('Telling people you know', 'I have started working for myself as a [what you do]. I help [who] with [what]. If you hear of anyone who needs that, I would be glad of an introduction.'),
                              ('Writing to someone new', 'I saw [something specific] and liked [detail]. I help [who] with [what], and I have one idea for [their thing]. May I send it over?'),
                              ('Following up', 'I wrote on [date] about [topic]. I know inboxes fill up, so this is a short nudge. If it is not for you, say so and I will not write again.'),
                              ('Sending a quote', 'Thank you for the call. Attached is what I would do, how long it takes and what it costs. The price holds until [date]. Tell me what is unclear.'),
                              ('When the price is too high', 'I understand. I cannot lower the price for the same work, but I can make the job smaller. Here is what [amount] would cover.')])
        self.done()

    def fifty(self):
        top = self.head('Fifty', 'messages', 'Clients', 'One box for each person you write to or speak to about work. Put the date in the box. Replies are not the point here, asking is.')
        y = self.fields(top - 2, [('I send them at', .36), ('How many a week', .30), ('Started on', .34)]) - 6
        yb = self.note('Stuck at box one? Write to the kindest person on People I know.')
        bh = self.boxes(y, yb, 50, 10, tint=(10, 20, 30, 40, 50), g=7, big=13)
        if bh < 44: WARN.append('fifty boxes short %s %.0f' % (self.tag, bh))
        self.done()

    def followup(self):
        top = self.head('Follow up', 'tracker', 'Clients', 'Silence is rarely a no. Three short notes over two weeks, then leave the door open and move on.')
        yb = self.note('Each follow up adds something: a link, an idea, a date. Never only "just checking".')
        self.table(top, [('Who', .22), ('Sent on', .13), ('Day 3', .10), ('Day 7', .10), ('Day 14', .10), ('Their answer', .21), ('Next', .14)],
                   yb=yb, rh=31, checkcol=[2, 3, 4])
        self.done()

    def outreach(self):
        top = self.head('Outreach', 'by week', 'Clients', 'One row each week, counted from Fifty messages and your inbox. In a month the row that worked will stand out.')
        sh = 62; yb = self.B + sh + 16
        self.table(top, [('Week of', .16), ('Messages', .14), ('Replies', .12), ('Calls', .11), ('Quotes', .12), ('Won', .10), ('What I tried', .25)],
                   rows=13, rh=(top - 22 - yb) / 14, total='Ninety days')
        self.stats(self.B + sh, ['Replies per ten sent', 'Best week', 'What brought the most'], h=sh)
        self.done()

    def firstcall(self):
        top = self.head('First call', 'notes', 'Clients', 'Ask, then listen. The client should talk for most of the call. Print one for each conversation.')
        y = self.fields(top - 2, [('Who', .40), ('Date', .24), ('Found me through', .36)]) - 4
        yb = self.strip('My feeling after the call, in one line')
        self.grid(y, yb, [('What they need', 'In their words'), ('Why now', 'What happens if nothing is done'),
                          ('What finished looks like', 'How they will judge it'), ('Deadline and budget', 'Ask for both, plainly'),
                          ('Who decides', 'And who else has a say'), ('What I promised to send', 'And by when')])
        self.done()

    def quote(self):
        top = self.head('Quote on', 'a page', 'Clients', 'Work it out here before you write it up. Hours times your minimum rate is the floor. Quote above it.')
        y = self.fields(top - 2, [('Client', .40), ('Project', .60)]) - 4
        y = self.table(y, [('What is included', .50), ('Hours', .14), ('Price', .18), ('By', .18)], rows=7, rh=30, total='Total')
        yb = self.strip('Price holds until, and the date I will follow up')
        self.grid(y - 16, yb, [('Not included', 'Say it now, not in week three'), ('Terms', 'Deposit, payment days, changes')])
        self.done()

    def flags(self):
        top = self.head('Green flags,', 'red flags', 'Clients', 'Tick what you notice during the first call and the emails around it. You are choosing them as much as they are choosing you.')
        yb = self.strip('My rule when I see two red flags')
        green = ['They know what they want done', 'They have a date and a budget', 'They answer when they say they will', 'They ask how I like to work',
                 'They are happy to put it in writing', 'They have hired freelancers before']
        red = ['Wants a free sample first', 'It is urgent, but the brief is vague', 'Speaks badly of the last freelancer', 'Will not talk about money',
               'Offers more work later for less now', 'Changes the job while we talk']
        self.twolists(top - 4, yb, ('Green flags', green, SAGE), ('Red flags', red, CORAL))
        self.done()

    def yes(self):
        top = self.head('Before I', 'say yes', 'Clients', 'A short written agreement protects both sides. This list is a memory aid and not legal advice.')
        yb = self.strip('What I will do differently in the next agreement')
        agreed = ['What I will deliver', 'What is not included', 'The price and when it is paid', 'The deadline, and what I need by when',
                  'How many rounds of changes', 'Who owns the work, and from when']
        start = ['Agreement signed by both of us', 'Deposit received, if I ask for one', 'Files, access and contacts in hand', 'Dates in my calendar',
                 'A folder for this client', 'I know who signs off the work']
        self.twolists(top - 4, yb, ('Agreed in writing', agreed, TEAL), ('Before I start', start, CORAL))
        self.done()

    # money ---------------------------------------------------------
    def invoice(self):
        top = self.head('First', 'invoice', 'Money', 'What an invoice must show differs by country. Check your own rules once, write them in, then use this list every time.')
        yb = self.strip('My payment terms, in one sentence')
        on = ['My name, address and contact', 'Client name and address', 'Invoice number and date', 'What the work was, in plain words',
              'Amount, currency and any tax', 'Due date and how to pay']
        before = ['Matches the agreed price', 'Goes to the person who pays', 'Saved as a PDF with a clear name', 'Written into Income log',
                  'Reminder set for the due date', 'A thank you in the email']
        self.twolists(top - 4, yb, ('On the invoice', on, MUST), ('Before I send it', before, TEAL))
        self.done()

    def incomelog(self):
        top = self.head('Income', 'log', 'Money', 'Every invoice, in the order you send them. A tick when the money is in your account, not when it is promised.')
        self.table(top, [('Date', .12), ('Client', .22), ('For', .28), ('Amount', .16), ('Due', .11), ('Paid', .11)], yb=self.B, rh=29, checkcol=5,
                   total='Total')
        self.done()

    def costs(self):
        top = self.head('Costs', 'log', 'Money', 'Everything the business makes you pay, from day one. Keep the receipt even if you are not sure it counts.')
        yb = self.note('Before buying a tool, ask whether a client would notice it missing.')
        self.table(top, [('Date', .12), ('What I paid for', .36), ('Amount', .16), ('Monthly', .12), ('Needed', .12), ('Receipt', .12)], yb=yb, rh=29,
                   checkcol=[3, 4, 5], total='Total')
        self.done()

    def taxpot(self):
        top = self.head('Tax', 'pot', 'Money', 'Each time a client pays, move a share to a separate account on the same day. Then that money is never yours to miss.')
        y = self.fields(top - 2, [('Share I set aside', .36), ('Into this account', .64)]) - 4
        yb = self.note('Ask your tax office or an accountant what applies to you. This page keeps the habit.')
        self.table(y, [('Date', .12), ('Payment from', .27), ('Amount in', .17), ('Set aside', .17), ('Moved', .11), ('Pot now', .16)], yb=yb, rh=30,
                   checkcol=4)
        self.done()

    def monthnum(self):
        top = self.head('Month in', 'numbers', 'Money', 'Seven figures from your logs, not from memory. Fill it in on the last day of each of your three months.')
        sh = 62
        self.lettered(top, self.B + sh + 16, [
            ('A', 'Invoices sent', 'The month total from Income log', False),
            ('B', 'Money that arrived', 'Only what is in the account', False),
            ('C', 'Business costs', 'The month total from Costs log', False),
            ('D', 'Set aside for tax', 'From Tax pot', False),
            ('E', 'Left for me', 'B minus C minus D', True),
            ('F', 'What I need each month to live', 'Line A of Where I start', False),
            ('G', 'Over or short', 'E minus F', True)])
        self.stats(self.B + sh, ['Still owed to me', 'Savings now', 'Months my savings cover'], h=sh)
        self.done()

    def payself(self):
        top = self.head('Paying', 'myself', 'Money', 'Income arrives in lumps. Pay yourself one steady amount on one fixed day, and let the work account take the bumps.')
        y = self.fields(top - 2, [('Pay day', .26), ('Amount I aim for', .36), ('From this account', .38)]) - 4
        y = self.table(y, [('Month', .20), ('Money in', .16), ('Paid myself', .18), ('From savings', .18), ('Savings left', .16), ('On time', .12)],
                       rows=6, rh=32, checkcol=5)
        yb = self.note('A thin month at the start is normal. Three in a row is a reason to change the plan.')
        self.grid(y - 16, yb, [('If a month is short', 'What I cut, what I use'), ('If a month is good', 'Buffer first, then a treat')])
        self.done()

    # ninety days ---------------------------------------------------
    def monthplan(self):
        top = self.head('Month', 'plan', 'Ninety days', 'Print three, one for each thirty days. Start from Ninety day map and choose what this month is for.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('Month', .18), ('From', .24), ('To', .24), ('Income aim', .34)]) - 2
        ph = 112
        self.box(m, y - ph, w, ph, fill=TINT)
        self.label(m + 14, y - 20, 'Three things this month is for', maxw=w - 28)
        for k in range(3):
            yy = y - 46 - k * 26
            self.text(m + 14, yy - 4, '%d' % (k + 1), 'FrI', 19, self.ac); self.hl(m + 36, m + w - 14, yy - 4, col=INK)
        y -= ph + 14
        self.grid(y, self.B, [('Find work', 'Messages, calls, places to show up'), ('Do the work', 'Projects, deadlines, deliveries'),
                             ('Build the business', 'Set up, proof, money jobs'), ('Look after me', 'Rest, people, days off')], checks=True)
        self.done()

    def ninetyboxes(self):
        top = self.head('Ninety', 'days', 'Ninety days', 'One box a day. Color it if you did one thing to find work or build the business. Tinted boxes are your three checks.')
        y = self.fields(top - 2, [('Day 1 is', .30), ('Day 30 is', .35), ('Day 90 is', .35)]) - 6
        yb = self.note('Days off count. Mark them with a small sun and do not make them up.')
        bh = self.boxes(y, yb, 90, 10, tint=(30, 60, 90), g=6, big=11.5)
        if bh < 30: WARN.append('ninety boxes short %s %.0f' % (self.tag, bh))
        self.done()

    def checkpoint(self, day, when, items, strip, opts):
        top = self.head('Day %d' % day, 'check', 'Ninety days', when)
        y = self.fields(top - 2, [('Date', .26), ('Income so far', .37), ('Messages so far', .37)]) - 4
        sh = 78
        self.twoopts(sh, opts)
        yb = self.B + sh + 14
        sth = 64; m = self.m
        self.box(m, yb, self.w, sth, fill=None)
        self.label(m + 14, yb + sth - 20, strip, maxw=self.w - 28)
        self.hl(m + 14, m + self.w - 14, yb + 16, col=INK)
        self.grid(y, yb + sth + 14, items)
        self.done()

    def firsts(self):
        top = self.head('A list', 'of firsts', 'Ninety days', 'Write the date beside each one as it happens. On a hard day, this page is the evidence that you are moving.')
        yb = self.note('The first no belongs on the list. It means you asked.')
        self.table(top, [('The first', .34), ('Date', .16), ('What I want to remember', .50)], rows=12, rh=(top - 22 - yb) / 12,
                   first=['Message sent', 'Reply', 'Call with a possible client', 'Quote sent', 'No', 'Yes', 'Invoice sent', 'Payment in my account',
                          'Kind word from a client', 'Day off without guilt', 'Client who came back', 'Referral'])
        self.done()

    # week ----------------------------------------------------------
    def weekplan(self):
        top = self.head('Week', 'plan', 'Week'); m = self.m; w = self.w
        y = self.fields(top - 2, [('Week of', .36), ('Days so far', .30), ('Paid hours planned', .34)]) - 2
        ph = 112
        self.box(m, y - ph, w, ph, fill=TINT)
        self.label(m + 14, y - 20, 'Three things that matter this week', maxw=w - 28)
        for k in range(3):
            yy = y - 46 - k * 26
            self.text(m + 14, yy - 4, '%d' % (k + 1), 'FrI', 19, self.ac); self.hl(m + 36, m + w - 14, yy - 4, col=INK)
        y -= ph + 12
        dw = 92; half = (w - dw) / 2
        self.caps(m + dw, y - 2, 'Paid work and set up', size=6.8, col=INK); self.caps(m + dw + half + 12, y - 2, 'Finding work', size=6.8, col=CORAL)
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

    def daypage(self):
        top = self.head('Today,', 'one step', 'Week', 'One thing for a client or the business, one thing to find work. On most days in the first ninety, that is enough.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('Date', .34), ('Day number', .30), ('I stop at', .36)]) - 2
        oh = 104; g = 14; cw = (w - g) / 2
        for k, (lab, hint) in enumerate([('The one thing', 'For a client, or for the business'), ('Finding work', 'A message, a follow up, a post')]):
            x = m + k * (cw + g)
            self.box(x, y - oh, cw, oh, fill=TINT)
            self.label(x + 14, y - 22, lab, col=self.ac if k == 0 else CORAL)
            self.text(x + 14, y - 38, hint, 'FrI', 10.3, SOFT, maxw=cw - 28)
            self.check(x + 14, y - oh + 22, 18); self.hl(x + 42, x + cw - 14, y - oh + 22, col=INK, w=0.9)
        y -= oh + 22
        self.label(m, y, 'If there is time left'); y -= 6
        for k in range(4):
            y -= 29; self.check(m, y); self.hl(m + 22, m + w, y)
        y -= 28
        fh = 46; h = y - self.B - fh - 10
        self.lbox(m, y, cw, h, 'Who I spoke to', hint='Names go on People I know', step=27)
        self.lbox(m + cw + g, y, cw, h, 'Notes', hint='Ideas, worries, things to look up', step=27)
        self.field(m, self.B + 14, 'Tomorrow starts with', w * 0.56)
        self.field(m + w * 0.62, self.B + 14, 'Box colored', w * 0.38)
        self.done()

    def checkin(self):
        top = self.head('Weekly', 'check in', 'Week', 'Ten minutes at the end of the week. Honest, short and kind.')
        sh = 78
        self.grid(top, self.B + sh + 14, [('What got done', 'Paid work and business work'), ('Who I talked to about work', 'Messages, calls, meetings'),
                                         ('What got in the way', None), ('One change for next week', None)])
        self.twoopts(sh, [('Finding work', ['Not at all', 'A little', 'Every day']), ('This week felt', ['Hard', 'Mixed', 'Good'])])
        self.done()

    def quiet(self):
        top = self.head('A quiet', 'week', 'Week', 'No paid work this week is not a day off and not a disaster. It is time for these. Tick six and call it a good week.')
        yb = self.strip('What I did with this quiet week')
        find = ['Write to three people I have worked with', 'Follow up on every open quote', 'Ask one happy client for a referral', 'Add ten names to Lead list',
                'Answer a question where clients ask', 'Tell one new person what I do']
        biz = ['Finish one portfolio piece', 'Write up a case study', 'Bring Income log and Costs log up to date', 'Improve one line of my profile',
               'Learn one thing a client asked for', 'Take one real day off']
        self.twolists(top - 4, yb, ('Find work', find, CORAL), ('Build the business', biz, TEAL))
        self.done()

    def hardday(self):
        top = self.head('On a', 'hard day', 'Week', 'Every freelancer has days when it feels like a mistake. Fill this in before you decide anything.')
        yb = self.note('Then read Why I am doing this and A list of firsts. Decide tomorrow.')
        self.grid(top, yb, [('What happened', 'Only the facts'), ('What I am telling myself', 'The story on top of the facts'),
                           ('What I have done so far', 'Look at Ninety days'), ('Who I can call', 'Someone who will listen'),
                           ('One small thing I can do today', 'Twenty minutes, then stop'), ('What can wait until tomorrow', None)])
        self.done()

    # after ---------------------------------------------------------
    def projreview(self):
        top = self.head('First project', 'review', 'After', 'Half an hour after your first paid job is delivered. Use it again after the second and the third.')
        y = self.fields(top - 2, [('Client', .40), ('Project', .60)]) - 4
        yb = self.strip('Asked for a testimonial and a referral on')
        self.grid(y, yb, [('What went well', None), ('What took longer than I thought', 'And by how much'),
                          ('What the client said', 'In their words'), ('Hours quoted, hours worked', 'What I earned for each hour'),
                          ('What I will change next time', 'In the quote, the brief, the process'), ('Would I work with them again', 'And why')])
        self.done()

    def afterwords(self):
        top = self.head('Words for', 'after the job', 'After', 'Five messages most new freelancers put off. Change the parts in brackets and send them.')
        self.scriptpage(top, [('Asking for a testimonial', 'I enjoyed working on [project]. Would you write two or three sentences about how it went? I would like to show them with your name. Say no freely.'),
                              ('Asking for a referral', 'If you know anyone else who needs [what you do], I would be grateful for an introduction. I have room for [number] new projects from [month].'),
                              ('Chasing a late payment', 'Invoice [number] for [amount] was due on [date]. Could you tell me when it will be paid? I have attached it again in case it went missing.'),
                              ('Saying no to a job', 'Thank you for thinking of me. This one is not a fit for me right now, so I would rather say no than do it badly. I hope you find the right person.'),
                              ('Raising my price', 'From [date] my rate for new projects will be [new rate]. Work we have already agreed stays at the old price. Thank you for the work so far.')])
        self.done()

    def next90(self):
        top = self.head('The next', 'ninety days', 'After', 'Decide with the Day 90 check and your logs in front of you. One new thing is plenty.')
        yb = self.strip('My decision, and the date I start')
        self.grid(top, yb, [('Keep', 'What brought work or peace'), ('Stop', 'What cost more than it gave'),
                           ('Start', 'One new thing, not five'), ('Income aim', 'A floor and a stretch'),
                           ('Clients I want more of', 'And where to find them'), ('What I will learn', 'One skill clients asked for')])
        self.done()

    def build(self):
        self.n = 1; self.cover(); self.howto(); self.contents()
        self.why(); self.startfrom(); self.skills(); self.map90(); self.setup(); self.rules()
        self.offerpage(); self.client(); self.menu(); self.minrate(); self.packages(); self.describe(); self.portfolio()
        self.findme(); self.profile(); self.casestudy(); self.proof()
        self.network(); self.leads(); self.words(); self.fifty(); self.followup(); self.outreach(); self.firstcall(); self.quote(); self.flags(); self.yes()
        self.invoice(); self.incomelog(); self.costs(); self.taxpot(); self.monthnum(); self.payself()
        self.monthplan(); self.ninetyboxes()
        self.checkpoint(30, 'Set up should be nearly done by now. If it is not, that is the job for the next ten days.',
                        [('What is set up', 'From Set up checklist'), ('What is still open', 'And what is stopping it'),
                         ('What I learned about clients', 'From calls and replies'), ('What surprised me', None)],
                        'One change for the second month',
                        [('My offer feels', ['Vague', 'Close', 'Clear']), ('Messages sent', ['Under ten', 'Ten to twenty', 'Over twenty'])])
        self.checkpoint(60, 'Two months in. Look at Outreach by week before you write, so the answers come from the numbers.',
                        [('What brought replies', 'Do more of it'), ('What brought nothing', 'Stop it, or change one thing'),
                         ('What clients asked for', 'That I do not offer yet'), ('What I am better at now', None)],
                        'One change for the third month',
                        [('Work coming in', ['None yet', 'A little', 'Steady']), ('My price feels', ['Too low', 'About right', 'Too high'])])
        self.checkpoint(90, 'Ninety days. Fill in Month in numbers first, then give this page an unhurried hour.',
                        [('What I built', 'Offer, proof, clients, habits'), ('What the numbers say', 'From Month in numbers'),
                         ('What I would tell myself on day one', None), ('What I will stop doing', None)],
                        'What the next ninety days are for',
                        [('I will carry on', ['Yes', 'Yes, with changes', 'Not for now']), ('My savings cover', ['Under a month', 'One to three', 'Over three'])])
        self.firsts()
        self.weekplan(); self.daypage(); self.checkin(); self.quiet(); self.hardday()
        self.projreview(); self.afterwords(); self.next90()
        self.lined(); self.dots()
        self.c.save()
        return self.seen


if __name__ == '__main__':
    out = '/home/claude/book/out/first90/'
    os.makedirs(out, exist_ok=True)
    MON = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; SUN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    for size, tag, fn in [(letter, 'US Letter', 'US_Letter'), (A4, 'A4', 'A4')]:
        for days, dn in [(MON, 'Monday_Start'), (SUN, 'Sunday_Start')]:
            path = out + 'First_90_Days_Planner_%s_%s.pdf' % (fn, dn)
            toc = N(out + '_toc.pdf', size, tag, days).build()
            seen = N(path, size, tag, days, toc).build()
            print(path, 'pages', seen[-1][2])
            if seen[-1][2] != fp.PAGES: WARN.append('page count %d != %d' % (seen[-1][2], fp.PAGES))
    print('WARNINGS', len(WARN))
    for x in sorted(set(WARN)): print(' ', x)
