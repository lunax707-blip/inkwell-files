# The Repeat Client Planner: for freelancers who start every month from zero
# (know your clients, end projects well, stay in touch, offer more, set up retainers, look after them, review).
# Reuses class R (pricing_planner.py) and through it N, L, M, C, G and P (first90, launch, money, project, goal, focus planner);
# keep all seven files.
# Builds 4 PDFs (US Letter and A4, Monday and Sunday start) into /home/claude/book/out/repeat/. Must print WARNINGS 0.
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import focus_planner as fp
from focus_planner import INK, SOFT, LINE, HAIR, CORAL, TINT, TEAL, MUST, SAGE, NAVY, WHITE, FULL, WARN, sw, letter, A4
import pricing_planner as pp
from pricing_planner import R

fp.NAME = 'The Repeat Client Planner'
fp.PAGES = 52
fp.SEC.clear()
fp.SEC.update({'Start here': CORAL, 'My clients': NAVY, 'Good endings': TEAL, 'Stay in touch': MUST, 'More work': CORAL, 'Retainer': SAGE,
               'Care': TEAL, 'Review': NAVY, 'Routine': MUST, 'Extras': NAVY})
SEC = fp.SEC

# Page names used inside hints and in How to use; each must be a page title (checked by contents() of the parent class).
pp.NAMED[:] = ['Client list', 'Keep, grow, let go', 'Last week of a project', 'Handover note', 'After the project', 'Touch plan', 'Reasons to write',
               'A year of hellos', 'Contact log', 'What I noticed', 'Offer on a page', 'Who could introduce me', 'Winning back a client',
               'Is it retainer work', 'Retainer on a page', 'Price the retainer', 'Retainer month', 'Monthly report', 'When they ask for more',
               'Steady income', 'Biggest client check', 'Quarterly client review', 'Client week', 'Client care hour']
FEES = [250, 400, 500, 600, 750, 800, 1000, 1200, 1500, 1800, 2000, 2500, 3000, 4000, 5000]
TERMS = [('3 months', 3, 100), ('6 months', 6, 100), ('12 months', 12, 100), ('12, less 5%', 12, 95), ('12, less 10%', 12, 90)]
RHOURS = [4, 5, 8, 10, 12, 15, 16, 20, 24, 30, 40, 50, 60]
CAPS = [60, 80, 100, 120, 140, 160]


