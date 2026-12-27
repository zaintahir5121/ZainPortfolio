"""Interactive tools and guides, used by build.py"""
import projects

from html import escape

NAV = [("/#built", "Work"), ("/#services", "Services"), ("/#watch", "Videos"), ("/guides/", "Guides"), ("/hire/", "Hire me")]

# ---------------------------------------------------------------- live hub demo
DEMO = """
  <div class="demo" id="demo">
    <p class="ask" id="demo-label">Send an example request through the hub:</p>
    <div class="reqs" role="group" aria-labelledby="demo-label">
      <button type="button" aria-pressed="true">What is our leave policy?</button>
      <button type="button" aria-pressed="false">Compare these two contracts</button>
      <button type="button" aria-pressed="false">Send me this customer's ID number</button>
    </div>
    <div class="hub">
      <div class="col teams"><b>Teams</b><span class="on">Product team</span><span>Data team</span><span>Mobile team</span><span>New squad</span></div>
      <div class="mid"><i class="wire in"><em></em></i><b>AI hub</b><ul>
        <li class="ok">Who is asking?<small>Product team, allowed</small></li>
        <li class="ok">Is it safe?<small>No private data found</small></li>
        <li class="ok">What should it cost?<small>Short question, small model</small></li>
        <li class="ok">Is it recorded?<small>Saved with its source</small></li></ul><i class="wire out"><em></em></i></div>
      <div class="col models"><b>AI models</b><span class="on">Small and cheap</span><span>Large and capable</span><span>Next provider</span></div>
    </div>
    <p class="log" role="status">Answered by the small model, at low cost, with the source saved.</p>
  </div>"""

# ---------------------------------------------------------------- cost calculator
def field(i, label, lo, hi, step, val, unit=""):
    return f'<div class="field"><label for="{i}">{label}</label><output id="{i}-o" for="{i}"></output><input type="range" id="{i}" min="{lo}" max="{hi}" step="{step}" value="{val}" data-unit="{unit}"></div>'

CALC = f"""
<section class="calc" id="calculator"><div class="wrap"><h2>Estimate your AI bill</h2>
<p class="lead">Move the sliders to match your company. The prices are yours to set, so check them against your own invoice.</p>
<div class="split top-align calcgrid"><div class="fields">
{field("c-req", "Requests per working day", 500, 100000, 500, 5000)}
{field("c-tok", "Tokens per request (about 750 words per 1,000 tokens)", 500, 20000, 500, 3000)}
{field("c-big", "Price of your main model, per million tokens", 0.5, 30, 0.5, 5, "$")}
{field("c-small", "Price of a smaller model, per million tokens", 0.1, 5, 0.1, 0.5, "$")}
{field("c-share", "Simple questions the smaller model can answer", 0, 90, 5, 50, "%")}
{field("c-cache", "Repeated questions answered from memory", 0, 60, 5, 15, "%")}
</div><div class="answer"><h3>Now, per month</h3><p class="money" id="c-before"></p><div class="meter"><i></i></div>
<h3>Through a hub, per month</h3><p class="money" id="c-after"></p><div class="meter after"><i id="c-bar"></i></div>
<p class="save" id="c-save" role="status"></p>
<p><a class="btn dark" href="#contact" id="c-cta" data-prefill="" data-ev="calculator-cta">Ask me about these numbers</a></p>
<p class="tags">A simple estimate for 22 working days. It does not include the cost of building or running the hub.</p></div></div></div></section>"""

# ---------------------------------------------------------------- readiness check
CHECKS = [
    ("task", "Is there one clear task the AI should do?", "Choose one task", "Pick one task that happens every day. Write down what a good result looks like."),
    ("owner", "Is one person responsible for the result?", "Name an owner", "Give one person the authority to decide, say no and approve the launch."),
    ("data", "Is the information it needs correct and up to date?", "Clean the source", "AI repeats what it finds. Remove old versions and agree on one trusted place."),
    ("access", "Do you know who may see which information?", "Set the access rules", "The AI must follow the same permissions as your people. Write them down before you connect any data."),
    ("tests", "Do you have real questions with known good answers?", "Build a test set", "Collect about 30 real questions with approved answers. Run them after every change."),
    ("cost", "Would you see the cost before the invoice arrives?", "Make cost visible", "Set a monthly limit and an alert before the first real user."),
]

def checks_html():
    out = ""
    for k, q, t, a in CHECKS:
        opts = "".join(f'<label><input type="radio" name="{k}" value="{v}"><span>{l}</span></label>' for v, l in ((2, "Yes"), (1, "Partly"), (0, "No")))
        out += f'<fieldset data-title="{escape(t)}" data-advice="{escape(a)}"><legend>{escape(q)}</legend><div class="radios tri">{opts}</div></fieldset>'
    return out

