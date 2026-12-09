# The Client Project Planner: one client project from first contact to final invoice, for freelancers.
# Reuses the page primitives of focus_planner.py (class P) and the helpers of goal_planner.py (class G).
# Builds 4 PDFs (US Letter and A4, Monday and Sunday start) into /home/claude/book/out/project/. Must print WARNINGS 0.
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import focus_planner as fp
import goal_planner as gp
from focus_planner import INK, SOFT, LINE, HAIR, CORAL, TINT, TEAL, MUST, SAGE, NAVY, WHITE, FULL, WARN, sw, letter, A4
from goal_planner import G

fp.NAME = 'The Client Project Planner'
fp.PAGES = 52
fp.SEC = {'Start here': CORAL, 'Overview': NAVY, 'Win the work': TEAL, 'Kick off': MUST, 'Plan': SAGE, 'Run': CORAL,
          'Feedback': TEAL, 'Deliver': MUST, 'Extras': NAVY}
SEC = fp.SEC


class C(G):
    def __init__(self, *a, **k):
        G.__init__(self, *a, **k)
        self.c.setTitle(fp.NAME + ' for Freelancers (' + self.tag + ')')
        self.c.setSubject('Undated client project planner for freelancers, from first contact to final invoice. For personal use.')

    # start here ----------------------------------------------------
    def cover(self):
        c = self.c; m = self.m; W, H = self.W, self.H
        c.setFillColor(TINT); c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(TEAL); c.rect(0, H - 16, W, 16, stroke=0, fill=1)
        self.caps(m, H - 62, 'Inkwell and Co', col=INK, size=6.8)
        self.caps(W - m, H - 62, 'Undated, one set per project', right=True, col=INK, size=6.8)
        c.setFillColor(INK); c.setFont('Fr', 78)
        c.drawString(m - 4, H - 232, 'The Client'); c.drawString(m - 4, H - 312, 'Project')
        c.setFillColor(CORAL); c.setFont('FrI', 78); c.drawString(m - 4, H - 392, 'Planner.')
        self.text(m, H - 434, 'For freelancers. From first contact to final invoice.', 'FrI', 18.4, TEAL, maxw=self.w)
        self.hl(m, W - m, H - 462, col=INK, w=1.3)
        x = m
        for i, t in enumerate(['Scope it.', 'Run it.', 'Get paid.']):
            self.sq(x, H - 496, 9, [CORAL, MUST, TEAL][i]); x += 17
            x += self.text(x, H - 497, t, 'FrM', 15.5, INK) + 24
        secs = [('Overview', 'All projects, pipeline, workload, deadlines', NAVY), ('Win the work', 'First contact, scope, price, proposal', TEAL),
                ('Kick off', 'Checklist, contacts, brief, what you need', MUST), ('Plan', 'Milestones, timeline, tasks, risks', SAGE),
                ('Run', 'Project week, time log, hours against the quote', CORAL), ('Feedback', 'Drafts, rounds, scope change requests', TEAL),
                ('Deliver', 'Handover, invoices, real hourly rate, review', MUST), ('Extras', 'Client list, my process, retainer month, notes', NAVY)]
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
        y = self.para(m, y, w, 'Client projects rarely go wrong in the work itself. They go wrong at the edges: a loose scope, a late file, '
                      'a fourth round of changes, an invoice nobody chased. This planner gives each of those edges a page, in the order a project meets them.',
                      'Fr', 13.4, 20, INK)
        y -= 16
        steps = [('Keep the Overview pages at the front', 'Projects at a glance and Deadlines ahead are the two pages you open every morning.'),
                 ('Print one set for each project', 'Kick off, Plan, Run, Feedback and Deliver follow one project from start to finish.'),
                 ('Write the scope before the price', 'Scope builder first, then Price the project. A quote is only as clear as its scope.'),
                 ('Log hours from the first day', 'Time log and Hours against the quote show a project running over while you can still act.'),
                 ('Close every project properly', 'Project in numbers gives your real hourly rate. Use it for the next quote.')]
        for i, (t, b) in enumerate(steps):
            self.text(m, y - 8, '%d' % (i + 1), 'FrI', 32, self.ac)
            self.text(m + 40, y, t, 'FrM', 14.5, INK)
            y = self.para(m + 40, y - 18, w - 40, b, 'In', 10.8, 15.5, SOFT) - 15 - (self.H - 792) / 8
        g = 14; cw = (w - g) / 2; bh = 104
        rh_ = [('Every day', 'Five minutes', 'Deadlines, time log.'), ('Every week', 'Twenty minutes', 'Project week, client update.'),
               ('Every project', 'One hour', 'Kick off set, then wrap up.')]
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
                                        ('Good to know', 'The wording pages are starting points, not legal advice. Have your contract checked '
                                         'where you live. The money pages are planning sums, not tax advice.')]):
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
        find = [('Someone wants to hire me', 'First contact notes'), ('I need to send a quote', 'Price the project'), ('The project keeps growing', 'Scope change request'),
                ('Feedback is all over the place', 'Feedback round'), ('The client has gone quiet', 'Words for hard moments'), ('Was it worth it?', 'Project in numbers')]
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
    def numrows(self, top, yb, rows):
        """Numbered rows: big italic number, title, italic hint and one or two writing lines."""
        m = self.m; w = self.w; rh = (top - yb) / len(rows)
        for i, (a, b) in enumerate(rows):
            y = top - i * rh
            self.hl(m, m + w, y, col=INK, w=1.2 if i == 0 else 0.7)
            self.text(m, y - 34, '%d' % (i + 1), 'FrI', 28, self.ac)
            tw = self.text(m + 40, y - 24, a, 'FrM', 13.5, INK)
            self.text(m + 40 + tw + 12, y - 24, b, 'FrI', 10.2, SOFT, maxw=w - 40 - tw - 12)
            yy = y - 24 - 22; k = 0
            while yy > y - rh + 8:
                self.hl(m + 40, m + w, yy); yy -= 22; k += 1
            if k < 2: WARN.append('numrows no line p%d %s' % (self.n, self.tag))
        self.hl(m, m + w, top - len(rows) * rh, col=INK, w=1.2)

    def twolists(self, y, yb, left, right):
        """Two printed checklists side by side, each with a heading square, plus empty rows down to yb."""
        m = self.m; g = 22; cw = (self.w - g) / 2
        for k, (lab, items, col) in enumerate([left, right]):
            x = m + k * (cw + g)
            self.sq(x, y - 9, 8, col); self.caps(x + 15, y - 8, lab, size=8, col=INK); self.hl(x, x + cw, y - 16, col=INK, w=1.0)
            self.checklist(x, y - 24, cw, items, size=10.2, step=(y - 24 - yb) / (len(items) + 2), n=2)

    # overview ------------------------------------------------------
    def glance(self):
        top = self.head('Projects at', 'a glance', 'Overview', 'Every live project on one page. Rewrite the page when it gets messy. That takes five minutes and clears your head.')
        yb = self.note('More than five live projects? Check the Workload map before you say yes to another.')
        self.table(top, [('Project', .24), ('Client', .18), ('Stage', .14), ('Due', .10), ('Fee', .13), ('Invoiced', .11), ('Paid', .10)], yb=yb, rh=32, checkcol=[5, 6])
        self.done()

    def pipeline(self):
        top = self.head('Work', 'pipeline', 'Overview', 'Everyone who has asked about working with you, and where each conversation stands.')
        yb = self.note('Follow up once after a week. Silence is not a no until you have asked.')
        self.table(top, [('Who', .19), ('What they want', .25), ('Budget', .12), ('Next step', .20), ('By', .08), ('Won', .08), ('Lost', .08)], yb=yb, rh=30, checkcol=[5, 6])
        self.done()

    def workload(self):
        top = self.head('Workload', 'map', 'Overview', 'Twelve weeks across, one project per row. Shade the weeks each project needs you, then look down the columns.')
        m = self.m; w = self.w; lw_ = 150; n = 12; cw = (w - lw_) / n; rows = 9
        yb = self.note('Two shaded boxes in one column is a full week. Three is a talk about dates.')
        self.caps(m, top - 12, 'Project', size=6.9, col=INK); self.caps(m + lw_ - 8, top - 12, 'Week of', size=6.9, col=INK, right=True)
        for i in range(n):
            self.hl(m + lw_ + i * cw + 4, m + lw_ + (i + 1) * cw - 4, top - 14, col=INK)
        gy = top - 22; rh = (gy - yb - 34) / rows
        for r in range(rows):
            yy = gy - r * rh
            self.hl(m, m + lw_ - 10, yy - rh + 8, col=INK)
            for i in range(n):
                self.box(m + lw_ + i * cw + 2, yy - rh + 4, cw - 4, rh - 8, col=LINE, lw=0.8, r=4)
        yy = gy - rows * rh
        self.caps(m, yy - 19, 'Hours booked', size=6.9, col=self.ac)
        for i in range(n):
            self.box(m + lw_ + i * cw + 2, yy - 28, cw - 4, 24, col=INK, lw=0.9, r=4, fill=TINT)
        self.done()

    def deadlines(self):
        top = self.head('Deadlines', 'ahead', 'Overview', 'Write the real date. Then give yourself a date two days earlier and work to that one.')
        yb = self.note('A deadline that depends on the client needs a date for the client too.')
        self.table(top, [('Project', .24), ('What is due', .29), ('Real date', .15), ('My early date', .19), ('Sent', .13)], yb=yb, rh=30, checkcol=4)
        self.done()

    # win the work --------------------------------------------------
    def firstcontact(self):
        top = self.head('First contact', 'notes', 'Win the work', 'Fill this in the moment a request arrives, before you answer. It slows down the reflex to say yes.')
        y = self.fields(top - 2, [('Name', .55), ('Date', .45)])
        y = self.fields(y, [('Company', .50), ('Found me through', .50)]) - 4
        yb = self.strip('My next step, and by when')
        self.grid(y, yb, [('What they asked for', 'In their own words'), ('What they may really need', 'The problem behind the request'),
                          ('Deadline and budget', 'What they said, and what they left out'), ('Questions to ask', 'Before I quote anything')])
        self.done()

    def discovery(self):
        top = self.head('Discovery', 'call', 'Win the work', 'Thirty minutes. Let them talk for twenty of them. Do not quote a price on the call.')
        y = self.fields(top - 2, [('With', .55), ('Date', .45)]) - 4
        yb = self.strip('What I promised to send, and by when')
        self.grid(y, yb, [('The problem', 'What is not working today'), ('The goal', 'What changes when the project is done'),
                          ('Who is involved', 'Who decides, who comments, who pays'), ('Timing', 'Fixed dates, and what drives them'),
                          ('Budget', 'A range is enough'), ('Tried before', 'What worked and what did not')])
        self.done()

    def flags(self):
        top = self.head('Green flags,', 'red flags', 'Win the work', 'Tick what you have seen so far. One red flag is a question to ask. Three is an answer.')
        m = self.m; w = self.w; sh = 86
        y = self.fields(top - 2, [('Client', .5), ('Project', .5)]) - 6
        green = ['They can say what the project is for', 'One person makes the decisions', 'They have a budget and name it', 'The deadline leaves room to do it well',
                 'They answer within a day or two', 'They ask how I like to work', 'They accept a contract and a deposit']
        red = ['The budget is a secret, or "small"', 'Everything is urgent', 'They ask for unpaid samples', 'They speak badly of the last freelancer',
               'Nobody knows who approves the work', 'The brief changes with every message', 'They want to skip the contract']
        self.twolists(y, self.B + sh + 10, ('Green flags', green, SAGE), ('Red flags', red, CORAL))
        self.box(m, self.B, w, sh, fill=TINT, col=TINT)
        self.label(m + 14, self.B + sh - 24, 'My answer', col=INK)
        self.options(m + 110, self.B + sh - 26, ['Yes', 'Yes, with changes', 'Not now', 'No, thank you'], w - 124)
        lw = self.label(m + 14, self.B + 20, 'What would make it a yes', col=INK)
        self.hl(m + 14 + lw + 10, m + w - 14, self.B + 18, col=INK)
        self.done()

    def scope(self):
        top = self.head('Scope', 'builder', 'Win the work', 'Write the scope before you think about the price. Every line here saves an awkward message later.')
        y = self.fields(top - 2, [('Project', .6), ('Client', .4)]) - 4
        yb = self.B + 34
        self.grid(y, yb, [('Included', 'Each deliverable, with a size or a number'), ('Not included', 'Say it now, so nobody assumes it later'),
                          ('I am assuming', 'Text is ready, one contact, fast replies'), ('I need from the client', 'Files, access, answers, and by when')])
        self.fields(self.B + 8, [('Rounds of changes', .34), ('Feedback within', .33), ('Extra work at', .33)])
        self.done()

    def price(self):
        top = self.head('Price the', 'project', 'Win the work', 'List the work stage by stage, calls and admin included. Guess the hours honestly, then add a buffer.')
        m = self.m; w = self.w; sh = 62
        y = self.table(top, [('Stage or task', .44), ('Hours', .16), ('Rate', .16), ('Amount', .24)], rows=8, rh=27,
                       first=['Calls, emails and admin'], total='Subtotal')
        extra = [('Buffer for what I cannot see yet', 'Ten to twenty percent of the subtotal'), ('Costs I pass on', 'Stock, fonts, printing, helpers'),
                 ('The quote', 'Subtotal plus buffer plus costs')]
        yb = self.B + sh + 30; bw = w * .24; rh = (y - 8 - yb) / len(extra)
        for i, (a, b) in enumerate(extra):
            yy = y - 8 - i * rh
            self.text(m + 2, yy - rh / 2 + 2, a, 'FrM', 12.6, INK, maxw=w - bw - 14)
            self.text(m + 2, yy - rh / 2 - 12, b, 'FrI', 10, SOFT, maxw=w - bw - 14)
            self.box(m + w - bw, yy - rh / 2 - 15, bw, 30, r=6, fill=TINT if i == 2 else None)
            self.hl(m, m + w, yy - rh, col=INK if i == 2 else LINE, w=1.2 if i == 2 else 0.7)
        if rh < 36: WARN.append('price rows tight %s %.0f' % (self.tag, rh))
        self.label(m, self.B + sh + 9, 'Or offer three sizes', col=INK)
        self.stats(self.B + sh, ['Small: the essentials', 'Middle: my advice', 'Large: everything'], h=sh)
        self.done()

    def proposal(self):
        top = self.head('Proposal', 'outline', 'Win the work', 'Seven short parts, in this order. One or two pages are enough for most projects.')
        self.numrows(top, self.B, [('Their situation', 'The problem, in their words'), ('The outcome', 'What will be different afterwards'),
                                   ('What is included', 'And what is not'), ('How it will run', 'Stages, dates, what I need'),
                                   ('The price', 'One figure or three sizes, and when to pay'), ('Why me', 'One similar project and its result'),
                                   ('Next step', 'How to say yes, and until when')])
        self.done()

    def moneywords(self):
        top = self.head('Words for', 'money talk', 'Win the work', 'Borrow these, change the parts in brackets, and send before you can overthink it.')
        self.scriptpage(top, [('Sending the quote', 'Here is the proposal for [project]. It covers [scope] for [fee]. The price holds until [date]. If it looks right, reply "yes" and I will send the contract.'),
                              ('Following up on a quote', 'I wanted to check that the proposal for [project] reached you. I am holding [dates] for it until [day]. Any questions I can answer?'),
                              ('They ask for a discount', 'I can meet [budget] by leaving out [part]. The price for the full scope stays at [fee]. Which would you prefer?'),
                              ('Deposit before the start', 'To book your dates I ask for [share] of the fee up front. Work starts when the deposit and the signed contract have arrived.'),
                              ('A rush job', 'I can deliver by [date]. Work with less than [number] days of notice carries a rush fee of [share], so the total would be [fee].')])
        self.done()

    # kick off ------------------------------------------------------
    def checklist_new(self):
        top = self.head('New project', 'checklist', 'Kick off', 'Work does not start until the left column is ticked. That one rule prevents most payment problems.')
        m = self.m; w = self.w; g = 22; cw = (w - g) / 2
        y = self.fields(top - 2, [('Project', .6), ('Start date', .4)]) - 6
        L = [('Paperwork', ['Proposal accepted in writing', 'Contract signed by both sides', 'Start and end dates agreed']),
             ('Money', ['Deposit invoice sent', 'Deposit paid', 'Payment dates in my calendar'])]
        R = [('Set up', ['Project folder made', 'Added to Projects at a glance', 'Time log page printed']),
             ('Client', ['Kick off call booked', 'List of what I need sent', 'One contact person named'])]
        st = min(40, (y - self.B - 2 * 38 + 16) / 8.6)
        yl = self.groups(m, y, cw, L, st); yr = self.groups(m + cw + g, y, cw, R, st)
        yb = min(yl, yr) + 6
        if yb - self.B > 60:
            self.lbox(m, yb, cw, yb - self.B, 'Still open', fill=TINT)
            self.lbox(m + cw + g, yb, cw, yb - self.B, 'First thing I will do', fill=TINT)
        else: WARN.append('checklist no room for boxes ' + self.tag)
        self.done()

    def contacts(self):
        top = self.head('Client and', 'contacts', 'Kick off', 'One page per client. Fill it in once and stop searching old emails for the same details.')
        y = self.fields(top - 2, [('Client', .6), ('Client since', .4)]) - 4
        y = self.table(y, [('Name', .24), ('Role', .20), ('Decides', .13), ('Email or phone', .43)], rows=4, rh=30, checkcol=2)
        self.grid(y - 16, self.B, [('How they like to work', 'Calls or messages, formal or relaxed'), ('Good to remember', 'Busy seasons, names, small details'),
                                  ('Billing details', 'Who pays, address, order number, terms'), ('Where everything lives', 'Shared folder, tools, logins I was given')])
        self.done()

    def brief(self):
        top = self.head('Project', 'brief', 'Kick off', 'Write it yourself after the kick off call and send it back to the client. A brief both sides have read is worth ten calls.')
        y = self.fields(top - 2, [('Project', .6), ('Date', .4)]) - 4
        self.grid(y, self.B, [('The goal', 'What this project has to achieve'), ('Who it is for', 'The people who will use or see it'),
                              ('Deliverables', 'What I hand over, and in what format'), ('Fixed points', 'Things that cannot change'),
                              ('Likes and dislikes', 'Examples they pointed to'), ('Success looks like', 'How the client will judge the result')])
        self.done()

    def needs(self):
        top = self.head('What I need', 'from the client', 'Kick off', 'Text, images, logins, answers. Ask for everything in one message, with one date.')
        yb = self.note('The timeline starts when everything on this page has arrived.')
        self.table(top, [('What I need', .36), ('Asked on', .15), ('Needed by', .16), ('Got it', .12), ('Where it is', .21)], yb=yb, rh=30, checkcol=3)
        self.done()

    def kickcall(self):
        top = self.head('Kick off', 'call', 'Kick off', 'Forty five minutes at most. Tick each point as you cover it, and send the notes the same day.')
        m = self.m; w = self.w; g = 14; cw = (w - g) / 2; ah = 150
        y = self.fields(top - 2, [('With', .6), ('Date', .4)]) - 6
        items = ['The goal, in one sentence', 'What is included, what is not', 'Dates: drafts, feedback, delivery', 'Who comments and who approves',
                 'How and when we talk', 'What I need, and by when', 'Payment dates']
        h = y - self.B - ah - g
        self.sq(m, y - 9, 8); self.caps(m + 15, y - 8, 'Agenda', size=8, col=INK); self.hl(m, m + cw, y - 16, col=INK, w=1.0)
        self.checklist(m, y - 24, cw, items, size=10.2, step=(h - 24) / (len(items) + 1), n=1)
        self.lbox(m + cw + g, y, cw, h, 'Notes')
        yy = self.B + ah
        self.lbox(m, yy, cw, ah, 'I will do', checks=True); self.lbox(m + cw + g, yy, cw, ah, 'They will do', checks=True)
        self.done()

    # plan ----------------------------------------------------------
    def onpage(self):
        top = self.head('Project on', 'a page', 'Plan', 'The page you keep on top of the pile. If someone asks how the project is going, the answer is here.')
        m = self.m; w = self.w; g = 14; cw = (w - g) / 2
        y = self.fields(top - 2, [('Project', .6), ('Client', .4)])
        y = self.fields(y, [('Start', .25), ('Due', .25), ('Fee', .25), ('Hours', .25)]) - 4
        th = 66
        self.box(m, y - th, w, th, fill=TINT)
        self.label(m + 14, y - 21, 'Done looks like'); self.hl(m + 14, m + w - 14, y - th + 17, col=INK)
        y -= th + 22
        bh = 132
        self.label(m, y, 'Stages', col=INK); self.caps(m + w - 2, y, 'Due', size=6.9, col=INK, right=True)
        n = 5; rh = (y - 8 - self.B - bh - g) / n
        for k in range(n):
            yy = y - 8 - (k + 1) * rh
            self.check(m, yy + 4); self.text(m + 24, yy + 5, '%d' % (k + 1), 'FrI', 17, self.ac)
            self.hl(m + 44, m + w - 104, yy + 4, col=INK); self.hl(m + w - 90, m + w, yy + 4, col=INK)
        self.lbox(m, self.B + bh, cw, bh, 'Deliverables', checks=True)
        self.lbox(m + cw + g, self.B + bh, cw, bh, 'Open questions')
        self.done()

    def milestones(self):
        top = self.head('Milestones', 'and payments', 'Plan', 'Tie each payment to something the client can see and approve. Then invoice on the day it is approved.')
        yb = self.note('No sign off, no next stage. Put that in the contract and on this page.')
        self.table(top, [('Milestone', .30), ('Due', .13), ('Signed off', .14), ('Invoice amount', .19), ('Sent', .12), ('Paid', .12)], yb=yb, rh=36, checkcol=[2, 4, 5])
        self.done()

    def backwards(self):
        top = self.head('Working', 'backwards', 'Plan', 'Start at the top with the delivery date and plan back to today. Waiting for feedback takes days too, so it gets its own rows.')
        first = ['Final delivery', 'Buffer', 'Last changes', 'Waiting for feedback', 'Second draft', 'Waiting for feedback', 'First draft', 'Research and ideas', 'Kick off']
        yb = self.note('If the plan starts before today, move the delivery date now, not in the last week.')
        self.table(top, [('Stage', .34), ('Days needed', .17), ('Starts', .16), ('Ends', .16), ('Client', .17)], yb=yb, rh=30, first=first, checkcol=4)
        self.done()

    def tasks(self):
        top = self.head('Task', 'list', 'Plan', 'Steps small enough to finish in one sitting. If a step needs more than three hours, split it.')
        self.table(top, [('Task', .46), ('Stage', .16), ('Hours', .12), ('Due', .13), ('Done', .13)], yb=self.B, rh=28, checkcol=4)
        self.done()

    def calendar(self):
        top = self.head('Eight', 'weeks', 'Plan', 'A whole project on one page. Mark drafts, feedback days, calls and the delivery date.')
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

    def risks(self):
        top = self.head('Risks and', 'what ifs', 'Plan', 'Ten minutes at the start of a project. Most problems are easy to predict and cheap to plan for.')
        yb = self.note('Share the two biggest risks with the client at kick off. It builds trust.')
        self.table(top, [('What could go wrong', .30), ('The early sign', .30), ('What I will do', .40)], yb=yb, rh=40,
                   first=[('Example: late feedback', 'no reply after two days', 'move the end date, in writing'),
                          ('Example: the brief grows', 'a third "small extra"', 'send a Scope change request')], italic_first=2)
        self.done()

    # run -----------------------------------------------------------
    def projweek(self):
        top = self.head('Project', 'week', 'Run'); m = self.m; w = self.w
        y = self.fields(top - 2, [('Project', .44), ('Week of', .30), ('Hours planned', .26)]) - 2
        ph = 112
        self.box(m, y - ph, w, ph, fill=TINT)
        self.label(m + 14, y - 20, 'Three things that move this project forward', maxw=w - 28)
        for k in range(3):
            yy = y - 46 - k * 26
            self.text(m + 14, yy - 4, '%d' % (k + 1), 'FrI', 19, self.ac); self.hl(m + 36, m + w - 14, yy - 4, col=INK)
        y -= ph + 12
        dw = 92; hw = 62; sh = 64
        self.caps(m + dw, y - 2, 'Work on this project', size=6.8, col=INK); self.caps(m + w - 2, y - 2, 'Hours', size=6.8, col=self.ac, right=True)
        y -= 8; yb = self.strip('Waiting on the client for', h=sh); rh = (y - yb) / 7
        for i, d in enumerate(self.days):
            yy = y - i * rh
            self.hl(m, m + w, yy, col=INK, w=1.2 if i == 0 else 0.7)
            self.text(m, yy - rh / 2 - 5, FULL[d], 'FrM', 13.5, INK, maxw=dw - 6)
            self.hl(m + dw, m + w - hw - 12, yy - rh / 2 - 7)
            self.box(m + w - hw, yy - rh / 2 - 12, hw, 24, r=5, col=LINE, lw=0.8)
        self.hl(m, m + w, y - 7 * rh, col=INK, w=1.2)
        self.done()

    def timelog(self):
        top = self.head('Time', 'log', 'Run', 'Log every sitting, calls and emails included. Tick "Bill" for hours the client pays for on top of the fee.')
        y = self.fields(top - 2, [('Project', .6), ('Client', .4)]) - 4
        self.table(y, [('Date', .13), ('What I did', .41), ('Start', .12), ('End', .12), ('Hours', .12), ('Bill', .10)], yb=self.B, rh=28, checkcol=5, total='Total hours')
        self.done()

    def hoursquote(self):
        top = self.head('Hours against', 'the quote', 'Run', 'Once a week, add up the Time log and color one box for each twentieth of the quoted hours you have used.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('Project', .44), ('Hours quoted', .28), ('One box is', .28)]) - 6
        n = 10; g = 6; bw = (w - g * (n - 1)) / n; bh = 44
        for r in range(2):
            for i in range(n):
                k = r * n + i + 1
                x = m + i * (bw + g); yy = y - r * (bh + g)
                self.box(x, yy - bh, bw, bh, r=5, fill=TINT if k in (15, 20) else None)
                self.text(x + bw / 2, yy - bh / 2 - 4, '%d' % (k * 5), 'FrI', 12.5, INK if k in (15, 20) else SOFT, center=True)
        y -= 2 * bh + g + 20
        self.text(m, y, 'At 75 percent, stop and check: how much of the work is left? If more than a quarter, talk to the client this week.', 'FrI', 10.2, SOFT, maxw=w)
        y -= 22
        yb = self.note('Hours over the quote are a lesson for the next price, or a Scope change request for this one.')
        self.table(y, [('Stage', .34), ('Hours quoted', .18), ('Hours used', .18), ('Left', .14), ('On track', .16)], yb=yb, rh=30, checkcol=4)
        self.done()

    def update(self):
        top = self.head('Weekly client', 'update', 'Run', 'Same day every week, five lines at most. A client who hears from you does not need to chase you.')
        m = self.m; w = self.w; sh = 86; g = 14
        y = self.fields(top - 2, [('Project', .44), ('Week of', .30), ('Sent on', .26)]) - 4
        yb = self.B + sh + g; bh = (y - yb - 2 * g) / 3
        for i, (a, b) in enumerate([('Done this week', 'Finished things the client can see'), ('Next week', 'What I will work on, and what they will get'),
                                    ('I need from you', 'One clear ask, with a date')]):
            self.lbox(m, y - i * (bh + g), w, bh, a, hint=b, fill=TINT if i == 2 else None)
        self.box(m, self.B, w, sh, fill=TINT, col=TINT)
        self.label(m + 14, self.B + sh - 24, 'Timeline', col=INK)
        self.options(m + 110, self.B + sh - 26, ['On track', 'A few days behind', 'We need to talk'], w - 124)
        self.label(m + 14, self.B + 20, 'Budget', col=INK)
        self.options(m + 110, self.B + 18, ['On track', 'Getting close', 'We need to talk'], w - 124)
        self.done()

    def decisions(self):
        top = self.head('Decisions', 'log', 'Run', 'Anything agreed on a call or in passing goes here, then into an email. Memory is not a record.')
        yb = self.note('After every call, send three lines: what we decided, who does what, by when.')
        self.table(top, [('Date', .13), ('What was decided', .42), ('By whom', .18), ('In writing', .14), ('Where', .13)], yb=yb, rh=32, checkcol=3)
        self.done()

    def meeting(self):
        top = self.head('Meeting', 'notes', 'Run'); m = self.m; w = self.w; g = 14; cw = (w - g) / 2; ah = 150
        y = self.fields(top - 2, [('Project', .40), ('With', .34), ('Date', .26)]) - 4
        nh = y - self.B - ah - g
        self.lbox(m, y, w, nh, 'Notes')
        yy = self.B + ah
        self.lbox(m, yy, cw, ah, 'I will do', checks=True); self.lbox(m + cw + g, yy, cw, ah, 'They will do', checks=True)
        self.done()

    def helpers(self):
        top = self.head('Helpers and', 'suppliers', 'Run', 'Other freelancers, printers, developers, photographers. Anyone your deadline depends on.')
        yb = self.note('Their deadline is two days before yours. Their fee is in your quote.')
        self.table(top, [('Who', .21), ('Does what', .27), ('Fee', .12), ('Due', .12), ('Got it', .14), ('Paid', .14)], yb=yb, rh=34, checkcol=[4, 5])
        self.done()

    # feedback ------------------------------------------------------
    def senddraft(self):
        top = self.head('Sending', 'a draft', 'Feedback', 'How you ask decides what you get back. Tell the client what to look at, what to ignore and when you need the answer.')
        y = self.fields(top - 2, [('Project', .40), ('Draft', .16), ('Sent', .20), ('Reply by', .24)]) - 4
        yb = self.note('Ask for all comments in one message, from one person.')
        self.grid(y, yb, [('What I am showing', 'And how far along it is'), ('Please look at', 'Two or three clear questions'),
                          ('Not ready yet', 'Parts to ignore for now'), ('Decisions I need', 'Choose A or B, approve, send a file')])
        self.done()

    def fround(self):
        top = self.head('Feedback', 'round', 'Feedback', 'Copy every comment into one list before you change anything. Then sort: in scope, or extra.')
        y = self.fields(top - 2, [('Project', .44), ('Round', .22), ('Received', .34)]) - 4
        yb = self.note('Extra changes go on a Scope change request before you start them.')
        self.table(y, [('Change asked for', .45), ('From', .16), ('In scope', .13), ('Extra', .12), ('Done', .14)], yb=yb, rh=29, checkcol=[2, 3, 4])
        self.done()

    def rounds(self):
        top = self.head('Rounds', 'tracker', 'Feedback', 'Write down how many rounds the fee includes, then count them where you can both see it.')
        m = self.m
        y = self.fields(top - 2, [('Project', .56), ('Rounds included', .44)]) - 4
        y = self.table(y, [('Round', .11), ('Sent', .15), ('Reply due', .16), ('Received', .15), ('Hours', .13), ('Extra', .15), ('Billed', .15)], rows=6, rh=32,
                       first=['1', '2', '3', '4', '5', '6'], checkcol=[5, 6])
        yb = self.strip('What I will put in the next contract')
        self.grid(y - 16, yb, [('What slowed the rounds down', 'Late replies, many voices, unclear asks'), ('What made them faster', 'A call, a deadline, fewer options')])
        self.done()

    def change(self):
        top = self.head('Scope change', 'request', 'Feedback', 'For anything outside the brief. Fill it in, send the numbers, and wait for a written yes before you start.')
        m = self.m; w = self.w; g = 14; cw = (w - g) / 2; sh = 86
        y = self.fields(top - 2, [('Project', .44), ('Asked by', .30), ('Date', .26)]) - 4
        eh = 78; yb = self.B + sh + g
        bh = (y - yb - eh - 2 * g) / 2
        self.lbox(m, y, w, bh, 'The new request', hint='What they asked for, in one or two sentences')
        y -= bh + g
        self.box(m, y - eh, w, eh, fill=TINT)
        self.label(m + 14, y - 21, 'What it changes')
        x = m + 14; tot = w - 28 - 2 * 18
        for lab in ['Extra hours', 'Extra fee', 'New end date']:
            self.field(x, y - eh + 20, lab, tot / 3); x += tot / 3 + 18
        y -= eh + g
        self.lbox(m, y, cw, bh, 'Other ways to do it', hint='Swap it for something, or do it later')
        self.lbox(m + cw + g, y, cw, bh, 'What stays the same', hint='Dates and parts this does not touch')
        self.box(m, self.B, w, sh, fill=TINT, col=TINT)
        self.label(m + 14, self.B + sh - 24, 'Client answer', col=INK)
        self.options(m + 122, self.B + sh - 26, ['Approved', 'Smaller version', 'Later project', 'Dropped'], w - 136)
        self.field(m + 14, self.B + 18, 'Agreed in writing on', w * 0.52)
        self.done()

    def hardwords(self):
        top = self.head('Words for', 'hard moments', 'Feedback', 'Borrow these, change the parts in brackets, and send before you can overthink it.')
        self.scriptpage(top, [('A request outside the scope', 'Happy to add [request]. It is outside what we agreed, so it would add [fee] and move delivery to [date]. Shall I go ahead?'),
                              ('Feedback is late', 'I planned to start the next stage on [date] and still need your comments on [draft]. If they arrive by [day], delivery moves to [new date].'),
                              ('Comments that disagree', 'Thank you all for the comments. Some of them point in different directions, for example [A] and [B]. Could [name] send me one final list?'),
                              ('One more round', 'The fee covers [number] rounds of changes and we have used them. A further round is [fee]. Would you like me to book it in?'),
                              ('The client has gone quiet', 'I have not heard back about [project]. I will keep your slot until [date]. After that I will pause the project and we can agree new dates when you are ready.')])
        self.done()

    # deliver -------------------------------------------------------
    def beforedeliver(self):
        top = self.head('Before I', 'deliver', 'Deliver', 'The last ten minutes of a project decide how it is remembered. Tick both columns before you press send.')
        m = self.m; w = self.w; g = 22; cw = (w - g) / 2
        y = self.fields(top - 2, [('Project', .6), ('Delivery date', .4)]) - 6
        L = [('The work', ['Every item in the scope is there', 'Names, numbers and spelling checked', 'Tried out where the client will use it']),
             ('The files', ['Clear file names, final versions only', 'Formats the client asked for', 'Fonts, links and licenses included'])]
        R = [('The message', ['Says what is included', 'Says how to approve it', 'Says what happens next']),
             ('After sending', ['Final invoice sent or scheduled', 'Files backed up', 'Last hours added to the Time log'])]
        st = min(40, (y - self.B - 2 * 38 + 16) / 8.6)
        yl = self.groups(m, y, cw, L, st); yr = self.groups(m + cw + g, y, cw, R, st)
        yb = min(yl, yr) + 6
        if yb - self.B > 60:
            self.lbox(m, yb, cw, yb - self.B, 'Still to fix', fill=TINT)
            self.lbox(m + cw + g, yb, cw, yb - self.B, 'To mention in the message', fill=TINT)
        else: WARN.append('beforedeliver no room for boxes ' + self.tag)
        self.done()

    def handover(self):
        top = self.head('Handover', 'list', 'Deliver', 'Everything the client gets, where it is, and whether they confirmed it arrived.')
        yb = self.strip('What the client needs to know to use it')
        self.table(top, [('File or item', .34), ('Format', .14), ('Where it is', .26), ('Sent', .12), ('Got OK', .14)], yb=yb, rh=30, checkcol=[3, 4])
        self.done()

    def finalinv(self):
        top = self.head('Invoices and', 'payments', 'Deliver', 'Every invoice for this project, from the deposit to the last one. Chase on a schedule, not on a mood.')
        m = self.m; w = self.w; nh = 96; g = 14
        y = self.fields(top - 2, [('Project', .6), ('Payment terms', .4)]) - 4
        y = self.table(y, [('Invoice', .14), ('For', .26), ('Amount', .16), ('Sent', .14), ('Due', .14), ('Paid on', .16)], rows=5, rh=30, total='Total')
        y -= 16
        steps = [('One day late', 'A friendly reminder with the invoice attached'), ('One week late', 'A second reminder that asks for a payment date'),
                 ('Two weeks late', 'A phone call, then a short written summary'), ('One month late', 'A final notice, as far as my contract allows')]
        bh = y - self.B - nh - g
        self.box(m, y - bh, w, bh, fill=TINT, col=TINT)
        self.label(m + 14, y - 21, 'If a payment is late', col=INK); self.caps(m + w - 14, y - 21, 'Sent on', size=6.8, col=INK, right=True)
        st = (bh - 34) / len(steps)
        for k, (a, b) in enumerate(steps):
            yy = y - 34 - (k + 1) * st + st / 2 - 5
            self.check(m + 14, yy - 2)
            tw = self.text(m + 38, yy + 1, a, 'FrM', 12, INK)
            self.text(m + 38 + tw + 10, yy + 1, b, 'In', 9.8, INK, maxw=w - 38 - tw - 10 - 110)
            self.hl(m + w - 96, m + w - 14, yy - 2, col=INK)
        if st < 24: WARN.append('finalinv steps tight %s %.0f' % (self.tag, st))
        self.lbox(m, self.B + nh, w, nh, 'Notes')
        self.done()

    def numbers(self):
        top = self.head('Project in', 'numbers', 'Deliver', 'Ten minutes after the last invoice. Take the hours from the Time log, not from memory.')
        m = self.m; w = self.w; sh = 62; bw = 150
        rows = [('A', 'Fee I invoiced', 'Every invoice for this project, added up', False),
                ('B', 'Costs I paid', 'Stock, fonts, printing, helpers, payment fees', False),
                ('C', 'What the project earned', 'A minus B', True),
                ('D', 'Hours I quoted for', 'From Price the project', False),
                ('E', 'Hours I really worked', 'Calls, emails, changes and admin included', False),
                ('F', 'My real hourly rate', 'C divided by E', True),
                ('G', 'The rate I aim for', 'Compare it with F', False)]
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
        self.stats(self.B + sh, ['Hours over or under', 'Where they went', 'My next quote for this'], h=sh)
        self.done()

    def review(self):
        top = self.head('Project', 'review', 'Deliver', 'Fifteen minutes, within a week of delivery, while you still remember the details.')
        yb = self.strip('One lesson for the next project')
        self.grid(top, yb, [('What went well', None), ('What was hard', None), ('Where the hours went', 'Calls, changes, waiting, admin'),
                           ('What I would quote differently', None), ('Worth keeping', 'Files, emails, steps, checklists'),
                           ('Work with this client again?', 'Yes, yes with changes, or no')])
        self.done()

    def kindwords(self):
        top = self.head('Ask for', 'kind words', 'Deliver', 'Ask within a week of delivery. Four short questions are easier to answer than "could you write a testimonial".')
        m = self.m; w = self.w
        qs = ['What was going on before we started?', 'What was it like to work together?', 'What has changed since the project?', 'Who would you recommend me to?']
        qh = 34 + len(qs) * 24 + 8
        self.box(m, top - qh, w, qh, fill=TINT, col=TINT)
        self.label(m + 14, top - 21, 'Questions to send', col=INK)
        for i, q in enumerate(qs):
            yy = top - 34 - (i + 1) * 24 + 8
            self.text(m + 14, yy, '%d' % (i + 1), 'FrI', 15, self.ac); self.text(m + 36, yy, q, 'In', 11, INK, maxw=w - 50)
        yb = self.note('Ask for permission to share their words, with their name, before you use them.')
        self.table(top - qh - 16, [('Client', .24), ('Asked on', .16), ('Received', .14), ('May share', .15), ('Used where', .31)], yb=yb, rh=30, checkcol=[2, 3])
        self.done()

    def touch(self):
        top = self.head('Stay in', 'touch', 'Deliver', 'A past client is the easiest next project. Write after one month and again after three, with something useful.')
        yb = self.note('Ask how the work is doing for them. Offer one idea. Sell nothing in the first line.')
        self.table(top, [('Client', .22), ('Project ended', .17), ('Check in 1', .14), ('Check in 2', .14), ('Idea to offer them', .33)], yb=yb, rh=32)
        self.done()

    # extras --------------------------------------------------------
    def clientlist(self):
        top = self.head('Client', 'list', 'Extras', 'Everyone you have worked for, on one page. Tick the ones you would gladly work with again.')
        self.table(top, [('Client', .24), ('Contact', .22), ('Kind of work', .22), ('Since', .10), ('Rate', .12), ('Again', .10)], yb=self.B, rh=30, checkcol=5)
        self.done()

    def projdone(self):
        top = self.head('Projects', 'done', 'Extras', 'One line for each finished project, copied from Project in numbers. In a year this page will price your work for you.')
        self.table(top, [('Project', .25), ('Client', .17), ('Ended', .11), ('Fee', .13), ('Hours', .10), ('Real rate', .14), ('Again', .10)], yb=self.B, rh=30, checkcol=6)
        self.done()

    def templates(self):
        top = self.head('Templates', 'I reuse', 'Extras', 'Write a thing once, save it, and note here where it lives. The second project should be faster than the first.')
        yb = self.note('Each time you write the same email twice, it belongs on this page.')
        self.table(top, [('Template or file', .34), ('Where it lives', .46), ('Updated', .20)], yb=yb, rh=30,
                   first=['Proposal', 'Contract', 'Welcome message', 'Questions for a new client', 'Invoice', 'Delivery message', 'Request for kind words'])
        self.done()

    def process(self):
        top = self.head('My', 'process', 'Extras', 'The stages your projects usually go through. Clients trust a freelancer who can show them the road.')
        m = self.m; w = self.w; n = 5
        yb = self.strip('How I explain it in one sentence'); rh = (top - yb) / n
        for i in range(n):
            y = top - i * rh
            self.hl(m, m + w, y, col=INK, w=1.2 if i == 0 else 0.7)
            self.text(m, y - 36, '%d' % (i + 1), 'FrI', 28, self.ac)
            self.field(m + 40, y - 24, 'Stage', (w - 40) * .62); self.field(m + 40 + (w - 40) * .62 + 18, y - 24, 'Takes', (w - 40) * .38 - 18)
            self.field(m + 40, y - 52, 'I do', w - 40)
            if rh > 92: self.field(m + 40, y - 80, 'Client gets', w - 40)
            else: WARN.append('process rows tight %s %.0f' % (self.tag, rh))
        self.hl(m, m + w, top - n * rh, col=INK, w=1.2)
        self.done()

    def howiwork(self):
        top = self.head('How I', 'work', 'Extras', 'Decide these once, on a calm day, and put them in your welcome message and your contract.')
        self.numrows(top, self.B, [('Working hours', 'Days and times I can be reached'), ('Replies', 'How fast I answer, and where'),
                                   ('Rounds of changes', 'How many the fee includes'), ('Payment', 'Deposit, due dates, late fees'),
                                   ('Rush work', 'What counts as rush, and what it costs'), ('Quiet projects', 'What happens after two weeks of silence'),
                                   ('Time off', 'How much notice I give')])
        self.done()

    def retainer(self):
        top = self.head('Retainer', 'month', 'Extras', 'For clients who pay for a set number of hours each month. Count down from the hours included.')
        sh = 62
        y = self.fields(top - 2, [('Client', .40), ('Month', .28), ('Hours included', .32)]) - 4
        self.stats(self.B + sh, ['Hours used', 'Over or under', 'Carry over, or bill'], h=sh)
        self.table(y, [('Date', .13), ('What I did', .45), ('Asked by', .16), ('Hours', .13), ('Left', .13)], yb=self.B + sh + 16, rh=28)
        self.done()

    def build(self):
        self.n = 1; self.cover(); self.howto(); self.contents()
        self.glance(); self.pipeline(); self.workload(); self.deadlines()
        self.firstcontact(); self.discovery(); self.flags(); self.scope(); self.price(); self.proposal(); self.moneywords()
        self.checklist_new(); self.contacts(); self.brief(); self.needs(); self.kickcall()
        self.onpage(); self.milestones(); self.backwards(); self.tasks(); self.calendar(); self.risks()
        self.projweek(); self.timelog(); self.hoursquote(); self.update(); self.decisions(); self.meeting(); self.helpers()
        self.senddraft(); self.fround(); self.rounds(); self.change(); self.hardwords()
        self.beforedeliver(); self.handover(); self.finalinv(); self.numbers(); self.review(); self.kindwords(); self.touch()
        self.clientlist(); self.projdone(); self.templates(); self.process(); self.howiwork(); self.retainer(); self.lined(); self.dots()
        self.c.save()
        return self.seen


if __name__ == '__main__':
    out = '/home/claude/book/out/project/'
    os.makedirs(out, exist_ok=True)
    MON = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; SUN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    for size, tag, fn in [(letter, 'US Letter', 'US_Letter'), (A4, 'A4', 'A4')]:
        for days, dn in [(MON, 'Monday_Start'), (SUN, 'Sunday_Start')]:
            path = out + 'Client_Project_Planner_%s_%s.pdf' % (fn, dn)
            toc = C(out + '_toc.pdf', size, tag, days).build()
            seen = C(path, size, tag, days, toc).build()
            print(path, 'pages', seen[-1][2])
            if seen[-1][2] != fp.PAGES: WARN.append('page count %d != %d' % (seen[-1][2], fp.PAGES))
    print('WARNINGS', len(WARN))
    for x in sorted(set(WARN)): print(' ', x)