def fee(f, j):
    n = f * TERMS[j][1] * TERMS[j][2]
    if n % 100: WARN.append('fee table not whole: %d %d' % (f, j))
    return '{:,}'.format(n // 100)


def share(h, cap):
    return '%d%%' % ((h * 200 + cap) // (2 * cap))      # whole percent, halves rounded up


class K(R):
    FIND = [('A project just ended', 'After the project'), ('I never know what to write', 'Reasons to write'),
            ('They went quiet', 'Winning back a client'), ('Should this be a retainer', 'Is it retainer work'),
            ('They keep asking for more', 'When they ask for more'), ('Too much from one client', 'Biggest client check')]

    def __init__(self, *a, **k):
        R.__init__(self, *a, **k)
        self.c.setTitle(fp.NAME + ' for Freelancers (' + self.tag + ')')
        self.c.setSubject('Undated planner for freelancers: end projects well, stay in touch with clients, offer more work and set up retainers. For personal use.')

    # start here ----------------------------------------------------
    def cover(self):
        c = self.c; m = self.m; W, H = self.W, self.H
        c.setFillColor(TINT); c.rect(0, 0, W, H, stroke=0, fill=1)
        c.setFillColor(NAVY); c.rect(0, H - 16, W, 16, stroke=0, fill=1)
        self.caps(m, H - 62, 'Inkwell and Co', col=INK, size=6.8)
        self.caps(W - m, H - 62, 'Undated, start on any day', right=True, col=INK, size=6.8)
        c.setFillColor(INK); c.setFont('Fr', 78)
        c.drawString(m - 4, H - 232, 'The Repeat'); c.drawString(m - 4, H - 312, 'Client')
        c.setFillColor(CORAL); c.setFont('FrI', 78); c.drawString(m - 4, H - 392, 'Planner.')
        if sw('The Repeat', 'Fr', 78) > self.w: WARN.append('cover title too wide ' + self.tag)
        self.text(m, H - 434, 'For freelancers. Keep good clients close, one page at a time.', 'FrI', 18.4, TEAL, maxw=self.w)
        self.hl(m, W - m, H - 462, col=INK, w=1.3)
        x = m
        for i, t in enumerate(['End well.', 'Stay in touch.', 'Offer more.']):
            self.sq(x, H - 496, 9, [CORAL, MUST, TEAL][i]); x += 17
            x += self.text(x, H - 497, t, 'FrM', 15.5, INK) + 24
        secs = [('My clients', 'Client list, repeat share, keep, grow, let go', NAVY), ('Good endings', 'Handover, closing call, six dates after', TEAL),
                ('Stay in touch', 'Touch plan, reasons to write, a year of hellos', MUST), ('More work', 'Offers, referrals, winning back a client', CORAL),
                ('Retainer', 'Kinds, price, terms, first month, monthly log', SAGE), ('Care', 'Reports, check in calls, fee rises, clean endings', TEAL),
                ('Review', 'Steady income, biggest client, quarterly review', NAVY), ('Routine', 'Client week, care hour, thirty hellos', MUST)]
        y = H - 546; colw = self.w / 2
        for i, (a, b, col) in enumerate(secs):
            x = m + (i % 2) * colw; yy = y - (i // 2) * 44
            self.sq(x, yy - 1, 8, col)
            self.text(x + 18, yy - 1, a, 'FrM', 13.5, INK)
            self.text(x + 18, yy - 16, b, 'In', 8.9, SOFT, maxw=colw - 24)
        self.text(m, 62, '%d pages. %s, %s start. Print the pages you need, as many times as you like.' % (fp.PAGES, self.tag, FULL[self.days[0]]), 'In', 9.2, SOFT)
        self.text(m, 47, 'Copyright 2027 Inkwell and Co. For personal use. Please do not resell or share the file.', 'In', 9.2, SOFT)
        self.done()

    def howto(self):
        top = self.head('How to use', 'this planner', 'Start here', toc=False); m = self.m; w = self.w
        y = top - 12
        y = self.para(m, y, w, 'Finding a new client takes weeks. A client who already knows your work can say yes in one email. '
                      'This planner gives the clients you have a place, a date and a next step.',
                      'Fr', 13.4, 20, INK)
        y -= 16
        steps = [('Know who to keep', 'Client list and Keep, grow, let go show which clients deserve most of your care.'),
                 ('End every project well', 'Last week of a project, Handover note and After the project turn an ending into a beginning.'),
                 ('Stay in touch on purpose', 'Touch plan, Reasons to write and Contact log put a date and a reason on every hello.'),
                 ('Offer the next thing', 'What I noticed and Offer on a page carry an idea from a passing thought to a plain offer.'),
                 ('Make it steady', 'Is it retainer work, Retainer on a page and Price the retainer set up monthly work that is fair to both sides.')]
        for i, (t, b) in enumerate(steps):
            self.text(m, y - 8, '%d' % (i + 1), 'FrI', 32, self.ac)
            self.text(m + 40, y, t, 'FrM', 14.5, INK)
            y = self.para(m + 40, y - 18, w - 40, b, 'In', 10.8, 15.5, SOFT) - 15 - (self.H - 792) / 8
        g = 14; cw = (w - g) / 2; bh = 104
        rh_ = [('When a project ends', 'Six short pages', 'The Good endings section.'), ('Every week', 'One hour', 'Client care hour, Client week.'),
               ('Every quarter', 'One review', 'Quarterly client review.')]
        yt = y + 2 - (self.H - 792) / 8; g3 = 12; bw = (w - 2 * g3) / 3; rhh = yt - (self.B + bh + 14) - 24
        self.label(m, yt - 4, 'A rhythm that fits beside client work', col=INK)
        for i, (t1, t2, t3) in enumerate(rh_):
            x = m + i * (bw + g3); self.box(x, yt - 18 - rhh, bw, rhh)
            self.caps(x + 12, yt - 18 - 20, t1, size=6.8, col=INK, maxw=bw - 20)
            self.text(x + 12, yt - 18 - rhh / 2 - 8, t2, 'FrI', 15.5, self.ac, maxw=bw - 20)
            self.text(x + 12, yt - 18 - rhh + 13, t3, 'In', 9.2, SOFT, maxw=bw - 20)
        if rhh < 70: WARN.append('howto rhythm too short %s %.0f' % (self.tag, rhh))
        for i, (lab, txt) in enumerate([('Printing', 'Print at 100 percent or choose "fit to page". The margins leave room for a hole punch. '
                                         'The pages also work in any tablet app that lets you write on a PDF.'),
                                        ('Good to know', 'This planner organizes how you look after clients. It cannot promise repeat work or income, '
                                         'and it is not legal or tax advice. Check the rules where you live.')]):
            x = m + i * (cw + g); self.box(x, self.B, cw, bh, fill=TINT, col=TINT)
            self.label(x + 14, self.B + bh - 22, lab)
            yy = self.para(x + 14, self.B + bh - 40, cw - 28, txt, 'In', 9.8, 14, INK)
            if yy < self.B + 2: WARN.append('howto box overflow ' + self.tag)
        self.done()

    def words(self, y, ph, text):
        """Tinted box with a sentence to borrow. Returns the y under the box."""
        m = self.m; w = self.w
        self.box(m, y - ph, w, ph, fill=TINT, col=TINT)
        self.label(m + 14, y - 22, 'Words you can borrow', col=INK)
        yy = self.para(m + 14, y - 42, w - 28, text, 'FrI', 11.6, 17, INK)
        if yy < y - ph + 4: WARN.append('words overflow p%d %s' % (self.n, self.tag))
        return y - ph

    # my clients ----------------------------------------------------
    def k_stand(self):
        top = self.head('Where I', 'stand today', 'My clients', 'Tick only what is true today. Nothing here is a verdict. It shows where the next pages will help you most.')
        yb = self.strip('The client I would most like to work with again')
        a = ['I know which clients came back', 'I know my share of repeat work', 'My client details are in one place',
             'I know my three best clients', 'I know who has not heard from me', 'I have at least one monthly client']
        b = ['I end projects with a handover', 'I ask for feedback every time', 'I suggest a next step', 'I write again within a month',
             'I ask for introductions', 'I thank people who send me work']
        self.twolists(top - 4, yb, ('My clients today', a, NAVY), ('After a project', b, CORAL))
        self.done()

    def k_list(self):
        top = self.head('Client', 'list', 'My clients', 'Everyone you worked for in the last two years belongs here, also the small jobs. '
                        'Tick the last column if you would gladly work with them again.')
        yb = self.note('A short list is a fine start. The next pages work with five names as well as with fifty.')
        self.table(top, [('Client', .23), ('Work I did', .24), ('Last project ended', .21), ('Paid, last 12 months', .22), ('Again', .10)],
                   yb=yb, rh=30, checkcol=4)
        self.done()

    def k_numbers(self):
        top = self.head('Repeat work,', 'in numbers', 'My clients', 'Ten minutes with Client list and your invoices. '
                        'These figures are your starting line, and you will work them out again in a year.')
        sh = 62
        self.lettered(top, self.B + sh + 16, [
            ('A', 'Income in the last twelve months', 'All clients, before costs and tax', False),
            ('B', 'Of that, from clients who came back', 'A second project or more, or a monthly fee', False),
            ('C', 'Share of repeat work, in percent', 'B divided by A, times 100', True),
            ('D', 'Clients I worked for in that time', 'Count them on Client list', False),
            ('E', 'Of those, clients who came back', 'Two projects or more, or ongoing work', False),
            ('F', 'Share of clients who came back, in percent', 'E divided by D, times 100', True),
            ('G', 'Income from my biggest client', 'In the same twelve months', False)])
        self.stats(self.B + sh, ['Repeat share I aim for', 'Worked out on', 'Work it out again on'], h=sh)
        self.done()

    def k_sort(self):
        top = self.head('Keep, grow,', 'let go', 'My clients', 'Give each client 0, 1 or 2 in the three middle columns and add them up. '
                        'Five or six is group A, three or four is group B, two or less is group C.')
        yb = self.note('Your care goes to group A first. Group C may be a client to let go, kindly.')
        self.table(top, [('Client', .27), ('Pays well', .13), ('Easy to work with', .20), ('Has more work', .17), ('Total', .10), ('Group', .13)],
                   yb=yb, rh=30)
        self.done()

    def k_client(self):
        top = self.head('One client', 'on a page', 'My clients', 'One page for each client in group A. Read it before every call and every offer. It is your memory, so that they never have to repeat themselves.')
        y = self.fields(top - 2, [('Client', .40), ('Since', .25), ('Group', .35)])
        y = self.fields(y - 2, [('Contact', .5), ('Best way to reach them', .5)]) - 4
        yb = self.strip('What I will suggest next, and when')
        self.grid(y, yb, [('What they do', 'Their business, in two lines'), ('What I did for them', 'Projects, dates, results'),
                          ('How they like to work', 'Calls or email, fast or slow, who decides'), ('What matters to them', 'Goals this year, worries'),
                          ('Good to remember', 'Names, dates, small things they told me'), ('What they may need next', 'From what I saw and heard')])
        self.done()

    def k_next(self):
        top = self.head('What they', 'may need next', 'My clients', 'Go through Client list and ask of each name: what follows naturally from the last project? One idea for each client is plenty.')
        yb = self.note('The best next project solves a problem you saw while doing the last one.')
        self.table(top, [('Client', .20), ('Last project', .21), ('What could follow', .26), ('Good time for it', .18), ('Raise it on', .15)], yb=yb, rh=34)
        self.done()

    # good endings --------------------------------------------------
    def k_lastweek(self):
        top = self.head('Last week', 'of a project', 'Good endings', 'The way a project ends is what the client remembers. One pass through this page before you call it done.')
        Lg = [('The work', ['Everything in the scope is delivered', 'Files are named and easy to find', 'Open points are listed, not hidden']),
              ('The money', ['Final invoice sent', 'Extra work agreed and billed', 'Payment date in my calendar'])]
        Rg = [('The client', ['Handover note written', 'Closing call booked', 'Feedback asked for']),
              ('What follows', ['One next step suggested', 'Next contact date set', 'Row updated in Client list'])]
        self.tickpage(top - 4, Lg, Rg, 'Still open', 'Closed on')
        self.done()

    def k_handover(self):
        top = self.head('Handover', 'note', 'Good endings', 'One page the client keeps. Make notes here, then type it up and send it with the final files. '
                        'It is the last thing they see from this project.')
        self.numrows(top, self.B, [('What you have', 'Everything delivered, item by item'), ('Where it is', 'Files, links, logins handed back'),
                                   ('How to use it', 'The three things to know'), ('What to watch', 'Dates, renewals, things that age'),
                                   ('What I would do next', 'One or two ideas, with no pressure'), ('How to reach me', 'And how fast I answer')])
        self.done()

    def k_closing(self):
        top = self.head('The closing', 'call', 'Good endings', 'Twenty minutes after delivery. Ask, listen and write. This call is for their view of the project, not for selling.')
        y = self.fields(top - 2, [('Client', .40), ('Project', .35), ('Date', .25)]) - 4
        yb = self.strip('Next contact, and the reason')
        self.grid(y, yb, [('What went well', 'In their words'), ('What was hard', 'For them, and for me'),
                          ('What the work changed', 'A number, a reaction, a saved hour'), ('What is coming up for them', 'Plans, launches, busy months'),
                          ('Where I could help again', 'Say it once, plainly'), ('Words I may quote', 'What they said, and where I may use it')])
        self.done()

    def k_endwords(self):
        top = self.head('Words for', 'a good ending', 'Good endings', 'Borrow these and change the parts in brackets. Short and plain is enough. The client should be able to answer in two lines.')
        self.scriptpage(top, [('Booking the closing call', 'Before we close the project I would like twenty minutes with you: what worked, what did not, and what is coming up on your side. Does [day] suit you?'),
                              ('Asking for feedback', 'Two questions, and short answers are fine: what was most useful about working together, and what should I do differently next time?'),
                              ('Asking for a few lines to share', 'Would you put into two or three sentences what the project changed for you? I would like to show it to future clients, with your name if you agree.'),
                              ('Suggesting a next step', 'While working on [project] I noticed [what I saw]. If it helps, I could [next step] in [month]. There is no rush. I wanted you to know the option is there.'),
                              ('Saying thank you', 'Thank you for your trust and for the clear feedback along the way. I enjoyed this project and would be glad to work with you again.')])
        self.done()

    def k_three(self):
        top = self.head('Three', 'next steps', 'Good endings', 'Before the closing call, write down three things this client could use next, from a small fix to a larger project. '
                        'Mention one. Keep the others for later.')
        y = self.fields(top - 2, [('Client', .40), ('Project just finished', .60)]) - 4
        yb = self.strip('The one I will mention, and when')
        self.table(y, [('', .22), ('Small', .26), ('Middle', .26), ('Large', .26)], rows=5, rh=(y - 22 - yb) / 5,
                   first=['What it is', 'Why it helps them', 'Good time for it', 'Hours for me', 'Price from'])
        self.done()

    def k_after(self):
        top = self.head('After', 'the project', 'Good endings', 'It is easier to come back to someone you have heard from. Put these six dates in your calendar on the day you deliver.')
        y = self.fields(top - 2, [('Client', .40), ('Project ended on', .60)]) - 6
        self.timeline(y, self.B, [('Day of delivery', 'Files, handover note, final invoice, thank you'), ('Day 7', 'Is everything working? One short question'),
                                  ('Day 30', 'How is it going? Ask for a result I may quote'), ('Day 90', 'Something useful for them, with no offer attached'),
                                  ('Six months', 'What has changed? One idea for a next step'), ('One year', 'A hello on the date we finished')])
        self.done()

    # stay in touch -------------------------------------------------
    def k_touch(self):
        top = self.head('Touch', 'plan', 'Stay in touch', 'Every client from Client list you would work with again gets a row. Decide once how often each one hears from you, then only follow the dates.')
        yb = self.note('A rule of thumb: group A every month or two, group B every quarter, group C twice a year.')
        self.table(top, [('Client', .22), ('Group', .09), ('How often', .14), ('Last contact', .15), ('Next contact', .15), ('Reason to write', .25)], yb=yb, rh=30)
        self.done()

    def k_reasons(self):
        top = self.head('Reasons', 'to write', 'Stay in touch', 'A hello needs a reason, or it reads like asking for work. Tick the reasons you could use this quarter and add your own.')
        yb = self.strip('The reason I will use this week, and for whom')
        a = ['An article that fits their work', 'A tool or a shortcut I found', 'An introduction to someone', 'A date they should not miss',
             'A small fix I noticed', 'News from their field']
        b = ['A result from our last project', 'An idea for their next season', 'A new service of mine', 'Free time in my calendar',
             'A change to how I work', 'A thank you, for no reason']
        self.twolists(top - 4, yb, ('Useful to them', a, MUST), ('About our work', b, TEAL))
        self.done()

    def k_touchwords(self):
        top = self.head('Words for', 'staying in touch', 'Stay in touch', 'Three or four sentences are plenty. Write the way you talk to them, and ask for nothing in the first note.')
        self.scriptpage(top, [('Sending something useful', 'I saw this and thought of your [project or plan]. The part about [detail] could be worth five minutes. No reply needed.'),
                              ('Checking on the work', 'It has been [time] since we finished [project]. How is it holding up? If something needs a small adjustment, tell me.'),
                              ('Sharing a result', 'A short note: since we finished [project], [result]. I thought you would like to know. Thank you again for the good work together.'),
                              ('Telling them I have time', 'From [month] I have room for one more project. If something is coming up on your side, this would be a good moment to talk about it.'),
                              ('A hello after a long time', 'It has been a while. I hope things are going well with [their project or team]. What are you working on this year?')])
        self.done()

    def k_year(self):
        top = self.head('A year', 'of hellos', 'Stay in touch', 'One box for each month. Write in who hears from you, and why. Spread your clients over the year so that nobody waits longer than you planned.')
        yb = self.note('Two or three names a month are enough. A short note sent beats a long one planned.')
        self.mgrid(top, yb)
        self.done()

    def k_log(self):
        top = self.head('Contact', 'log', 'Stay in touch', 'A row for every note, call or coffee. Write it down the same day. In six months you will not remember who answered what.')
        yb = self.note('After each row, move the date in Touch plan.')
        self.table(top, [('Date', .12), ('Client', .20), ('What I sent or said', .30), ('Their answer', .22), ('Next on', .16)], yb=yb, rh=30)
        self.done()

    def k_dates(self):
        top = self.head('Dates', 'worth knowing', 'Stay in touch', 'Every client has a calendar of their own. Ask about it once, in the closing call or in passing, and note it here.')
        yb = self.note('Write before their busy months, not during them.')
        self.table(top, [('Client', .22), ('Busy months', .17), ('Quiet months', .17), ('Budget year starts', .21), ('Launches and events', .23)], yb=yb, rh=34)
        self.done()

    # more work -----------------------------------------------------
    def k_noticed(self):
        top = self.head('What I', 'noticed', 'More work', 'While you work for a client you see things they do not: a gap, a slow step, something out of date. Write it down while you are still inside the project.')
        yb = self.note('You are not selling. You are telling them what you saw. They decide.')
        self.table(top, [('Client', .20), ('What I saw or heard', .30), ('What it could become', .27), ('Raise it on', .13), ('Done', .10)],
                   yb=yb, rh=34, checkcol=4)
        self.done()

    def k_offer(self):
        top = self.head('Offer', 'on a page', 'More work', 'Take one line from What I noticed and think it through before you bring it up. An offer to a client you know can be short, but it must be clear.')
        y = self.fields(top - 2, [('Client', .40), ('Offer', .60)]) - 4
        yb = self.strip('How I will bring it up, and on which day')
        self.grid(y, yb, [('What I noticed', 'The problem, in their words if I can'), ('What I would do', 'Included, and what is not'),
                          ('What it changes for them', 'Time, money, fewer worries'), ('Size and price', 'Hours, dates, one figure'),
                          ('Why now', 'A date, a season, a cost of waiting'), ('If they say not now', 'When I will ask again')])
        self.done()

    def k_offerwords(self):
        top = self.head('Words for', 'offering more', 'More work', 'Say what you saw, what you would do and what it costs. Then stop and let them think. A no to an idea is not a no to you.')
        self.scriptpage(top, [('Raising an idea', 'May I suggest something? While working on [project] I saw that [problem]. I could [solution]. It would take about [time] and cost [figure].'),
                              ('When they ask for a small favor', 'Happy to help. That is outside what we agreed, so I would bill it as [hours or price]. Shall I go ahead?'),
                              ('Offering a regular arrangement', 'We have now done [number] projects together. A fixed monthly arrangement could save us both the quoting each time. May I send you an idea on one page?'),
                              ('When they say not now', 'Understood. I will keep the idea on file and ask again in [month], unless you tell me it is off the table.'),
                              ('After a yes', 'Thank you. I will send the scope and the price in writing today, and we can start on [date].')])
        self.done()

    def k_who(self):
        top = self.head('Who could', 'introduce me', 'More work', 'Clients, former colleagues, other freelancers, suppliers. List people who have seen your work, because they can describe it.')
        yb = self.note('Ask for one name, not for "anyone you know". One name is easy to give.')
        self.table(top, [('Person', .20), ('How we know each other', .27), ('Whom they may know', .23), ('Asked on', .13), ('What came of it', .17)], yb=yb, rh=34)
        self.done()

    def k_refwords(self):
        top = self.head('Words for', 'introductions', 'More work', 'Ask when a client has just told you they are happy, never in the same message as an invoice. And always report back how it went.')
        self.scriptpage(top, [('Asking a happy client', 'I am glad the project worked out. If you know someone who needs [kind of work], I would be grateful for an introduction. One name is plenty.'),
                              ('Making it easy for them', 'If it helps, here are two lines you can forward: [name] does [work] for [kind of client]. We worked together on [project].'),
                              ('Thanking for an introduction', 'Thank you for putting me in touch with [name]. We have a call on [day]. I will let you know how it goes.'),
                              ('When it became a project', 'A short note to say that [name] and I start working together next month. That would not have happened without you. Thank you.'),
                              ('Passing work to someone else', 'This is outside what I do, but [name] is very good at it. Shall I introduce you?')])
        self.done()

    def k_reflog(self):
        top = self.head('Introduction', 'log', 'More work', 'Who sent whom, and what came of it. Tick when you have said thank you, and again when you have told them how it ended.')
        yb = self.note('Telling people how it ended is the part most of us forget.')
        self.table(top, [('Who sent them', .20), ('New contact', .20), ('Date', .11), ('What came of it', .24), ('Thanked', .11), ('Told result', .14)],
                   yb=yb, rh=32, checkcol=[4, 5])
        self.done()

    def k_winback(self):
        top = self.head('Winning back', 'a client', 'More work', 'A client who stopped writing has usually not decided against you. Life got busy. One honest note with a reason to write is enough to find out.')
        y = self.fields(top - 2, [('Client', .40), ('We last worked together on', .60)]) - 4
        yb = self.strip('Sent on, and the day I will write once more')
        ph = 184
        self.grid(y, yb + ph + 14, [('Why it went quiet', 'What I know, and what I only guess'), ('What has changed since', 'On their side, and on mine')])
        self.tries(yb + ph, ph, 'Three tries at a first message')
        self.done()

    # retainer ------------------------------------------------------
    def k_isit(self):
        top = self.head('Is it', 'retainer work', 'Retainer', 'Give each line 0, 1 or 2. Ten or more: suggest a retainer. Six to nine: try it for three months. Five or less: stay with projects for now.')
        yb = self.strip('My decision, and what I will suggest')
        self.table(top, [('Question', .56), ('0, 1 or 2', .14), ('Note', .30)], rows=7, rh=(top - 22 - yb) / 8, total='Total out of 14',
                   first=['The work comes back every month', 'I can describe it in one paragraph', 'The client has a budget for it each month',
                          'One person there decides', 'I have room for it in every month', 'We have worked together before',
                          'Either side could end it without harm'])
        self.done()

    def k_kinds(self):
        top = self.head('Three kinds', 'of retainer', 'Retainer', 'A retainer is a fixed fee for a month of reserved time or agreed work. Which kind fits depends on how well the work can be described ahead.')
        yb = self.strip('The kind I will offer first, and to whom')
        self.table(top, [('Kind', .24), ('Fits when', .23), ('The risk for me', .25), ('I would use it for', .28)], rows=4, rh=(top - 22 - yb) / 4,
                   first=[['Hours each month', 'The tasks change'], ['Set work each month', 'The tasks repeat'], ['Advice on call', 'They need me near'],
                          ['A mix of these', 'Set work plus hours']])
        self.done()

    def k_onpage(self):
        top = self.head('Retainer', 'on a page', 'Retainer', 'Write it so that both sides could read it in two minutes and agree on what it says. This page is your draft, not a contract.')
        y = self.fields(top - 2, [('Client', .40), ('Starts on', .30), ('Monthly fee', .30)]) - 4
        yb = self.strip('How either side can end it, and with how much notice')
        self.grid(y, yb, [('Included each month', 'Hours or tasks, item by item'), ('Not included', 'And what it costs when asked for'),
                          ('How we work', 'Requests, one contact, a monthly call'), ('How fast I answer', 'In working days, not hours'),
                          ('Unused time', 'Carried over, for how long, or gone'), ('Review', 'When we look at scope and fee again')])
        self.done()

    def k_price(self):
        top = self.head('Price', 'the retainer', 'Retainer', 'A retainer sells reserved time, and reserved time has a price. Work it out here before you name a monthly figure.')
        y = self.fields(top - 2, [('Client', .40), ('Work', .60)]) - 6
        sh = 62
        self.lettered(y, self.B + sh + 16, [
            ('A', 'Hours the work takes in a month', 'Count calls, email and admin too', False),
            ('B', 'My rate for this work', 'Never under my lowest workable rate', False),
            ('C', 'Price of my time', 'A times B', True),
            ('D', 'Buffer for busy months', 'Ten to twenty percent of C', False),
            ('E', 'Costs I pass on each month', 'Tools, stock, helpers', False),
            ('F', 'The monthly fee', 'C plus D plus E', True),
            ('G', 'What one planned hour brings in', 'F divided by A', True)])
        self.stats(self.B + sh, ['The fee I will quote', 'Hours I hold free', 'Review the fee on'], h=sh)
        self.done()

    def k_retwords(self):
        top = self.head('Words for', 'a retainer', 'Retainer', 'Suggest it when the pattern is already there: the same kind of work, month after month. Then name the fee plainly.')
        self.scriptpage(top, [('Suggesting it', 'Over the last [months] you have needed [kind of work] almost every month. I could reserve [hours] a month for you at a fixed fee, so that you never wait for a quote.'),
                              ('Naming the fee', 'The fee would be [figure] a month for [what is included]. Anything beyond that I would quote separately, before I start.'),
                              ('Offering a trial', 'We could try it for three months and then decide together whether to go on, change it or stop.'),
                              ('When they ask about unused hours', 'Unused hours [carry over for one month or do not carry over]. I hold the time free for you either way, and that is what the fee covers.'),
                              ('When the work outgrows it', 'In the last two months the work went over the agreed hours. I suggest we raise the retainer to [hours] for [figure], from [date].')])
        self.done()

    def k_terms(self):
        top = self.head('Retainer', 'terms', 'Retainer', 'Tick what your agreement says. This page is a memory aid and not legal advice. Rules differ by country, so check the ones where you live.')
        yb = self.strip('Terms I will not start without')
        money = ['The monthly fee', 'Invoice date, and days to pay', 'Paid ahead or after the month', 'What happens when payment is late', 'Price of extra hours',
                 'When the fee is reviewed']
        work = ['What is included each month', 'What happens to unused time', 'How requests reach me', 'How fast I answer',
                'Notice to end it, for both sides', 'Who owns the work, and from when']
        self.twolists(top - 4, yb, ('Money', money, CORAL), ('Work', work, TEAL))
        self.done()

    def k_first(self):
        top = self.head('The first', 'month', 'Retainer', 'The first month sets the habits for all the others. Show early that the fee buys attention, and report before anyone has to ask.')
        y = self.fields(top - 2, [('Client', .40), ('Retainer starts on', .60)]) - 6
        self.timeline(y, self.B, [('Before day one', 'Agreement signed, first invoice sent, access in hand'), ('Week one', 'A kickoff call: what matters most this month'),
                                  ('Week two', 'First work delivered, small and visible'), ('Week three', 'A short note: time used, what comes next'),
                                  ('End of the month', 'Report sent, plan for next month agreed'), ('After three months', 'A review together: keep, change or stop')])
        self.done()

    def k_month(self):
        top = self.head('Retainer', 'month', 'Retainer', 'One page for each client and month. Log the work on the day you do it. Tick Extra for anything outside the agreement.')
        y = self.fields(top - 2, [('Client', .40), ('Month', .30), ('Hours agreed', .30)]) - 4
        sh = 62; yb = self.B + sh + 16
        self.table(y, [('Date', .12), ('What I did', .47), ('Hours', .12), ('Asked by', .17), ('Extra', .12)], yb=yb, rh=28, checkcol=4, total='This month')
        self.stats(self.B + sh, ['Hours used', 'Hours left, or over', 'Extra to bill'], h=sh)
        self.done()

    # care ----------------------------------------------------------
    def k_report(self):
        top = self.head('Monthly', 'report', 'Care', 'Five short parts, sent in the last days of each month. Fill it in from Retainer month. '
                        'A client who sees what the fee bought has less reason to question it.')
        self.numrows(top, self.B, [('Done this month', 'The work, in plain words'), ('What it brought', 'A number, a saved hour, a problem gone'),
                                   ('Time used', 'Agreed, used, left or over'), ('Next month', 'What I plan, in order'),
                                   ('I need from you', 'Answers, files, decisions, and by when')])
        self.done()

    def k_checkin(self):
        top = self.head('Check in', 'call', 'Care', 'Once a month or once a quarter, half an hour. Small irritations said early stay small. Send what you agreed in writing the same day.')
        y = self.fields(top - 2, [('Client', .40), ('Date', .25), ('With', .35)]) - 4
        yb = self.strip('What I will change, starting this month')
        self.grid(y, yb, [('What is working', 'Keep doing it'), ('What is not', 'Say it early, while it is small'),
                          ('What is coming up for them', 'Plans that change the work'), ('What we agreed', 'To send back in writing today')])
        self.done()

    def k_more(self):
        top = self.head('When they', 'ask for more', 'Care', 'Requests grow quietly on a retainer. Decide ahead what is inside and what is extra, and write the sentence you will use.')
        yb = self.note('Say yes to the work and be clear about the fee, both in the same sentence.')
        self.table(top, [('They ask for', .30), ('Inside or extra', .16), ('What I say', .36), ('Billed as', .18)], rows=8, rh=(top - 22 - yb) / 8,
                   first=['A task that is not on the list', 'A faster answer than agreed', 'Work for another team', 'A large one off project',
                          'Calls outside my hours'])
        self.done()

    def k_raise(self):
        top = self.head('Raising', 'a retainer fee', 'Care', 'Give notice in writing and in good time, as your agreement says. Plan it here, one client at a time.')
        y = self.table(top, [('Client', .26), ('Fee now', .14), ('New fee', .14), ('From', .12), ('Told on', .12), ('Their answer', .22)], rows=6, rh=30)
        y = self.words(y - 14, 80, 'From [date] the monthly fee for [what is included] will be [new fee]. Everything else stays as it is. '
                       'Thank you for the work we do together.')
        self.grid(y - 14, self.B, [('Why now', 'More work, more skill, higher costs, a year gone'), ('If they say no', 'What I take out, and where I stop')])
        self.done()

    def k_ends(self):
        top = self.head('When a', 'retainer ends', 'Care', 'Every retainer ends one day, and that is normal. A clean ending keeps the door open for projects, introductions and a later return.')
        yb = self.strip('What I will do with the time that is now free')
        wr = ['The last day of the retainer', 'Work I will still finish', 'The last invoice, and its date', 'Files and logins handed back',
              'What happens to open requests', 'Whether I may show the work']
        lw = ['Handover note sent', 'Thank you said, and meant', 'Feedback asked for', 'A few lines I may quote', 'Next contact date set',
              'Row updated in Client list']
        self.twolists(top - 4, yb, ('Put in writing', wr, TEAL), ('Leave well', lw, CORAL))
        self.done()

    # review --------------------------------------------------------
    def k_steady(self):
        top = self.head('Steady', 'income', 'Review', 'One row a month. Share steady is monthly fees plus repeat projects, divided by the total, times 100. '
                        'Twelve rows show a direction that no single month can.')
        yb = self.note('A low share is not a failure. It tells you where the next hour of client care should go.')
        self.table(top, [('Month', .16), ('Monthly fees', .17), ('Repeat projects', .18), ('New clients', .16), ('Total', .15), ('Share steady', .18)], rows=12,
                   rh=(top - 22 - yb) / 13, total='Twelve months')
        self.done()

    def k_biggest(self):
        top = self.head('Biggest', 'client check', 'Review', 'List your clients from largest to smallest. Share of total is their income divided by all income, times 100. '
                        'One client above a third is a risk that deserves a plan.')
        yb = self.strip('If my biggest client stopped tomorrow, I would')
        self.table(top, [('Client', .36), ('Income, last 12 months', .26), ('Share of total', .19), ('Over a third', .19)], yb=yb, rh=30, checkcol=3,
                   total='All clients')
        self.done()

    def k_review(self):
        top = self.head('Quarterly', 'client review', 'Review', 'An hour every three months. Have Client list, Touch plan and Steady income beside you before you decide anything.')
        y = self.fields(top - 2, [('Date', .28), ('Next review', .34), ('Share of repeat work', .38)]) - 4
        sh = 78
        self.twoopts(sh, [('Repeat work is', ['Growing', 'Holding', 'Shrinking']), ('My clients are', ['Too few', 'About right', 'Too many'])])
        self.grid(y, self.B + sh + 14, [('Who came back', 'And what brought them'), ('Who went quiet', 'Write to them, or let go'),
                                       ('Best client this quarter', 'What made it good'), ('Hardest client this quarter', 'What I will change'),
                                       ('One client to grow', 'The next step I will offer'), ('One client to let go', 'Or to move to a higher price')])
        self.done()

    def k_letgo(self):
        top = self.head('Letting', 'a client go', 'Review', 'Some clients cost more than they bring: in time, in nerves, or in work you no longer want. Ending it kindly makes room for a better fit.')
        y = self.fields(top - 2, [('Client', .40), ('Last day', .60)]) - 6
        y = self.words(y, 80, 'After [date] I will not be able to take on further work for [company]. I will finish [open work] and hand over everything you need. '
                       'Thank you for the time we worked together.')
        self.grid(y - 14, self.B, [('Why it is time', 'Facts first, then feelings'), ('What I will finish first', 'And what I hand over'),
                                   ('Who could take over', 'A name I trust, if there is one'), ('What I learned', 'For the next client like this one')])
        self.done()

    def k_learned(self):
        top = self.head('What I', 'have learned', 'Review', 'Once a quarter, after the client review. Short answers. Read the last one before your next closing call.')
        self.numrows(top, self.B, [('Endings', 'What made clients glad at the end'), ('Contact', 'The notes that got an answer'),
                                   ('Offers', 'What clients said yes to, and why'), ('Retainers', 'What works, and what I would set up differently'),
                                   ('Next', 'One change to how I look after clients')])
        self.done()

    # routine -------------------------------------------------------
    def k_week(self):
        top = self.head('Client', 'week', 'Routine'); m = self.m; w = self.w
        y = self.fields(top - 2, [('Week of', .34), ('Projects ending', .32), ('Hellos due', .34)]) - 2
        ph = 112
        self.box(m, y - ph, w, ph, fill=TINT)
        self.label(m + 14, y - 20, 'Three clients who should hear from me this week', maxw=w - 28)
        for k in range(3):
            yy = y - 46 - k * 26
            self.text(m + 14, yy - 4, '%d' % (k + 1), 'FrI', 19, self.ac); self.hl(m + 36, m + w - 14, yy - 4, col=INK)
        y -= ph + 12
        dw = 92; half = (w - dw) / 2
        self.caps(m + dw, y - 2, 'Client work today', size=6.8, col=INK); self.caps(m + dw + half + 12, y - 2, 'Get in touch with', size=6.8, col=CORAL)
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

    def k_hour(self):
        top = self.head('Client care', 'hour', 'Routine', 'One hour a week keeps good clients close. Same day, same time, door closed.')
        yb = self.strip('My client care hour is on, at')
        wk = ['Look at Touch plan for dates due', 'Send the hellos that are due', 'Answer every open client question', 'Add a line to What I noticed',
              'Update Contact log', 'Thank someone']
        mo = ['Send each Monthly report', 'Fill in a row of Steady income', 'Plan next month in A year of hellos', 'Check who has gone quiet',
              'Read my page on one group A client', 'Ask one person for an introduction']
        self.twolists(top - 4, yb, ('Every week', wk, MUST), ('Once a month', mo, TEAL))
        self.done()

    def k_thirty(self):
        top = self.head('Thirty', 'hellos', 'Routine', 'One box for each note you send to a past or current client with no invoice attached. '
                        'Write the name inside, and color the box when they answer.')
        y = self.fields(top - 2, [('Started on', .30), ('Box 15 reached on', .35), ('Box 30 reached on', .35)]) - 6
        yb = self.note('A hello counts, whatever the answer. A tinted box is a moment to look at who wrote back.')
        bh = self.boxes(y, yb, 30, 5, tint=(15, 30), g=8, big=16)
        if bh < 50: WARN.append('thirty boxes short %s %.0f' % (self.tag, bh))
        self.done()

    # extras --------------------------------------------------------
    def k_added(self):
        top = self.head('A retainer,', 'added up', 'Extras', 'What a monthly fee comes to over three, six and twelve months, and what a year comes to with five or ten percent off. '
                        'The figures work in any currency.')
        yb = self.note('Money off for a year agreed ahead is a trade: they pay less, you can plan.')
        self.lookup(top, yb, 'Monthly fee', [t[0] for t in TERMS], FEES, fee, lambda f: '{:,}'.format(f))
        self.done()

    def k_share(self):
        top = self.head('Share of', 'my month', 'Extras', 'How much of your month one retainer takes. Retainer hours down the side, your paid hours in a month along the top. '
                        'Rounded to whole percent.')
        yb = self.note('When all retainers together pass two thirds of your month, little room is left for anything new.')
        self.lookup(top, yb, 'Hours', ['%d' % c for c in CAPS], RHOURS, lambda h, j: share(h, CAPS[j]), lambda h: '%d' % h)
        self.done()

    def build(self):
        self.n = 1; self.cover(); self.howto(); self.contents()
        self.k_stand(); self.k_list(); self.k_numbers(); self.k_sort(); self.k_client(); self.k_next()
        self.k_lastweek(); self.k_handover(); self.k_closing(); self.k_endwords(); self.k_three(); self.k_after()
        self.k_touch(); self.k_reasons(); self.k_touchwords(); self.k_year(); self.k_log(); self.k_dates()
        self.k_noticed(); self.k_offer(); self.k_offerwords(); self.k_who(); self.k_refwords(); self.k_reflog(); self.k_winback()
        self.k_isit(); self.k_kinds(); self.k_onpage(); self.k_price(); self.k_retwords(); self.k_terms(); self.k_first(); self.k_month()
        self.k_report(); self.k_checkin(); self.k_more(); self.k_raise(); self.k_ends()
        self.k_steady(); self.k_biggest(); self.k_review(); self.k_letgo(); self.k_learned()
        self.k_week(); self.k_hour(); self.k_thirty()
        self.k_added(); self.k_share()
        self.lined()
        self.c.save()
        return self.seen


if __name__ == '__main__':
    out = '/home/claude/book/out/repeat/'
    os.makedirs(out, exist_ok=True)
    MON = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; SUN = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    for size, tag, fn in [(letter, 'US Letter', 'US_Letter'), (A4, 'A4', 'A4')]:
        for days, dn in [(MON, 'Monday_Start'), (SUN, 'Sunday_Start')]:
            path = out + 'Repeat_Client_Planner_%s_%s.pdf' % (fn, dn)
            toc = K(out + '_toc.pdf', size, tag, days).build()
            seen = K(path, size, tag, days, toc).build()
            print(path, 'pages', seen[-1][2])
            if seen[-1][2] != fp.PAGES: WARN.append('page count %d != %d' % (seen[-1][2], fp.PAGES))
    print('WARNINGS', len(WARN))
    for x in sorted(set(WARN)): print(' ', x)