READY = f"""
<section class="hero sub"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Free AI check</p>
<h1>Is your AI project ready for real users?</h1><p class="lead">Six questions, about one minute. You see the result at once, and nobody asks for your email.</p></div></section>
<section class="tint"><div class="wrap split top-align readygrid"><form id="ready">{checks_html()}</form>
<div class="result" id="ready-result"><div class="dots" aria-hidden="true">{'<i></i>' * 6}</div><p id="ready-count" role="status">0 of 6 answered</p>
<div id="ready-out" hidden><h2 id="ready-title"></h2><p id="ready-text"></p><ol id="ready-list"></ol>
<p class="act"><a class="btn dark" id="ready-cta" href="#contact" data-prefill="" data-ev="check-cta">Talk to me about this</a> <button class="link" type="button" id="ready-reset">Start again</button></p></div></div></div></section>"""

# ---------------------------------------------------------------- guides
GUIDES = [
    ("why-ai-pilots-fail-before-production", "Why AI pilots stop before production",
     "Why AI Pilots Fail Before Production | A Practical Checklist",
     "Many AI pilots impress in a demo and never reach real users. Seven common reasons, and what to do about each one before you launch.",
     "A pilot shows that something is possible. Production means people depend on it on a normal Tuesday, when you are not in the room.",
     """<h2>1. The demo used easy questions</h2><p>In a demo we choose the question. Real users write half sentences, use old product names and ask two things at once. Collect real questions early, from email, chat and support tickets, and test with those.</p>
<h2>2. Nobody agreed what "good" means</h2><p>If one person says the answers are fine and another says they are poor, the project stops. Agree on about 30 questions with approved answers. Now you have a number, and the discussion gets shorter.</p>
<h2>3. The documents were not ready</h2><p>AI search finds what is there, including the policy from three years ago. If two documents disagree, the AI may choose the wrong one. Clean the sources before you tune the model.</p>
<h2>4. Permissions came last</h2><p>A pilot often reads everything with one powerful account. That cannot go live. The AI must see only what the person asking may see, and this affects the design from the first day.</p>
<h2>5. There was no budget per user</h2><p>Ten testers cost almost nothing. A thousand daily users are different. Measure the cost of one request during the pilot, then multiply.</p>
<h2>6. No one owned it after the demo</h2><p>Someone must watch the answers, fix problems and say no to extra features. Without an owner, every small issue waits.</p>
<h2>7. People did not know what to do with a wrong answer</h2><p>It will be wrong sometimes. Show the source, make it easy to report a mistake, and keep a person on decisions that matter.</p>
<h2>What to do this week</h2><p>Choose one task. Name one owner. Write 30 test questions. If you can do these three things, you are ahead of many pilots. You can also take the <a href="/ai-readiness-check/">one-minute AI check</a>.</p>""",
     "/ai-consultant-malaysia/", "See how I take AI into production"),
    ("what-is-an-ai-gateway", "What is an AI gateway, and when do you need one?",
     "What Is an AI Gateway, and When Do You Need One?",
     "An AI gateway sits between your applications and AI models to control access, cost and safety. What it does, when it helps and when it is too early.",
     "An AI gateway is one service that all your AI requests pass through. Your applications talk to the gateway, and the gateway talks to the AI models.",
     """<h2>What it does</h2><ul><li><strong>Access:</strong> it checks which team or person is asking.</li><li><strong>Safety:</strong> it can find private data and stop or hide it.</li><li><strong>Cost:</strong> it sets a limit for each team and sends simple questions to cheaper models.</li><li><strong>Records:</strong> it saves what was asked, what came back and which model answered.</li></ul>
<h2>When you need one</h2><p>The usual moment is when a second or third team starts using AI. Before that, one team can manage its own keys. After that, you have several sets of keys, several bills and several ideas about what is safe.</p><p>Other signs: finance asks who spent the money, legal asks why the AI gave an answer, or you want to change provider and find the old one in every application.</p>
<h2>When it is too early</h2><p>If you have one small application, start with good logging and a budget alert. A gateway is one more system to run, and it should solve a problem you already have.</p>
<h2>What it costs you</h2><p>Every request makes one more stop, so there is a small delay. If the gateway fails, all AI features fail, so it must run on more than one instance. These costs are worth it when control matters more than the simplest possible setup.</p>
<h2>Build or buy?</h2><p>Several cloud and open source products cover the common needs. Azure API Management, for example, has policies for AI traffic. Look at those first, and build only the parts that are special to your company.</p>
<h2>How to introduce it</h2><p>Make joining easy. If a team must rewrite its code, it will find a way around you. Aim for one new address and one new key, start with one willing team, and show the others the result.</p><p>To see what this could mean for your bill, try the <a href="/ai-governance-cost-control/#calculator">AI cost calculator</a>.</p>""",
     "/ai-governance-cost-control/", "See AI governance and cost control"),
]

