# The Portfolio Planner: for freelancers who need a portfolio that wins work (choose the pieces, write case studies, collect proof, build, share, keep it current).
# Reuses class P (focus_planner.py), G (goal_planner.py), C (project_planner.py), M (money_planner.py), L (launch_planner.py) and N (first90_planner.py); keep all six.
# Builds 4 PDFs (US Letter and A4, Monday and Sunday start) into /home/claude/book/out/portfolio/. Must print WARNINGS 0.
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import focus_planner as fp
from focus_planner import INK, SOFT, LINE, HAIR, CORAL, TINT, TEAL, MUST, SAGE, NAVY, WHITE, FULL, WARN, sw, letter, A4
from first90_planner import N

fp.NAME = 'The Portfolio Planner'
fp.PAGES = 52
fp.SEC.clear()
fp.SEC.update({'Start here': CORAL, 'Aim': NAVY, 'Choose': TEAL, 'Case studies': CORAL, 'Proof': MUST, 'Build': SAGE, 'Share': TEAL,
               'Thirty days': NAVY, 'Keep': MUST, 'Extras': NAVY})
SEC = fp.SEC


class F(N):
    def __init__(self, *a, **k):
        N.__init__(self, *a, **k)
        self.c.setTitle(fp.NAME + ' for Freelancers (' + self.tag + ')')
        self.c.setSubject('Undated planner for freelancers: choose your best work, write case studies, collect testimonials and build a portfolio. For personal use.')

    # start here ----------------------------------------------------
    def cover(self):
        c = self.c; m = self.m; W, H = self.W, self.H
        c.setFillColor(TINT); c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(TEAL); c.rect(0, H - 16, W, 16, stroke=0, fill=1)
        self.caps(m, H - 62, 'Inkwell and Co', col=INK, size=6.8)
        self.caps(W - m, H - 62, 'Undated, start on any day', right=True, col=INK, size=6.8)
        c.setFillColor(INK); c.setFont('Fr', 78)
        c.drawString(m - 4, H - 232, 'The'); c.drawString(m - 4, H - 312, 'Portfolio')
        c.setFillColor(CORAL); c.setFont('FrI', 78); c.drawString(m - 4, H - 392, 'Planner.')
        self.text(m, H - 434, 'For freelancers. Less work shown, more work won.', 'FrI', 18.4, TEAL, maxw=self.w)
        self.hl(m, W - m, H - 462, col=INK, w=1.3)
        x = m
        for i, t in enumerate(['Choose.', 'Tell the story.', 'Show the proof.']):
            self.sq(x, H - 496, 9, [CORAL, MUST, TEAL][i]); x += 17
            x += self.text(x, H - 497, t, 'FrM', 15.5, INK) + 24
        secs = [('Aim', 'What it is for, who reads it, a thirty day map', NAVY), ('Choose', 'Every piece listed, scored and cut to six', TEAL),
                ('Case studies', 'Facts, results, story, pictures, a final check', CORAL), ('Proof', 'Testimonials, numbers, kind words', MUST),
                ('Build', 'Where it lives, site map, pages, sketches', SAGE), ('Share', 'Who to tell, words to use, what happened', TEAL),
                ('Thirty days', 'Day boxes, week plan, one sitting, stuck', NAVY), ('Keep', 'After each project, a refresh, retiring work', MUST)]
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
        y = self.para(m, y, w, 'Most portfolios are not short of work. They are short of decisions: which pieces, in what order, with what story, '
                      'for which client. This planner asks for those decisions one page at a time, on paper, before you open a website builder.',
                      'Fr', 13.4, 20, INK)
        y -= 16
        steps = [('Decide who it is for', 'What this is for and The client who reads it give every later choice a reader and a job.'),
                 ('Choose less', 'Everything I have made, Score each piece and The short list cut the pile down to about six.'),
                 ('Tell what happened', 'Case study on a page, Results worth showing and The story in six lines turn a picture into a reason to hire you.'),
                 ('Let others speak', 'Testimonial tracker, Words for asking and My numbers collect proof that does not come from you.'),
                 ('Build, share, keep', 'Site map, Before it goes live, Launch list and After every project carry it from paper to the people who hire.')]
        for i, (t, b) in enumerate(steps):
            self.text(m, y - 8, '%d' % (i + 1), 'FrI', 32, self.ac)
            self.text(m + 40, y, t, 'FrM', 14.5, INK)
            y = self.para(m + 40, y - 18, w - 40, b, 'In', 10.8, 15.5, SOFT) - 15 - (self.H - 792) / 8
        g = 14; cw = (w - g) / 2; bh = 104
        rh_ = [('One sitting', 'Forty five minutes', 'Portfolio sitting page.'), ('Every week', 'Three sittings', 'Week plan, day boxes.'),
               ('In thirty days', 'Six pieces live', 'Thirty day map.')]
        yt = y + 2 - (self.H - 792) / 8; g3 = 12; bw = (w - 2 * g3) / 3; rhh = yt - (self.B + bh + 14) - 24
        self.label(m, yt - 4, 'A pace that fits beside paid work', col=INK)
        for i, (t1, t2, t3) in enumerate(rh_):
            x = m + i * (bw + g3); self.box(x, yt - 18 - rhh, bw, rhh)
            self.caps(x + 12, yt - 18 - 20, t1, size=6.8, col=INK)
            self.text(x + 12, yt - 18 - rhh / 2 - 8, t2, 'FrI', 15.5, self.ac, maxw=bw - 20)
            self.text(x + 12, yt - 18 - rhh + 13, t3, 'In', 9.2, SOFT, maxw=bw - 20)
        if rhh < 70: WARN.append('howto rhythm too short %s %.0f' % (self.tag, rhh))
        for i, (lab, txt) in enumerate([('Printing', 'Print at 100 percent or choose "fit to page". The margins leave room for a hole punch. '
                                         'The pages also work in any tablet app that lets you write on a PDF.'),
                                        ('Good to know', 'This planner organizes your portfolio. It cannot promise clients or income, and it is not '
                                         'legal advice. What you may show depends on your contracts, so read them or ask.')]):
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
        find = [('Too much work to choose from', 'Score each piece'), ('I signed an agreement', 'May I show it'), ('Nothing I can show yet', 'A project I set myself'),
                ('I have no numbers', 'Results worth showing'), ('Nobody has written about me', 'Words for asking'), ('I keep putting it off', 'When I am stuck')]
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

    # aim -----------------------------------------------------------
    def purpose(self):
        top = self.head('What this', 'is for', 'Aim', 'A portfolio is not a record of everything you have done. It is an argument for the next job. Decide the job first.')
        y = self.fields(top - 2, [('Today', .34), ('I want it live by', .66)]) - 4
        yb = self.strip('In one sentence: after two minutes on my portfolio, a client should think')
        self.grid(y, yb, [('The work I want more of', 'Kind of project, size, field'), ('The work I want less of', 'Even if I am good at it'),
                          ('Who should say yes faster', 'The person who decides to hire'), ('What it has to do', 'Get a call, a quote request, a reply')])
        self.done()

    def reader(self):
        top = self.head('The client', 'who reads it', 'Aim', 'Picture one real person opening your link between two meetings. Write for them, not for other freelancers.')
        yb = self.strip('Three clients like this, by name')
        self.grid(top, yb, [('Who they are', 'Role, company size, field'), ('What they need done', 'In the words they would use'),
                           ('What they fear', 'Late, off brief, hard to work with'), ('What convinces them', 'Results, names, a clear process'),
                           ('How long they will look', 'And on what screen'), ('What they do next', 'Write, call, forward the link')])
        self.done()

    def audit(self):
        top = self.head('Where it', 'stands today', 'Aim', 'Open what you have now, or the folder that stands in for it, and tick only what is true today. No portfolio yet? Skip to the next page.')
        yb = self.strip('The first thing a stranger would notice, good or bad')
        first = ['It says what I do in the first line', 'The best piece is the first piece', 'It shows the work I want more of', 'It loads fast and reads well on a phone',
                 'There is one clear way to contact me', 'Nothing on it is older than I would like']
        each = ['Says who the client was, if I may', 'Says what the problem was', 'Says what I did, and what others did', 'Shows a result or a reaction',
                'Has pictures that can be read', 'Ends with a next step']
        self.twolists(top - 4, yb, ('First impression', first, NAVY), ('Each piece', each, CORAL))
        self.done()

    def admire(self):
        top = self.head('Portfolios', 'I admire', 'Aim', 'Look at five, at most. Note what each one does well and what you could borrow as an idea. Borrow the thinking, never the words or the work.')
        yb = self.note('Stop at five. Looking at portfolios feels like working on yours. It is not.')
        self.table(top, [('Whose', .20), ('What works', .32), ('What I would do differently', .30), ('Idea to borrow', .18)], yb=yb, rh=62)
        self.done()

    def hiredfor(self):
        top = self.head('What I want', 'to be hired for', 'Aim', 'Six short answers. They become the first lines of your home page, so plain words win.')
        self.numrows(top, self.B, [('I am a', 'What a client would type into a search'), ('I help', 'Who, in words they would use'),
                                   ('To', 'The job I do for them'), ('So that', 'The result they care about'),
                                   ('My three services', 'The ones the portfolio must prove'), ('Not shown here', 'Work I do but will not lead with')])
        self.done()

    def map30(self):
        top = self.head('Thirty day', 'map', 'Aim', 'The whole job on one page. Tick what is done, cross out what does not fit you and add your own lines.')
        yb = self.note('Thirty days is a pace, not a rule. Paid work comes first. Pick the map up again where you left it.')
        self.plan3(top - 2, yb, [
            ('Days 1 to 10', 'Decide, choose and ask', CORAL,
             ['Reader and aim written', 'Every piece listed', 'Pieces scored', 'Short list of six', 'Permissions asked',
              'Testimonials asked', 'Files gathered']),
            ('Days 11 to 20', 'Write the case studies', MUST,
             ['Facts for each piece', 'Results found', 'First case study drafted', 'All six drafted', 'Pictures chosen',
              'Read aloud and cut', 'Client approvals in']),
            ('Days 21 to 30', 'Build it and tell people', TEAL,
             ['Home for it chosen', 'Site map drawn', 'Home and about written', 'Pieces in place', 'Checked on a phone',
              'Live', 'Twenty people told'])])
        self.done()

    # choose --------------------------------------------------------
    def inventory(self):
        top = self.head('Everything', 'I have made', 'Choose', 'Empty your folders onto this page: paid work, work from a job, things you made for yourself. Do not judge yet. Print it twice if you need to.')
        self.table(top, [('Piece of work', .30), ('For whom', .22), ('Year', .10), ('What it was for', .28), ('Paid', .10)], yb=self.B, rh=27, checkcol=4)
        self.done()

    def score(self):
        top = self.head('Score', 'each piece', 'Choose', 'Give each piece 0, 1 or 2 in every column and add them up. The total is a guide. A favorite with a low score is still a favorite, but ask why.')
        yb = self.note('2 means yes, clearly. 1 means partly. 0 means no. The highest totals go on The short list.')
        self.table(top, [('Piece of work', .24), ('Work I want', .14), ('Has a result', .14), ('May show', .11), ('Looks good', .135), ('Proud of it', .135), ('Total', .10)],
                   yb=yb, rh=30)
        self.done()

    def shortlist(self):
        top = self.head('The', 'short list', 'Choose', 'Six pieces, strongest first. A client who sees three good ones and leaves has seen enough. Each piece is here to prove one thing.')
        yb = self.strip('The piece I am leaving out, and why that is fine')
        self.table(top, [('No.', .08), ('Piece of work', .30), ('Proves that I can', .34), ('Service it sells', .28)], rows=6, rh=(top - 22 - yb) / 6,
                   first=['1', '2', '3', '4', '5', '6'])
        self.done()

    def permission(self):
        top = self.head('May I', 'show it', 'Choose', 'Check before you publish. Read what you signed, then ask in writing and keep the answer. This page is a memory aid and not legal advice.')
        yb = self.note('If the answer is no, ask what you may say. Field and result are often fine without the name.')
        self.table(top, [('Piece of work', .25), ('What I signed', .21), ('Asked on', .12), ('Yes', .08), ('With name', .12), ('Limits they set', .22)], yb=yb, rh=34,
                   checkcol=[3, 4])
        self.done()

    def askwords(self):
        top = self.head('Words for', 'asking to show it', 'Choose', 'Borrow these, change the parts in brackets, and send them before you build anything around the piece.')
        self.scriptpage(top, [('Asking a past client', 'I am updating my portfolio and would like to include [project]. I would show [what] and describe the result. May I, and may I use your name?'),
                              ('When there is an agreement', 'Our agreement asks me to keep the work private. Would you allow a short description without your name, and without [sensitive detail]?'),
                              ('Offering to show it first', 'I have attached the page as it would appear. Tell me if anything should be changed or left out. I will not publish it before you say yes.'),
                              ('Work from a past job', 'I worked on [project] while at [company]. I would like to describe my part in it in my portfolio, with credit to the team. Is that all right with you?'),
                              ('When the answer is no', 'Thank you for telling me. I will leave it out. If that changes later, or a short mention without details is possible, I would be glad to hear.')])
        self.done()

    def gaps(self):
        top = self.head('What is', 'missing', 'Choose', 'Hold The short list beside What I want to be hired for. Where a service has no piece behind it, there is a gap to close.')
        yb = self.strip('The gap I will close first, and by when')
        self.grid(top, yb, [('Services with no piece', 'What I sell but cannot show'), ('Clients I want but cannot show', 'A field, a size, a kind of company'),
                           ('Pieces that are too old', 'And what could replace them'), ('Work I can redo or extend', 'A better version of a real job'),
                           ('Something I could make myself', 'A real problem, solved as if paid'), ('Someone I could make it for', 'A small job at a fair price')])
        self.done()

    def selfproject(self):
        top = self.head('A project', 'I set myself', 'Choose', 'When you cannot show the work you want, make it. Write the brief as a client would, keep it small, and say on the page that it was self set.')
        y = self.fields(top - 2, [('Working title', .56), ('Finished by', .44)]) - 4
        yb = self.strip('How I will say it was self set, in one honest line')
        self.grid(y, yb, [('The problem', 'A real one, for a real kind of client'), ('Who it is for', 'A company or person I can describe'),
                          ('What I will make', 'Small enough for two weeks'), ('How I will know it is good', 'A test, a reaction, a measure'),
                          ('Service it proves', 'From What I want to be hired for'), ('Steps', 'Five or fewer')])
        self.done()

    # case studies --------------------------------------------------
    def casepage(self):
        top = self.head('Case study', 'on a page', 'Case studies', 'Print one for each piece on The short list. Notes are enough here. The writing comes later, and it is easier with this beside you.')
        y = self.fields(top - 2, [('Piece', .40), ('Client', .34), ('When', .26)]) - 4
        yb = self.strip('If a reader remembers one thing about this project, it should be')
        self.grid(y, yb, [('Where they started', 'What was not working, and for whom'), ('What they asked for', 'The brief, the deadline, the limits'),
                          ('What I did', 'Steps and choices, my part only'), ('The hard part', 'And how it was solved'),
                          ('What changed', 'A number, a reaction, a next step'), ('What I would show', 'Pictures, pages, a before and after')])
        self.done()

    def facts(self):
        top = self.head('Gather', 'the facts', 'Case studies', 'Fifteen minutes with your inbox and your files before you write a word. Tick what you found. Dates and names fade faster than you think.')
        y = self.fields(top - 2, [('Piece', .56), ('Folder', .44)]) - 6
        yb = self.strip('What I could not find, and who might have it')
        num = ['Start date and finish date', 'How long it took me', 'Who else worked on it', 'What the client measured before', 'What they measured after',
               'What they said when it was delivered']
        col = ['The brief or first email', 'Early sketches or drafts', 'The finished files', 'Pictures of it in use', 'A link that still works',
               'Their written yes to show it']
        self.twolists(y, yb, ('Facts and figures', num, CORAL), ('Things to collect', col, TEAL))
        self.done()

    def results(self):
        top = self.head('Results', 'worth showing', 'Case studies', 'A result is anything that changed because of your work. Write only what you can back up, and say where each figure comes from.')
        y = self.table(top, [('What changed', .30), ('Before', .16), ('After', .16), ('Where the figure is from', .26), ('May use', .12)], rows=5, rh=36, checkcol=4)
        yb = self.note('Never round up and never guess. "The client told me" is a fair source if you say so.')
        self.grid(y - 16, yb, [('No numbers? Ask the client', 'What was easier, faster or better afterwards'), ('Results that are not numbers', 'Kept using it, came back, told others')])
        self.done()

    def beforeafter(self):
        top = self.head('Before', 'and after', 'Case studies', 'The fastest way to show a change. Sketch it, paste it or describe it. If there is no before, show the brief beside the result.')
        m = self.m; w = self.w; g = 14; cw = (w - g) / 2
        y = self.fields(top - 2, [('Piece', 1.0)]) - 4
        yb = self.strip('The one picture that shows the change best')
        bh = (y - yb) * 0.56
        for k, lab in enumerate(['Before', 'After']):
            x = m + k * (cw + g)
            self.box(x, y - bh, cw, bh, fill=None)
            self.label(x + 14, y - 20, lab, col=self.ac if k else INK)
            self.dotarea(x + 14, y - bh + 14, cw - 28, y - 36)
        self.grid(y - bh - g, yb, [('What is different', 'Three things, one line each'), ('Why it matters to the client', 'Time, money, fewer questions')])
        self.done()

    def story(self):
        top = self.head('The story', 'in six lines', 'Case studies', 'One or two sentences in each row, in the order a reader needs them. Read it aloud. If you would not say it, change it.')
        self.numrows(top, self.B, [('The client', 'Who they are, in one line'), ('The problem', 'What was not working'),
                                   ('The brief', 'What I was asked to do'), ('The work', 'What I did and why'),
                                   ('The result', 'What changed, with its source'), ('Their words', 'Only what they agreed to')])
        self.done()

    def headline(self):
        top = self.head('Headline and', 'first lines', 'Case studies', 'Most visitors read the title and two lines, then look at the pictures. Spend your best effort there.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('Piece', 1.0)]) - 2
        ph = 132
        self.box(m, y - ph, w, ph, fill=TINT)
        self.label(m + 14, y - 20, 'Three tries at the title: what was done, for whom, with what result', maxw=w - 28)
        for k in range(3):
            yy = y - 50 - k * 30
            self.text(m + 14, yy - 4, '%d' % (k + 1), 'FrI', 19, self.ac); self.hl(m + 36, m + w - 14, yy - 4, col=INK)
        y -= ph + 14
        yb = self.strip('The title I am using')
        self.grid(y, yb, [('The first two lines', 'Client, problem and result, no warm up'), ('My part, in one line', 'So nobody has to guess'),
                          ('Words to cut', 'Passionate, unique, solutions, journey'), ('The next step for the reader', 'A button, a link, a question')])
        self.done()

    def pictures(self):
        top = self.head('Pictures', 'to show', 'Case studies', 'Plan the pictures like the words: each one is there for a reason. Five that can be read beat fifteen that cannot.')
        yb = self.note('Write one line under each picture. A caption gets read more often than the paragraph beside it.')
        self.table(top, [('Picture', .24), ('What it shows', .30), ('Have it', .11), ('To make', .11), ('Caption', .12), ('Cleared', .12)], yb=yb, rh=33,
                   checkcol=[2, 3, 4, 5])
        self.done()

    def casecheck(self):
        top = self.head('Case study', 'check', 'Case studies', 'Before a piece goes on the site. If you can, hand it to someone outside your field and watch where they stop reading.')
        y = self.fields(top - 2, [('Piece', .56), ('Read by', .44)]) - 6
        yb = self.strip('What my reader stumbled over')
        reads = ['The title says what was done', 'The first two lines stand alone', 'It can be read in two minutes', 'My part is clear', 'Every picture has a caption',
                 'It ends with a next step']
        true = ['Every figure has a source', 'Nothing is rounded up', 'The team is credited', 'The client has said yes in writing', 'Nothing private can be read in a picture',
                'Names are spelled right']
        self.twolists(y, yb, ('It reads well', reads, TEAL), ('It is true and allowed', true, CORAL))
        self.done()

    def casetracker(self):
        top = self.head('Case study', 'tracker', 'Case studies', 'All six pieces on one page. Tick each step as it is done and you will always know what the next sitting is for.')
        sh = 62; yb = self.B + sh + 16
        self.table(top, [('Piece of work', .27), ('Facts', .10), ('Result', .10), ('Draft', .10), ('Pictures', .11), ('Checked', .11), ('Client OK', .12), ('Live', .09)],
                   rows=8, rh=(top - 22 - yb) / 8, checkcol=[1, 2, 3, 4, 5, 6, 7])
        self.stats(self.B + sh, ['Pieces live', 'Next to finish', 'Waiting on'], h=sh)
        self.done()

    # proof ---------------------------------------------------------
    def testtracker(self):
        top = self.head('Testimonial', 'tracker', 'Proof', 'Ask within a week of delivery, while the client still remembers how it felt. One reminder after seven days is polite, not pushy.')
        yb = self.note('Ask to use the name, role and company. Without them a quote is worth far less.')
        self.table(top, [('Client', .24), ('Project', .22), ('Asked on', .13), ('Reminded', .12), ('Received', .12), ('Name OK', .11), ('Used', .06)], yb=yb, rh=31,
                   checkcol=[3, 4, 5, 6])
        self.done()

    def testwords(self):
        top = self.head('Words for', 'asking', 'Proof', 'People want to help and do not know what to write. Make it easy: ask three questions, or offer a draft they can change.')
        self.scriptpage(top, [('Asking for a testimonial', 'I enjoyed working on [project]. Would you write two or three sentences about how it went? I would like to show them with your name and role.'),
                              ('Three questions that help', 'What was the situation before we started? What was it like to work with me? What has changed since? Short answers are perfect.'),
                              ('Offering a draft', 'I know you are busy. Here is a short draft based on what you said in [email or call]. Change anything you like, or say no freely.'),
                              ('A gentle reminder', 'A short nudge about the few lines for my portfolio. Two sentences are plenty. If now is a bad time, tell me and I will ask again next month.'),
                              ('Saying thank you', 'Thank you, this means a lot. I will use it on [page] with your name and role as written below. Tell me if you would like anything changed.')])
        self.done()

    def shape(self):
        top = self.head('A testimonial,', 'shaped', 'Proof', 'Long praise goes unread. Find the strongest sentence, cut around it, and send the short version back for a yes. Never change what they meant.')
        y = self.fields(top - 2, [('From', .40), ('Role and company', .60)]) - 4
        yb = self.strip('Short version approved on, and where it will appear')
        self.grid(y, yb, [('Their words, as received', None), ('The strongest sentence', 'The one a stranger would believe'),
                          ('What it proves', 'Results, speed, easy to work with'), ('The short version', 'Two sentences, their words only')])
        self.done()

    def mynumbers(self):
        top = self.head('My', 'numbers', 'Proof', 'Plain counts a client can take in at a glance. Count from your records, not from memory, and leave out any line that does not help you yet.')
        sh = 62
        self.lettered(top, self.B + sh + 16, [
            ('A', 'Years I have done this work', 'Including the years in a job', False),
            ('B', 'Projects finished', 'Paid ones, counted from my records', False),
            ('C', 'Clients I have worked with', 'Each one counted once', False),
            ('D', 'Clients who came back', 'A second project or more', False),
            ('E', 'Share who came back', 'D divided by C', True),
            ('F', 'Fields I know well', 'Where I need no explaining', False),
            ('G', 'Usual time from yes to delivery', 'For my main service', False)])
        self.stats(self.B + sh, ['The number I will lead with', 'Counted on', 'Count again on'], h=sh)
        self.done()

    def kindwords(self):
        top = self.head('Kind words', 'bank', 'Proof', 'Praise arrives in emails, calls and comments, then disappears. Copy it here the day it arrives. Ask before any of it goes public.')
        yb = self.note('A sentence from a real email, used with permission, beats a paragraph you asked for.')
        self.table(top, [('Who said it', .20), ('What they said', .44), ('Where', .14), ('Date', .11), ('May use', .11)], yb=yb, rh=44, checkcol=4)
        self.done()

    def otherproof(self):
        top = self.head('Other', 'proof', 'Proof', 'Anything that shows other people trust your work: a talk, an article, a course you taught, a prize, a feature, a client name you may use.')
        yb = self.note('Link to the source wherever you can. Proof that can be checked is proof that is believed.')
        self.table(top, [('What', .26), ('Where or by whom', .26), ('Year', .10), ('Link or file', .26), ('Shown', .12)], yb=yb, rh=34, checkcol=4)
        self.done()

    # build ---------------------------------------------------------
    def home(self):
        top = self.head('Where', 'it lives', 'Build', 'A site of your own, a page on a platform, a PDF you send. The best home is the one your clients already open and you will keep up to date.')
        y = self.table(top, [('Option', .22), ('Cost a year', .15), ('Time to set up', .17), ('Clients use it', .17), ('I can update it', .16), ('Choice', .13)],
                       rows=4, rh=36, checkcol=[3, 4, 5])
        yb = self.strip('Address of my portfolio, and where I will also send a PDF')
        self.grid(y - 16, yb, [('What I need it to do', 'Show six pieces, be found, take messages'), ('What I do not need yet', 'A blog, a shop, animation')])
        self.done()

    def sitemap(self):
        top = self.head('Site', 'map', 'Build', 'Few pages, each with one job. Write under each box what a visitor should learn there and where the page sends them next.')
        m = self.m; w = self.w; c = self.c
        yb = self.strip('The one action every page should lead to')
        extra = (top - yb) - 530
        hh = 50; hw = 190; hx = m + (w - hw) / 2; y = top - 4
        self.box(hx, y - hh, hw, hh, fill=TINT)
        self.label(hx + 14, y - 20, 'Home'); self.hl(hx + 14, hx + hw - 14, y - hh + 13, col=INK)
        g = 12; bw = (w - 3 * g) / 4; bh = 104 + extra * 0.25; y2 = y - hh - 34
        self.vl(m + w / 2, y2 + 17, y - hh, col=INK, w=0.9)
        self.hl(m + bw / 2, m + w - bw / 2, y2 + 17, col=INK, w=0.9)
        for i, lab in enumerate(['Work', 'About', 'Services', 'Contact']):
            x = m + i * (bw + g)
            self.vl(x + bw / 2, y2, y2 + 17, col=INK, w=0.9)
            self.box(x, y2 - bh, bw, bh)
            self.label(x + 12, y2 - 20, lab, maxw=bw - 24)
            yy = y2 - 46
            while yy > y2 - bh + 9:
                self.hl(x + 12, x + bw - 12, yy); yy -= 24
        y3 = y2 - bh - 34; sw_ = (w - 5 * g) / 6; sh = 88 + extra * 0.2
        self.vl(m + bw / 2, y3 + 17, y2 - bh, col=INK, w=0.9)
        self.hl(m + sw_ / 2, m + w - sw_ / 2, y3 + 17, col=INK, w=0.9)
        for i in range(6):
            x = m + i * (sw_ + g)
            self.vl(x + sw_ / 2, y3, y3 + 17, col=INK, w=0.9)
            self.box(x, y3 - sh, sw_, sh, r=5)
            self.caps(x + 9, y3 - 17, 'Piece %d' % (i + 1), size=6.4, col=INK, maxw=sw_ - 14)
            yy = y3 - 40
            while yy > y3 - sh + 8:
                self.hl(x + 9, x + sw_ - 9, yy); yy -= 22
        y4 = y3 - sh - 16
        if y4 - yb < 96: WARN.append('sitemap grid short %s %.0f' % (self.tag, y4 - yb))
        self.grid(y4, yb, [('What a visitor does first', 'Reads, scrolls, clicks a piece'), ('Pages I will not build yet', 'So the first version gets finished')])
        self.done()

    def homepage(self):
        top = self.head('Home page', 'plan', 'Build', 'From the top of the screen down. A visitor who reads only the first two rows should still know what you do and for whom.')
        self.numrows(top, self.B, [('First line', 'From What I want to be hired for'), ('Second line', 'Who it is for, and the result'),
                                   ('Three pieces', 'The first three of The short list'), ('Proof', 'A quote, client names, a number'),
                                   ('How I work', 'Three steps from first message to done'), ('Next step', 'One button, one sentence')])
        self.done()

    def about(self):
        top = self.head('About', 'page', 'Build', 'Clients read it to find out what working with you is like. Write to them in the first person, and keep your life story short.')
        yb = self.strip('The line I would say out loud if we met')
        self.grid(top, yb, [('What I do and for whom', 'The first two lines, again'), ('How I got here', 'Three lines, only what helps a client trust me'),
                           ('How I work', 'Steps, tools, how often they hear from me'), ('What clients say about me', 'From Kind words bank'),
                           ('A little of me', 'Where I am, one thing I care about'), ('How to reach me', 'And how fast I answer')])
        self.done()

    def hirepage(self):
        top = self.head('Services', 'and contact', 'Build', 'Make it easy to say yes. Say what you offer, roughly what it costs or how you price, and exactly what happens after they write.')
        y = self.table(top, [('Service', .26), ('The client gets', .34), ('Takes about', .18), ('Price from', .22)], rows=4, rh=34)
        yb = self.strip('What happens after they write, and how soon')
        self.grid(y - 16, yb, [('Questions clients always ask', 'Answer them here, before they have to'), ('What I ask in the contact form', 'Three questions, not ten')])
        self.done()

    def sketch(self):
        top = self.head('Page', 'sketch', 'Build', 'Draw boxes for titles, pictures and buttons before you open any tool. Start with the phone. If it works there, it works anywhere.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('Page', 1.0)]) - 6
        yb = self.note('One sketch for each kind of page: home, a case study, about. Print as many as you need.')
        g = 18; pw = w * 0.30; dw = w - pw - g; fh = y - yb - 18
        self.caps(m, y - 2, 'Wide screen', size=6.8, col=INK); self.caps(m + dw + g, y - 2, 'Phone', size=6.8, col=INK)
        yt = y - 12
        self.box(m, yt - fh + 12, dw, fh - 12, r=9)
        self.hl(m, m + dw, yt - 22, col=INK, w=0.9)
        for k in range(3): self.sq(m + 12 + k * 13, yt - 15, 6, [CORAL, MUST, TEAL][k])
        self.dotarea(m + 14, yt - fh + 26, dw - 28, yt - 38)
        px = m + dw + g
        self.box(px, yt - fh + 12, pw, fh - 12, r=16)
        self.hl(px + pw / 2 - 18, px + pw / 2 + 18, yt - 13, col=INK, w=2.2)
        self.dotarea(px + 14, yt - fh + 26, pw - 28, yt - 38)
        self.done()

    def pdfversion(self):
        top = self.head('A version', 'to send', 'Build', 'Some clients want an attachment, and a pitch works best when it shows only what fits. Build one short PDF, then adjust it for each client.')
        yb = self.strip('Sent to, on, and what I changed for them')
        pdf = ['First page says who I am and what I do', 'Three pieces, the best first', 'One page for each piece', 'A quote or a number on each page',
               'Contact details on the last page', 'Small enough to send by email']
        fit = ['Pieces chosen for their field', 'Their kind of problem comes first', 'A line on why I am writing to them', 'Nothing they would find irrelevant',
               'File named with my name and theirs', 'Link to the full portfolio']
        self.twolists(top - 4, yb, ('The short PDF', pdf, SAGE), ('Fitted to one client', fit, CORAL))
        self.done()

    def golive(self):
        top = self.head('Before it', 'goes live', 'Build', 'One slow pass on the day before you tell anyone. Borrow a second pair of eyes for the words and a second phone for the screens.')
        y = top - 4
        Lg = [('Words', ['Read aloud from start to end', 'Spelling checked by someone else', 'Client and company names right']),
              ('Pictures', ['Sharp, and quick to load', 'Described in words for screen readers', 'Nothing private can be read in them'])]
        Rg = [('It works', ['Read on a phone, start to end', 'Every link and button tried', 'Contact form tested with a real message']),
              ('It can be found', ['Page titles say what I do', 'My name finds it in a search', 'Link added to my email signature'])]
        self.tickpage(y, Lg, Rg, 'Still to fix', 'Went live on')
        self.done()

    # share ---------------------------------------------------------
    def launchlist(self):
        top = self.head('Launch', 'list', 'Share', 'A portfolio nobody is sent is a diary. Past clients first, then people who refer work, then the clients you want. One by one, not in a group message.')
        yb = self.note('Give each person a reason: the piece they were part of, or the one closest to their work.')
        self.table(top, [('Name', .22), ('Why them', .25), ('Piece to point at', .23), ('Sent', .09), ('Replied', .10), ('Thanked', .11)], yb=yb, rh=30,
                   checkcol=[3, 4, 5])
        self.done()

    def sharewords(self):
        top = self.head('Words for', 'sharing it', 'Share', 'Short notes that give the reader something to look at and nothing to feel guilty about. Change the parts in brackets.')
        self.scriptpage(top, [('To a past client', 'I have rebuilt my portfolio and [project] is in it. Thank you again for that work. If anything on the page should be changed, tell me and I will fix it.'),
                              ('To someone who refers work', 'My new portfolio is up. If someone asks you for a [what you do], this is the link to send: [link]. The first piece shows the kind of work I want more of.'),
                              ('To a client I would like', 'I help [who] with [what]. This short case study is close to what you do: [link]. If it is useful, I would be glad to talk about [their thing].'),
                              ('A public post', 'New in my portfolio: how [client or field] went from [before] to [after]. What I did, what was hard and what changed: [link].'),
                              ('In my email signature', '[Name], [what I do] for [who]. Recent work: [link].')])
        self.done()

    def places(self):
        top = self.head('Where my', 'link lives', 'Share', 'Every place that shows your name should lead to the same portfolio. Old links and half filled profiles cost you quietly.')
        yb = self.note('Search for your own name once a quarter and follow every result to the end.')
        self.table(top, [('Place', .25), ('What it says about me', .34), ('Link right', .13), ('Up to date', .13), ('Checked on', .15)], yb=yb, rh=33,
                   checkcol=[2, 3], first=['Email signature', 'Main profile', 'Second profile', 'Invoices and quotes', 'Directory or listing'])
        self.done()

    def reuse(self):
        top = self.head('One case study,', 'five uses', 'Share', 'You did the hard part when you wrote it. Now cut it into pieces, one a week, each pointing back to the full story.')
        y = self.fields(top - 2, [('Case study', 1.0)]) - 4
        self.numrows(y, self.B, [('The result', 'The change, in two sentences and a link'), ('The before and after', 'One picture with a caption'),
                                 ('A lesson', 'What I would tell someone starting this'), ('A question clients ask', 'Answered with this project'),
                                 ('A pitch', 'Sent to three clients in the same field')])
        self.done()

    def happened(self):
        top = self.head('What', 'happened', 'Share', 'One row a week for the first twelve weeks. You are looking for the piece people open and the place they come from, not for big numbers.')
        sh = 62; yb = self.B + sh + 16
        self.table(top, [('Week of', .15), ('Visits', .11), ('Messages', .13), ('Calls', .10), ('Quotes', .11), ('Found me through', .22), ('Piece they named', .18)],
                   rows=12, rh=(top - 22 - yb) / 13, total='Twelve weeks')
        self.stats(self.B + sh, ['Piece opened most', 'Where enquiries came from', 'One change to make'], h=sh)
        self.done()

    # thirty days ---------------------------------------------------
    def thirty(self):
        top = self.head('Thirty', 'days', 'Thirty days', 'One box a day. Color it if you gave the portfolio one sitting, however short. Tinted boxes close the three parts of Thirty day map.')
        y = self.fields(top - 2, [('Day 1 is', .30), ('Day 10 is', .35), ('Day 30 is', .35)]) - 6
        yb = self.note('A missed day is not a broken chain. Color the next one.')
        bh = self.boxes(y, yb, 30, 6, tint=(10, 20, 30), g=8, big=16)
        if bh < 50: WARN.append('thirty boxes short %s %.0f' % (self.tag, bh))
        self.done()

    def weekplan(self):
        top = self.head('Week', 'plan', 'Thirty days'); m = self.m; w = self.w
        y = self.fields(top - 2, [('Week of', .36), ('Days so far', .30), ('Sittings planned', .34)]) - 2
        ph = 112
        self.box(m, y - ph, w, ph, fill=TINT)
        self.label(m + 14, y - 20, 'Three things the portfolio needs this week', maxw=w - 28)
        for k in range(3):
            yy = y - 46 - k * 26
            self.text(m + 14, yy - 4, '%d' % (k + 1), 'FrI', 19, self.ac); self.hl(m + 36, m + w - 14, yy - 4, col=INK)
        y -= ph + 12
        dw = 92; half = (w - dw) / 2
        self.caps(m + dw, y - 2, 'Paid work', size=6.8, col=INK); self.caps(m + dw + half + 12, y - 2, 'Portfolio sitting', size=6.8, col=CORAL)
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

    def sitting(self):
        top = self.head('Portfolio', 'sitting', 'Thirty days', 'Forty five minutes with a start, an end and one job. Decide the job before you sit down, not after.')
        m = self.m; w = self.w
        y = self.fields(top - 2, [('Date', .30), ('From', .22), ('To', .22), ('Day number', .26)]) - 2
        oh = 104; g = 14; cw = (w - g) / 2
        for k, (lab, hint) in enumerate([('This sitting is for', 'One page of this planner, or one piece'), ('Done when', 'Something I can tick, not a feeling')]):
            x = m + k * (cw + g)
            self.box(x, y - oh, cw, oh, fill=TINT)
            self.label(x + 14, y - 22, lab, col=self.ac if k == 0 else CORAL)
            self.text(x + 14, y - 38, hint, 'FrI', 10.3, SOFT, maxw=cw - 28)
            self.check(x + 14, y - oh + 22, 18); self.hl(x + 42, x + cw - 14, y - oh + 22, col=INK, w=0.9)
        y -= oh + 22
        self.label(m, y, 'Steps, smallest first'); y -= 6
        for k in range(4):
            y -= 29; self.check(m, y); self.hl(m + 22, m + w, y)
        y -= 28
        fh = 46; h = y - self.B - fh - 10
        self.lbox(m, y, cw, h, 'Words and ideas', hint='Lines worth keeping', step=27)
        self.lbox(m + cw + g, y, cw, h, 'Still missing', hint='Files, facts, answers from clients', step=27)
        self.field(m, self.B + 14, 'Next sitting starts with', w * 0.56)
        self.field(m + w * 0.62, self.B + 14, 'Box colored', w * 0.38)
        self.done()

    def stuck(self):
        top = self.head('When I', 'am stuck', 'Thirty days', 'Portfolios stall because showing your work feels like being judged. Fill this in, then do the twenty minute thing.')
        yb = self.note('A portfolio that is live with three pieces wins more work than a perfect one in a folder.')
        self.grid(top, yb, [('Where I stopped', 'The page, the piece, the sentence'), ('What I am telling myself', 'Not good enough, not ready, too old'),
                           ('What a client would say', 'About the same piece of work'), ('What done would look like', 'For this piece, this week'),
                           ('One thing I can do in twenty minutes', 'Then stop'), ('Who could look at it with me', 'A friend, a peer, a past client')])
        self.done()

    # keep ----------------------------------------------------------
    def afterproject(self):
        top = self.head('After every', 'project', 'Keep', 'Ten minutes on the day you deliver. This is how the next case study gets written without digging through old email.')
        y = self.fields(top - 2, [('Project', .56), ('Delivered on', .44)]) - 6
        yb = self.strip('Worth a case study? Yes, no, or ask me in three months')
        save = ['The brief and the first email', 'Early versions and the final files', 'Pictures of the work in use', 'Dates, hours and who was involved',
                'Any figure the client mentioned', 'What I would do differently']
        ask = ['May I show this work', 'May I use your name and logo', 'Two or three sentences about how it went', 'What changed for you since',
               'Who else might need this', 'May I check in again in three months']
        self.twolists(y, yb, ('Save before I forget', save, MUST), ('Ask while it is fresh', ask, TEAL))
        self.done()

    def refresh(self):
        top = self.head('Quarterly', 'refresh', 'Keep', 'An hour every three months. Look at What happened and your last few enquiries before you change anything.')
        y = self.fields(top - 2, [('Date', .30), ('Next refresh', .34), ('Enquiries since then', .36)]) - 4
        sh = 78
        self.twoopts(sh, [('The work shown is', ['Older than I like', 'Fairly current', 'Current']), ('It brings me', ['Wrong work', 'Some right work', 'Right work'])])
        self.grid(y, self.B + sh + 14, [('What clients mentioned', 'Pieces, words, pages'), ('What I do now that is not shown', 'New services, new fields'),
                                       ('One piece to add', 'From After every project'), ('One piece to take down', 'Thank it and let it go'),
                                       ('Words that no longer fit', 'Titles, first lines, prices'), ('Links and forms tested', 'On a phone, start to end')])
        self.done()

    def retire(self):
        top = self.head('Keep, update', 'or retire', 'Keep', 'Go through every piece that is live. A portfolio stays strong by what leaves it as much as by what is added.')
        yb = self.note('Retired work is not wasted. Keep the case study in a folder for the one client it fits.')
        self.table(top, [('Piece of work', .30), ('Live since', .14), ('Still fits', .14), ('Keep', .10), ('Update', .11), ('Retire', .11), ('By', .10)],
                   yb=yb, rh=33, checkcol=[2, 3, 4, 5])
        self.done()

    def build(self):
        self.n = 1; self.cover(); self.howto(); self.contents()
        self.purpose(); self.reader(); self.audit(); self.admire(); self.hiredfor(); self.map30()
        self.inventory(); self.score(); self.shortlist(); self.permission(); self.askwords(); self.gaps(); self.selfproject()
        self.casepage(); self.facts(); self.results(); self.beforeafter(); self.story(); self.headline(); self.pictures(); self.casecheck(); self.casetracker()
        self.testtracker(); self.testwords(); self.shape(); self.mynumbers(); self.kindwords(); self.otherproof()
        self.home(); self.sitemap(); self.homepage(); self.about(); self.hirepage(); self.sketch(); self.pdfversion(); self.golive()
        self.launchlist(); self.sharewords(); self.places(); self.reuse(); self.happened()
        self.thirty(); self.weekplan(); self.sitting(); self.stuck()
        self.afterproject(); self.refresh(); self.retire()
        self.lined()
        self.c.save()
        return self.seen


if __name__ == '__main__':
    out = '/home/claude/book/out/portfolio/'
    os.makedirs(out, exist_ok=True)
    MON = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; SUN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    for size, tag, fn in [(letter, 'US Letter', 'US_Letter'), (A4, 'A4', 'A4')]:
        for days, dn in [(MON, 'Monday_Start'), (SUN, 'Sunday_Start')]:
            path = out + 'Portfolio_Planner_%s_%s.pdf' % (fn, dn)
            toc = F(out + '_toc.pdf', size, tag, days).build()
            seen = F(path, size, tag, days, toc).build()
            print(path, 'pages', seen[-1][2])
            if seen[-1][2] != fp.PAGES: WARN.append('page count %d != %d' % (seen[-1][2], fp.PAGES))
    print('WARNINGS', len(WARN))
    for x in sorted(set(WARN)): print(' ', x)