# ---------------------------------------------------------------- automation services
# name, from (app, example), AI step, to (app, example), sentence, similar work already built (or "")
SERVICES = [
    ("Emails to WhatsApp", ("Inbox", "\u201cUrgent: the delivery to Penang is delayed until Friday\u2026\u201d"), "Picks the important emails and writes a short version", ("WhatsApp", "Penang delivery is late. New date: Friday. Reply to the customer today."),
     "Important emails reach you as a short WhatsApp message, so you do not have to watch the inbox.", ""),
    ("Invoices to your accounts", ("PDF invoice", "Supplier invoice, 14 lines, total RM 4,180"), "Reads each line and checks it against the order", ("Accounting system", "Draft bill is ready. One price is different from the order."),
     "Supplier invoices are read, checked and prepared as a draft. A person approves the payment.", ""),
    ("Enquiries to your sales list", ("Website form", "\u201cWe need 200 units before March. Can you quote?\u201d"), "Understands the request and drafts a reply", ("Sales list", "New lead: 200 units, needed by March. Reply draft waiting."),
     "Every enquiry is sorted, saved and answered with a draft, so no customer waits or gets lost.", ""),
    ("Questions to answers", ("Staff question", "\u201cCan I carry my leave to next year?\u201d"), "Searches your own policies", ("Teams or web chat", "Yes. The limit is in section 4 of the leave policy."),
     "Your staff ask in their own words and get an answer that shows where it came from. They see only documents they are allowed to see.", "I designed a search like this for logistics teams"),
    ("Meetings to tasks", ("Meeting transcript", "45 minutes, 6 people, many topics"), "Finds decisions, owners and dates", ("Task board", "4 tasks created, each with an owner and a date"),
     "Decisions become tasks with an owner and a date, and a short summary goes to everyone.", ""),
    ("Approvals without chasing", ("Request form", "New laptop for a new joiner, RM 4,200"), "Checks the rules and finds the right approver", ("Teams", "Approve or reject? Budget is available."),
     "Requests go to the right person with all the facts, and the system is updated after the decision.", "I led the delivery of an AI agent for internal approvals"),
    ("Reports that write themselves", ("Live data", "Sales, stock and delivery numbers"), "Compares with last week and writes the summary", ("Monday email", "Deliveries improved. Two sites need attention."),
     "The weekly report is ready before the meeting, written from live data and checked by you.", "I built a system like this for operations reports"),
    ("Customer support on chat", ("Customer message", "\u201cWhere is my order?\u201d"), "Checks the order, or asks a person if it is not sure", ("Website or WhatsApp", "Your order left today and arrives tomorrow."),
     "Common questions are answered at once, day and night. Difficult ones go to your team, with the full conversation.", "I have built customer support assistants like this"),
]


def services_html():
    tabs = panels = ""
    for i, (n, (fa, ft), ai, (ta, tt), text, done) in enumerate(SERVICES):
        tabs += f'<button type="button" role="tab" id="sv-t{i}" aria-controls="sv-p{i}" aria-selected="{"true" if not i else "false"}"{"" if not i else " tabindex=-1"}>{n}</button>'
        panels += f'''<div class="panel{"" if i else " show"}" role="tabpanel" id="sv-p{i}" aria-labelledby="sv-t{i}">
<div class="flow"><div class="card from"><b>{fa}</b><p>{ft}</p></div><i class="pipe"><em></em></i><div class="ai"><b>AI step</b><p>{ai}</p></div><i class="pipe"><em></em></i><div class="card to"><b>{ta}</b><p>{tt}</p></div></div>
<div class="about-sv"><h3>{n}</h3><p>{text}</p>{f'<p class="done">{done}.</p>' if done else ""}<p class="act"><a class="btn small" href="#contact" data-prefill="I would like to automate: {n}" data-ev="service-{i + 1}">I want this</a></p></div></div>'''
    return f'''<section class="services for-work" id="services"><div class="wrap"><h2>Work I can automate for you</h2>
<p class="lead">Choose one to see how it works. I build it for your own systems, and a person approves what matters.</p>
<div class="svgrid"><div class="tabs" role="tablist" aria-label="Automation services">{tabs}</div><div class="panels">{panels}</div></div>
<p class="tags">The messages and amounts are examples.</p></div></section>'''


# ---------------------------------------------------------------- already built (all from the CV)
def _doc(x, marks):
    rows = "".join(f'<rect x="{x + 22}" y="{84 + i * 30}" width="{(96, 78, 90, 60, 84, 70)[i]}" height="10" fill="{"var(--sun)" if i in marks else "#ffffff"}" {"class=mark" if i in marks else ""} style="--i:{marks.index(i) + x // 60 if i in marks else 0}" opacity="{1 if i in marks else .45}"/>' for i in range(6))
    return f'<rect x="{x}" y="50" width="140" height="230" rx="8" fill="none" stroke="#fff" stroke-width="3"/>{rows}'


VIS_DOCS = f'<svg viewBox="0 0 500 330" aria-hidden="true">{_doc(6, [1, 4])}{_doc(180, [2])}{_doc(354, [0, 3])}</svg>'
VIS_BARS = '<svg viewBox="0 0 500 330" aria-hidden="true"><path d="M6 300H494" stroke="var(--ink)" stroke-width="3"/>' + "".join(
    f'<rect class="grow" style="--i:{i}" x="{16 + i * 69}" y="{300 - h}" width="48" height="{h}" fill="var({"--sun" if i == 6 else "--blue"})"/>' for i, h in enumerate((90, 128, 110, 168, 150, 206, 262))) + '</svg>'
_IN = [f"M70 {y}C170 {y} 150 165 215 165" for y in (45, 125, 205, 285)]
_OUT = [f"M285 165C350 165 330 {y} 430 {y}" for y in (65, 165, 265)]
VIS_HUB = '<svg viewBox="0 0 500 330" aria-hidden="true">' + "".join(f'<path d="{d}" fill="none" stroke="#8fa6ee" stroke-width="3"/>' for d in _IN + _OUT) \
    + "".join(f'<circle class="run" r="8" fill="var(--sun)" style="offset-path:path(\'{d}\');--i:{i}"/>' for i, d in enumerate((_IN[0], _IN[2], _OUT[1], _OUT[0]))) \
    + "".join(f'<rect x="6" y="{y - 20}" width="64" height="40" rx="6" fill="#fff"/>' for y in (45, 125, 205, 285)) \
    + '<rect x="205" y="105" width="90" height="120" rx="10" fill="var(--blue)" stroke="#fff" stroke-width="3"/><path d="M228 140h44M228 165h44M228 190h28" stroke="var(--sun)" stroke-width="7"/>' \
    + "".join(f'<rect x="430" y="{y - 20}" width="64" height="40" rx="6" fill="var(--sun)"/>' for y in (65, 165, 265)) + '</svg>'
VIS_MOVE = '<svg viewBox="0 0 500 330" aria-hidden="true"><rect x="6" y="60" width="170" height="226" rx="8" fill="none" stroke="var(--ink)" stroke-width="3" stroke-dasharray="9 9"/><path d="M300 286h132a62 62 0 0 0 12-123 88 88 0 0 0-166-22 74 74 0 0 0 22 145z" fill="none" stroke="var(--ink)" stroke-width="3"/><path d="M184 173h34m-13-13 13 13-13 13" fill="none" stroke="var(--ink)" stroke-width="5"/>' + "".join(
    f'<rect class="move" style="--i:{i};--x:{26 + i % 3 * 48 - (296 + i % 3 * 48)}px;--y:{84 + i // 3 * 64 - (150 + i // 3 * 44)}px" x="{296 + i % 3 * 48}" y="{150 + i // 3 * 44}" width="34" height="32" fill="var(--blue)"/>' for i in range(9)) + '</svg>'

# colour, big result, project, text, link, link text, picture
FEATURED = [
    ("c-blue", "Long policies, checked for you", "Compliance review platform", "The AI reads each policy, marks what is missing and writes a first report. A person checks it and makes the final decision.",
     "/ai-consultant-malaysia/", "How I take AI to production", VIS_DOCS),
    ("c-tint", "No more copying numbers into reports", "Automatic operations reports", "The system takes live data and writes the report. Your team checks it, instead of building it by hand.",
     "/#services", "See what else I can automate", VIS_BARS),
    ("c-ink", "One safe place for all your AI", "Central AI hub", "Several software teams use AI through one hub. Managers see what each team spends, and can look up every request later.",
     "/ai-governance-cost-control/#work", "Try the live demo", VIS_HUB),
    ("c-sun", "Moved from servers to the cloud", "US healthcare enrolment service", "I designed and developed this product for health insurance enrolment. It moved the work from local servers to one shared cloud service.",
     "/dotnet-azure-modernisation/", "How modernisation works", VIS_MOVE),
]
# ---------------------------------------------------------------- the film on the first screen: five real systems at work (example data)
# title (made of dots, and in the bar), what the screen shows, sentence, problem
_OK = '<svg class="tk" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l5 5L19.5 7"/></svg>'


def _rows(items):
    return "".join(f'<li class="in{" hot" if hot else ""}" style="--d:{d}ms"><span>{l}</span><b class="in" style="--d:{d + 700}ms">{r if hot else _OK + r}</b></li>' for l, r, hot, d in items)


SCREENS = [
    f'<ul class="rows">{_rows([("Who may see customer data", "Found", 0, 300), ("How long data is kept", "Missing", 1, 800), ("What to do after a data leak", "Found", 0, 1300), ("Who checks it every year", "Missing", 1, 1800)])}</ul><p class="winnote in" style="--d:3300ms"><b>First report is ready.</b> A person decides.</p>',
    '<div class="talk"><p class="ask in" style="--d:300ms">How do I report damage?</p><p class="wait" aria-hidden="true"><i></i><i></i><i></i></p><p class="say-back in" style="--d:2300ms">Take photos, fill in the damage form and tell your depot on the same day.</p><p class="src in" style="--d:3100ms">From: Operations handbook, page 14</p></div>',
    f'<ul class="rows">{_rows([("Packing boxes, 200", "RM 1,800", 0, 300), ("Labels, 50 rolls", "RM 900", 0, 800), ("Delivery (order: RM 1,380)", "RM 1,480", 1, 1300)])}</ul><p class="winnote in" style="--d:2900ms"><b>One price is different.</b> <button type="button" class="ok" data-ev="story-ask" data-done="Question sent">Ask the supplier</button></p>',
    """<svg class="map" viewBox="0 0 440 240" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path class="road" d="M0 200H440M0 120H440M0 50H440M70 0V240M150 0V240M230 0V240M300 0V240M370 0V240"/><path class="old" pathLength="1" d="M150 120H300V50"/><path class="way" pathLength="1" d="M48 200H150V120"/><path class="new" pathLength="1" d="M150 120V50H370"/><path class="way rest" pathLength="1" d="M300 50H370"/><g class="jam in" style="--d:1700ms"><circle cx="228" cy="120" r="19"/><path d="M228 110v11M228 129v.1"/></g><circle class="pin" cx="48" cy="200" r="12"/><circle class="pin" cx="370" cy="50" r="12"/><text x="40" y="180">Depot</text><text x="396" y="82" text-anchor="end">Customer</text><rect class="van" x="-13" y="-9" width="26" height="18" rx="4"/></svg><p class="winnote swap"><b class="one">Traffic ahead</b><b class="two">New route chosen</b></p>""",
    '<ul class="spend">' + "".join(f'<li class="in{" hot" if w > 80 else ""}" style="--d:{d}ms;--w:{w / 100}"><span>{t}</span><b>{r}</b><i aria-hidden="true"></i></li>' for t, r, w, d in (("Product team", "RM 1,200 of 2,000", 60, 300), ("Data team", "RM 800 of 2,000", 40, 500), ("Mobile team", "RM 1,840 of 2,000", 92, 700))) + '</ul><p class="winnote in" style="--d:2500ms"><b>Mobile team is close to its limit.</b> The manager is told.</p>',
]
SCENES = [
    ("Policy checker", "Data protection policy", "I built this to help companies find what is missing in their policies."),
    ("Document chat", "Question from an employee", "I built this to help staff find answers in long documents."),
    ("Invoice reader", "Invoice from a supplier", "I built this to help finance teams catch wrong prices before they pay."),
    ("Route planner", "Delivery on the road", "I designed this to help drivers avoid traffic."),
    ("AI cost hub", "AI spending this month", "I built this to help managers see what each team spends on AI."),
]


def caps_html():
    """The sentence above the film: what this system is for."""
    return "".join(f'<p class="cap5">{t} <a href="/projects/" data-ev="film-project-{i + 1}">See my projects</a></p>' for i, (_, _, t) in enumerate(SCENES))


# ---------------------------------------------------------------- two kinds of visitor: employers and clients
EARLY = """(function(d){var f;try{var q=new URLSearchParams(location.search).get('for');f=q==='hire'||q==='work'?q:localStorage.getItem('for');if(q&&f===q)localStorage.setItem('for',f)}catch(e){}d.dataset.for=f==='hire'?'hire':'work'})(document.documentElement)"""

SWITCH = """<div class="switch" role="group" aria-label="What are you looking for?"><button type="button" data-for="work" aria-pressed="true">I have a project</button><button type="button" data-for="hire" aria-pressed="false">I am hiring</button></div>"""

EMPLOYER = """<section class="employer for-hire" id="employer"><div class="wrap split">
  <img src="/assets/portrait.webp" width="400" height="400" loading="lazy" alt="Zain Abbas Tahir">
  <div><h2>What I bring to your team</h2>
  <dl class="skills"><div><dt>Roles</dt><dd>Engineering Manager, Technical Manager, Solution Architect, AI Architect</dd></div>
  <div><dt>People</dt><dd>20+ developers in three squads: hiring, mentoring and performance reviews</dd></div>
  <div><dt>Technology</dt><dd>.NET, Angular, Microsoft Azure, Azure OpenAI and RAG</dd></div>
  <div><dt>Industries</dt><dd>Logistics, payroll and healthcare</dd></div></dl>
  <p class="act"><a class="btn dark" href="#contact" data-prefill="I am hiring for this role: " data-ev="employer-contact">Tell me about the role</a> <a href="/hire/" data-ev="employer-experience">Full experience and skills</a></p></div>
</div></section>"""

ACHIEVED = """<section class="achieved" id="achievements"><div class="wrap split">
  <figure><img src="/assets/award.webp" width="1240" height="738" loading="lazy" alt="Zain Abbas Tahir and colleagues on stage, receiving a team award"><figcaption>Receiving the award with my team</figcaption></figure>
  <div><h2>Best Innovation Team</h2><p class="lead">An award my team won at our company ceremony. These are the other results I am proud of.</p>
  <ul class="wins"><li><b>About 70% less manual review time</b><span>with an AI platform I architected. It reads policy documents and writes the first audit report.</span></li>
  <li><b>From Technical Lead to Technical Manager</b><span>promoted after probation, now leading 20+ developers.</span></li>
  <li><b>17,600+ people follow my work</b><span>on LinkedIn, where I write about AI and engineering teams.</span></li></ul></div>
</div></section>"""

PRIVACY = """<article class="prose"><div class="wrap narrow">
<h2>What is recorded</h2><ul><li>The pages you open, and the buttons you press, such as "Book a call".</li><li>The website you came from, such as LinkedIn or Google.</li><li>Your country, and your city if it is known from the connection. For visitors in Europe only the country is kept.</li><li>If you use a phone or a computer.</li></ul>
<h2>What is not recorded</h2><p>Your name, email, IP address and what you type are not part of this record. Your name and message reach me only if you send the contact form or write to me. I keep form messages so that I can answer them, and I delete them if you ask.</p>
<h2>How it is used</h2><p>I see a list of visits, and I get a short alert on my phone, so that I can improve the site. Alerts are sent through ntfy.sh. Records are deleted after 90 days. Nothing is sold or used for ads.</p>
<h2>Google Analytics</h2><p>The site also uses Google Analytics to count visits. It is not used for ads, and it sets no cookies for visitors in Europe.</p>
</div></article>"""


WHYS = [
    "People checked hundreds of policies by hand. It was slow, and gaps were easy to miss.",
    "Employees lost hours searching through thousands of PDFs, Word files and reports.",
    "Finance typed thousands of invoices by hand, and found the mistakes much later.",
    "Routes were planned by hand, without live traffic. Deliveries cost more and came late.",
    "Every team used AI in its own way. Nobody saw the cost until the bill arrived.",
]


def scenes_html():
    wins = "".join(f'<p class="problem p{i + 1}"><b>Problem:</b> {WHYS[i]}</p><div class="win w{i + 1}"><p class="name"><b>{n}</b><small>Example data</small></p>{SCREENS[i]}</div>' for i, (_, n, _) in enumerate(SCENES))
    words = "".join(f"<span>{w}</span>" for w, _, _ in SCENES)
    return f'<div class="reel" role="group" aria-label="Five systems Zain has built, shown with example data"><div class="caps">{caps_html()}</div><p class="word" aria-hidden="true">{words}</p>{wins}</div>'


def chapters_html():
    return '<div class="chapters"><div class="wrap" role="group" aria-label="Systems I have built">' + "".join(
        f'<button type="button" data-ch="{i + 1}" aria-pressed="false" data-ev="chapter-{i + 1}"><i aria-hidden="true"></i><span>{x[0]}</span></button>' for i, x in enumerate(SCENES)) + '<button type="button" class="stop"><i aria-hidden="true"></i><span>Pause</span></button></div></div>'


BUILT = [
    ("AI for customers and staff", [
        ("Customer support assistants", "Answer common questions at any hour, and pass the difficult ones to a person."),
        ("Document search for logistics teams", "Staff ask a question and get an answer that shows which document it came from."),
        ("Delivery route planning", "Plans routes around live traffic and vehicle space, to save fuel and arrive on time."),
    ]),
    ("Data and business systems", [
        ("Sales and customer forecasts", "Show what customers will probably need, and who may leave, in live Power BI dashboards."),
        ("Performance monitoring", "Finds the slow parts of a system early and suggests a fix, before users complain."),
        ("Payroll integrations", "Connected the payroll systems of large companies to a US financial product."),
    ]),
]


def built_html():
    top = "".join(f'''<article class="cs {c}"><div class="wrap"><div><p class="big">{r}</p><h3>{n}</h3><p>{t}</p><p><a href="{h}">{l}</a></p></div>{v}</div></article>''' for c, r, n, t, h, l, v in FEATURED)
    groups = "".join(f"<div><h3>{g}</h3><dl>" + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows) + "</dl></div>" for g, rows in BUILT)
    return f'''<section class="cases" id="built" aria-label="Work I have done"><h2 class="wrap">Work I am proud of</h2>{top}</section>
<section class="built"><div class="wrap"><h2>And more</h2><div class="groups">{groups}</div><p class="act"><a class="btn dark" href="/projects/" data-ev="all-projects">See all {projects.COUNT} projects</a></p></div></section>
{projects.systems_html()}'''


# ---------------------------------------------------------------- free tools
def tools_html():
    return '''<section class="tools"><div class="wrap"><h2>Try something now</h2><div class="also row"><a href="/ai-readiness-check/" data-ev="tool-check"><h3>Is your AI project ready?</h3><p>Six questions that show what to fix first.</p></a>
<a href="/ai-governance-cost-control/#calculator" data-ev="tool-calculator"><h3>What will your AI bill be?</h3><p>Move the sliders and see where the money goes.</p></a>
<a href="/guides/why-ai-pilots-fail-before-production/" data-ev="tool-guide"><h3>Why do AI pilots stop?</h3><p>Seven common reasons, and what to do about each one.</p></a></div></div></section>'''


# ---------------------------------------------------------------- profiles and videos
WA = "https://wa.me/60103635921?text=Hi%20Zain%2C%20I%20found%20your%20website.%20I%20need%20help%20with%3A%20"
WA_ROLE = "https://wa.me/60103635921?text=Hi%20Zain%2C%20I%20found%20your%20website.%20I%20would%20like%20to%20talk%20about%20a%20role%3A%20"
ICONS = {
    "WhatsApp": '<path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/>',
    "LinkedIn": '<path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56z"/>',
    "YouTube": '<path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.4.6A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.6 9.4.6 9.4.6s7.5 0 9.4-.6a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.6 15.6V8.4l6.3 3.6z"/>',
    "talks.co": '<path d="M12 15a4 4 0 0 0 4-4V5a4 4 0 0 0-8 0v6a4 4 0 0 0 4 4zm7-4h-2.2a4.8 4.8 0 0 1-9.6 0H5a7 7 0 0 0 5.9 6.9V20H8v2.2h8V20h-2.9v-2.1A7 7 0 0 0 19 11z"/>',
    "GitHub": '<path d="M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.55v-2c-3.2.7-3.88-1.36-3.88-1.36-.52-1.33-1.28-1.69-1.28-1.69-1.04-.71.08-.7.08-.7 1.16.09 1.77 1.19 1.77 1.19 1.03 1.76 2.7 1.25 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.68 0-1.26.45-2.28 1.19-3.09-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.16-1.18 3.16-1.18.63 1.59.23 2.76.12 3.05.74.81 1.18 1.83 1.18 3.09 0 4.42-2.69 5.39-5.25 5.67.41.36.78 1.06.78 2.14v3.17c0 .31.2.66.79.55A11.5 11.5 0 0 0 12 .5z"/>',
    "Upwork": '<path d="M18.56 13.16c-1.1 0-2.14-.47-3.08-1.23l.23-1.08.01-.04c.2-1.15.85-3.08 2.84-3.08a2.71 2.71 0 0 1 0 5.43zm0-8.17c-2.54 0-4.51 1.65-5.31 4.37A21.6 21.6 0 0 1 10.6 4.7H7.86v7.11a2.55 2.55 0 0 1-5.1 0V4.7H0v7.11a5.31 5.31 0 0 0 10.6.03v-1.19a18 18 0 0 0 1.71 2.71l-1.73 8.14h2.8l1.26-5.9c1.1.7 2.37 1.14 3.92 1.14a5.88 5.88 0 0 0 0-11.75z"/>',
}
PROFILES = [
    ("LinkedIn", "https://www.linkedin.com/in/zainabbastahir/", "17,600+ followers"),
    ("YouTube", "https://www.youtube.com/@zainabbastahir", "1,000+ subscribers"),
    ("talks.co", "https://talks.co/zainabbastahir", "Invite me to your podcast or event"),
    ("GitHub", "https://github.com/zaintahir5121", "Code"),
    ("Upwork", "https://www.upwork.com/freelancers/~013b69c81fcb1ae708", "Hire me for a project"),
]


def icon(n):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'


def social(where):
    chat = f'<li><a href="{WA}" target="_blank" rel="noopener" data-ev="whatsapp-{where}">{icon("WhatsApp")}<span>WhatsApp</span></a></li>'
    return '<ul class="social">' + chat + "".join(f'<li><a href="{u}" target="_blank" rel="me noopener" data-ev="{n.lower().replace(".", "")}-{where}">{icon(n)}<span>{n}</span></a></li>' for n, u, _ in PROFILES) + "</ul>"


# YouTube id, title, note
VIDEOS = [
    ("7pnIhBv2Fas", "Presenting the healthcare cloud product I designed", "24 minutes, recorded in 2018"),
    ("DNv6xTIlyIg", "My introduction", "Short video, in English"),
    ("QZWxhyc1DSU", "Why great engineers maintain old code", "1 minute, in Urdu"),
    ("cpqOpsObkZw", "GraphQL or REST API?", "3 minutes, in Urdu"),
]


def watch_html():
    vids = "".join(f'''<button class="vid" type="button" data-yt="{i}" data-title="{t}" data-ev="video-{n + 1}"><span class="pic"><img src="https://i.ytimg.com/vi/{i}/hqdefault.jpg" width="480" height="360" loading="lazy" alt="" referrerpolicy="no-referrer"></span><span class="cap"><b>{t}</b><small>{d}</small></span></button>''' for n, (i, t, d) in enumerate(VIDEOS))
    rows = "".join(f'<li><a href="{u}" target="_blank" rel="me noopener" data-ev="{n.lower().replace(".", "")}-watch">{icon(n)}<b>{n}</b><span>{d}</span></a></li>' for n, u, d in PROFILES)
    return f'''<section class="watch" id="watch"><div class="wrap"><h2>Watch, follow or invite me</h2><div class="vids">{vids}</div><ul class="places">{rows}</ul></div></section>'''


# ---------------------------------------------------------------- survey in the first screen (the answers are in site.js)
SURVEY = [
    ("role", "What is your role?", [("ceo", "CEO or owner"), ("cto", "CTO or head of IT"), ("director", "Director or manager"), ("hiring", "I am hiring")]),
    ("problem", "What should be fixed first?", [("cost", "AI costs are growing"), ("pilot", "Our AI pilot is stuck"), ("manual", "Too much manual work"), ("old", "Old software slows us down")]),
    ("time", "When do you want it solved?", [("month", "This month"), ("quarter", "This quarter"), ("explore", "I am still exploring")]),
]


def survey_html(cal):
    steps = "".join(f'''<div class="sq" data-key="{k}"{"" if not i else " hidden"}><h2 tabindex="-1">{q}</h2><div class="opts">{"".join(f'<button type="button" value="{v}">{t}</button>' for v, t in o)}</div></div>'''
                    for i, (k, q, o) in enumerate(SURVEY))
    return f'''<div class="picker survey">{steps}
<div class="sq" data-key="result" hidden><h2 tabindex="-1" id="s-title"></h2><p id="s-first"></p><p id="s-role"></p><p class="yes" id="s-proof"></p>
<p class="act"><a class="btn dark" id="s-main" href="{cal}">Book a 30-minute call</a></p>
<p class="alt">Send Zain your answers by <a id="s-wa" href="#contact" target="_blank" rel="noopener" data-ev="survey-whatsapp">WhatsApp</a> or <a id="s-send" href="#contact" data-prefill="" data-ev="survey-send">message form</a>.<br><a id="s-more" href="/"></a></p></div>
<div class="sfoot"><span class="prog" aria-hidden="true"><i></i><i></i><i></i></span><span id="s-count" role="status">Question 1 of 3. No email needed.</span><button class="link" type="button" id="s-back" hidden>Back</button></div>
<noscript><p>Please <a href="#contact">send me a message</a> or see <a href="#services">the work I can automate</a>.</p></noscript></div>'''


# ---------------------------------------------------------------- questions leaders ask before they approve a project
BOARD = [
    ("What will it cost?", "You see the cost of a small first step in writing before you agree to more. Running costs get a monthly limit and an alert."),
    ("How will we know it works?", "We choose one number at the start, such as hours per week or cost per request. We measure it before and after."),
    ("What can go wrong?", "Wrong answers, private data in the wrong place, and spending nobody watches. I plan for all three from the first day, and a person approves the decisions that matter."),
    ("What happens when you leave?", "Your engineers build it with me, so they can run it without me. The code, documents and accounts stay with your company."),
]


def board_html():
    rows = "".join(f"<div><dt>{q}</dt><dd>{a}</dd></div>" for q, a in BOARD)
    return f'<section class="board" id="leaders"><div class="wrap"><h2>Before you approve the budget</h2><p class="lead">Four questions to ask me, or anyone else.</p><dl>{rows}</dl></div></section>'


# ---------------------------------------------------------------- scroll story on the home page
STORY = """
<section class="story" id="story" aria-label="From scattered work to finished work"><div class="stage">
  <canvas aria-hidden="true"></canvas>
  <div class="ends from" aria-hidden="true"><span>Emails</span><span>Files</span><span>Chats</span><span>Spreadsheets</span><span>Old software</span></div>
  <div class="core" aria-hidden="true"><b>One hub</b><span>Who may see it</span><span>What it costs</span><span>What was done</span></div>
  <div class="ends to" aria-hidden="true"><span>Answers</span><span>Reports</span><span>Approvals</span><span>Updated systems</span></div>
  <div class="scene"><h2>Today, work is scattered</h2><p>Emails, files, chats and old software. Your people carry information between them by hand.</p></div>
  <div class="scene"><h2>I connect it in one place</h2><p>With clear rules for access and cost, and a record of every step.</p></div>
  <div class="scene"><h2>Your people get finished work</h2><p>They check it, decide and move on.</p>
    <p class="act"><a class="btn" href="#contact" data-prefill="I would like to connect our scattered work in one place" data-ev="story-cta">Do this for my company</a></p></div>
</div></section>
"""
