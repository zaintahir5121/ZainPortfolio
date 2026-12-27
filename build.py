"""Builds zainabbastahir.com into ./site  (run: python build.py)

Optional: set the environment variable SITE_EMAIL to show an email link in the contact section.
"""
import datetime
import json
import os
import pathlib
from html import escape

import extra
import hashlib
import projects
import re
import shutil

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "site"
BASE = "https://zainabbastahir.com"
TODAY = datetime.date.today().isoformat()
CAL = "https://calendly.com/zainabbastahir/30min"
WA = extra.WA
MAIL = os.environ.get("SITE_EMAIL", "")
LI = "https://www.linkedin.com/in/zainabbastahir/"
PUBLISHED = "2026-12-25"
CV = "/assets/Zain_Abbas_Tahir_CV.pdf"

PERSON = {
    "@type": "Person", "@id": BASE + "/#zain", "name": "Zain Abbas Tahir", "url": BASE + "/",
    "image": BASE + "/assets/zain-abbas-tahir.jpg", "jobTitle": "Technical Manager and Solution Architect",
    "address": {"@type": "PostalAddress", "addressLocality": "Kuala Lumpur", "addressCountry": "MY"},
    "knowsAbout": ["Azure OpenAI", "Retrieval-Augmented Generation", "AI governance", ".NET", "Microsoft Azure",
                   "Solution architecture", "Systems integration", "Workflow automation", "Engineering management"],
    "sameAs": [LI, "https://github.com/zaintahir5121", "https://www.youtube.com/@zainabbastahir",
               "https://talks.co/zainabbastahir", "https://www.upwork.com/freelancers/~013b69c81fcb1ae708"],
}


def small_css(t):
    t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
    return re.sub(r"\s*([{};])\s*", r"\1", re.sub(r"\s+", " ", t)).replace(";}", "}").strip()


CSS = small_css((OUT / "styles.css").read_text(encoding="utf-8"))  # inside each page: one request less before the first paint
VER = hashlib.md5((OUT / "site.js").read_bytes()).hexdigest()[:8]


def faq_html(faq):
    return "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in faq)


def page(path, title, desc, body, faq=None, crumb=None, service=None, index=True, more=None):
    url = BASE + path
    graph = [PERSON, {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "Zain Abbas Tahir",
                      "publisher": {"@id": BASE + "/#zain"}}]
    if service:
        graph.append({"@type": "Service", "name": service, "url": url, "provider": {"@id": BASE + "/#zain"},
                      "areaServed": {"@type": "Country", "name": "Malaysia"}})
    if more:
        graph.append(more)
    if faq:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    if crumb:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    head = f'<link rel="canonical" href="{url}">' if index else '<meta name="robots" content="noindex">'
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == path else ""}>{t}</a>' for h, t in extra.NAV)
    chat = extra.WA_ROLE if path == "/hire/" else WA
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
{head}
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/share.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1240e0">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&family=Sofia+Sans+Semi+Condensed:wght@700;800&display=swap">
<script>{extra.EARLY}</script>
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="brand" href="/">Zain Abbas Tahir</a>
  <nav aria-label="Main">{nav}</nav>
  <a class="btn small" href="{CAL}" target="_blank" rel="noopener" data-ev="book-call-header">Book a call</a>
  <details class="menu"><summary>Menu</summary><nav aria-label="Menu">{nav}</nav></details>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap foot">
  <div><strong>Zain Abbas Tahir</strong><p>Technical Manager and Solution Architect in Kuala Lumpur, Malaysia.</p><p><a class="inline" href="/privacy/">What this site records about a visit</a></p></div>
  <nav aria-label="Services">
    <a href="/ai-consultant-malaysia/">AI and RAG consultant, Malaysia</a>
    <a href="/ai-governance-cost-control/">AI governance and cost control</a>
    <a href="/dotnet-azure-modernisation/">.NET and Azure modernisation</a>
    <a href="/systems-integration/">Salesforce, Planview and OutSystems</a>
    <a href="/ai-readiness-check/">Free AI readiness check</a>
    <a href="/guides/">Guides</a>
    <a href="/hire/">Hire me for a role</a>
  </nav>
  <nav aria-label="Profiles">{extra.social("footer")}</nav>
</div></footer>
<a class="wafloat" href="{chat}" target="_blank" rel="noopener" data-ev="whatsapp-float">{extra.icon("WhatsApp")}<span>Chat on WhatsApp</span></a>
<div class="mobilebar"><a class="btn" href="{CAL}" target="_blank" rel="noopener" data-ev="book-call-mobile">Book a call</a><a class="btn line" href="{chat}" target="_blank" rel="noopener" data-ev="whatsapp-mobile">WhatsApp</a></div>
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
"""
    f = OUT / (path.strip("/") + "/index.html" if path.endswith("/") else path.strip("/"))
    if path == "/":
        f = OUT / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding="utf-8")


def contact(topic="project", heading="Tell me what is going wrong",
            intro="Two or three sentences are enough. I usually reply within a day."):
    opts = [("project", "I need help with a project"), ("hiring", "I am hiring for a role"),
            ("speaking", "Speaking, podcast or media"), ("other", "Something else")]
    radios = "".join(
        f'<label><input type="radio" name="reason" value="{v}"{" checked" if v == topic else ""}><span>{t}</span></label>'
        for v, t in opts)
    mail = f'<li><a href="mailto:{MAIL}" data-ev="email">Email</a><span>{MAIL}</span></li>' if MAIL else ""
    return f"""
<section class="contact" id="contact"><div class="wrap split">
  <div>
    <h2>{heading}</h2>
    <p class="lead">{intro}</p>
    <ul class="ways">
      <li><a href="{CAL}" target="_blank" rel="noopener" data-ev="book-call-contact">Book a 30-minute call</a><span>Pick a time in my calendar</span></li>
      <li><a href="{extra.WA_ROLE if topic == "hiring" else WA}" target="_blank" rel="noopener" data-ev="whatsapp">WhatsApp</a><span>+60 10-363 5921</span></li>
      <li><a href="{LI}" target="_blank" rel="noopener" data-ev="linkedin-contact">LinkedIn</a><span>zainabbastahir</span></li>
      <li><a href="https://talks.co/zainabbastahir" target="_blank" rel="noopener" data-ev="talksco-contact">talks.co</a><span>For podcasts and events</span></li>{mail}
    </ul>
  </div>
  <form name="contact" method="POST" data-netlify="true" netlify-honeypot="company-site" action="/thanks/" id="contact-form">
    <input type="hidden" name="form-name" value="contact">
    <input type="hidden" name="source" id="f-source">
    <input type="hidden" name="page" id="f-page">
    <p class="hp"><label>Leave this empty <input name="company-site" tabindex="-1" autocomplete="off"></label></p>
    <fieldset><legend>What is this about?</legend><div class="radios">{radios}</div></fieldset>
    <div class="two">
      <p><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required aria-describedby="e-name"><span class="err" id="e-name"></span></p>
      <p><label for="f-email">Your email</label><input id="f-email" name="email" type="email" autocomplete="email" required aria-describedby="e-email"><span class="err" id="e-email"></span></p>
    </div>
    <p><label for="f-msg">{"What does the role need?" if topic == "hiring" else "What is the problem, and what have you tried?"}</label><textarea id="f-msg" name="message" rows="5" required aria-describedby="e-msg"></textarea><span class="err" id="e-msg"></span></p>
    <p class="sendways"><button class="btn" type="submit">Send message</button> <button class="btn wabtn" type="button" id="f-wa">{extra.icon("WhatsApp")}Send on WhatsApp</button></p>
    <p class="status" id="f-status" role="status"></p>
  </form>
</div></section>"""


# ------------------------------------------------------------------ home
HOME_FAQ = [
    ("What does Zain Abbas Tahir do?",
     "Zain is a Technical Manager and Solution Architect in Kuala Lumpur, Malaysia. He helps companies put AI into daily use, control its cost, connect their business systems, and modernise .NET software on Microsoft Azure."),
    ("Do you work with companies outside Malaysia?",
     "Yes. I have worked with teams in Malaysia, Pakistan and the US, including about three years fully remote for a US company."),
    ("What happens on the first call?",
     "You describe the problem and I ask questions. By the end you will know whether I can help, and what I would look at first. If I am not the right person, I will say so."),
    ("Which technologies do you use?",
     "Mostly Microsoft: .NET, Angular, Azure, Azure OpenAI, Azure AI Foundry and Copilot Studio, with SQL Server, Cosmos DB, Docker and Kubernetes. I also have experience with Salesforce, Planview and OutSystems, and connect them with other systems."),
]

home = f"""
<section class="cover" id="cover" data-step="0">
  <img class="dots" src="/assets/portrait-dots.webp" width="1216" height="1320" alt="Portrait of Zain Abbas Tahir made of dots" fetchpriority="high">
  <canvas aria-hidden="true"></canvas>
  {extra.scenes_html()}
  <div class="wrap">
    <h1>Zain Abbas Tahir</h1>
    {extra.SWITCH}
    <div class="for-work"><p class="say">With 13+ years of experience, I build AI systems that help companies work better.</p>
    <p class="role">Technical Manager and Solution Architect in Kuala Lumpur, leading 20+ developers.</p>
    <p class="acts"><a class="btn" href="{CAL}" target="_blank" rel="noopener" data-ev="book-call-hero">Book a 30-minute call</a> <a class="btn line" href="#survey" data-ev="hero-survey">What should I fix first?</a></p></div>
    <div class="for-hire"><p class="say">I lead 20+ developers, own the architecture and still understand the code.</p>
    <p class="role">Engineering manager and solution architect with 13+ years in .NET, Azure and AI.</p>
    <p class="acts"><a class="btn" href="{CV}" download data-ev="cv-download-hero">Download my CV</a> <a class="btn line" href="/hire/" data-ev="hero-experience">See my experience</a></p></div>
    {extra.social("hero")}
  </div>
  {extra.chapters_html()}
</section>

<section class="proof"><div class="wrap"><p>Where I have experience</p>
<ul aria-label="Where I have experience"><li>Global logistics</li><li>AI products</li><li>US payroll</li><li>University research</li><li>US healthcare</li></ul></div></section>

{extra.EMPLOYER}
<section class="ask-first for-work" id="survey"><div class="wrap split">
  <div><h2>What should your company fix first?</h2><p class="lead">Answer three questions and get my advice at once, for your role and your problem.</p></div>
  {extra.survey_html(CAL)}
</div></section>

{extra.ACHIEVED}

{extra.STORY}
{extra.built_html()}

{projects.teams_html()}

{extra.services_html()}

{extra.watch_html()}

{extra.board_html()}

<section class="steps for-work"><div class="wrap">
  <h2>How we would start</h2>
  <ol>
    <li><h3>A 30-minute call</h3><p>You explain the problem. I tell you honestly if I can help.</p></li>
    <li><h3>A short written plan</h3><p>What to fix first, what it needs, the risks, and what we will not do.</p></li>
    <li><h3>A small first release</h3><p>Something real that your people can use, before we agree on anything bigger.</p></li>
  </ol>
</div></section>

<section class="about" id="about"><div class="wrap split">
  <img src="/assets/meeting.webp" width="800" height="800" loading="lazy" alt="Zain Abbas Tahir in a meeting with colleagues">
  <div>
    <h2>I still build, and I lead the people who build</h2>
    <p>I started as a .NET developer in 2013 and have worked in logistics, payroll and healthcare. Today I am a Technical Manager, leading developers across frontend, backend, AI, data and mobile.</p>
    <p>So I can talk to your directors about cost and risk in the morning, and review the architecture with your engineers in the afternoon.</p>
    <p class="act"><a class="btn dark" href="/hire/" data-ev="about-hire">See my experience and CV</a></p>
  </div>
</div></section>

{extra.tools_html()}

<section class="faq"><div class="wrap narrow"><h2>Common questions</h2>{faq_html(HOME_FAQ)}</div></section>
{contact()}"""


# ------------------------------------------------------------------ service pages
def service_page(path, crumb, title, desc, h1, lead, signs, blocks, proof, faq, service, tool=""):
    body = f"""
<section class="hero sub"><div class="wrap"><p class="crumb"><a href="/">Home</a> / {crumb}</p><h1>{h1}</h1><p class="lead">{lead}</p>
<p class="acts"><a class="btn" href="{CAL}" target="_blank" rel="noopener" data-ev="book-call-hero">Book a 30-minute call</a> <a class="btn line" href="#contact">Send a message</a></p></div></section>
<section><div class="wrap split top-align"><div><h2>Signs you need help</h2><p class="lead">Do two or more sound familiar? <a href="#contact">Tell me which ones</a>.</p></div><ul class="ticks">{''.join(f'<li>{s}</li>' for s in signs)}</ul></div></section>
<section class="tint"><div class="wrap"><h2>What I do about it</h2><div class="blocks">{''.join(f'<div><h3>{h}</h3><p>{p}</p></div>' for h, p in blocks)}</div></div></section>
{tool}<section><div class="wrap narrow"><h2>Where I have done this</h2>{proof}</div></section>
<section class="faq"><div class="wrap narrow"><h2>Common questions</h2>{faq_html(faq)}</div></section>
{contact()}"""
    page(path, title, desc, body, faq, crumb, service)


OUT.mkdir(exist_ok=True)
page("/", "Zain Abbas Tahir | AI Consultant and Solution Architect, Malaysia",
     "I help companies in Malaysia and abroad launch AI, connect Salesforce, Planview and OutSystems, and modernise .NET systems on Azure. 13+ years. Book a call.",
     home, HOME_FAQ)

service_page(
    "/ai-consultant-malaysia/", "AI consultant, Malaysia",
    "AI Consultant Malaysia | RAG, Azure OpenAI and AI Agents",
    "AI consultant in Kuala Lumpur. I build RAG document search, AI automation and AI agents on Azure OpenAI, and take stuck AI pilots into production.",
    "AI consultant in Malaysia: from a demo to daily use",
    "I design and build AI search, automation and agents on Microsoft Azure, with the security and testing a real business needs.",
    ["The demo impressed everyone, but months later it is still a demo.",
     "The AI sometimes gives wrong answers, and nobody knows how often.",
     "Your security team will not approve it, and you are not sure what they need.",
     "Your documents are private, so staff cannot paste them into public AI tools.",
     "You have many AI ideas and no agreement on which one to do first."],
    [("Document search with RAG", "RAG (retrieval-augmented generation) means the AI looks up your own documents before it answers. People get an answer with its source, and only from files they are allowed to open."),
     ("Automation of reading and reporting", "AI reads contracts, policies, invoices or reports, pulls out what matters and prepares a first draft. A person checks and approves."),
     ("AI agents for internal work", "Agents that complete steps such as lookups, approvals and handoffs between systems, with clear limits on what they may do alone."),
     ("Testing before launch", "A set of real questions with known good answers. We run it on every change, so quality is measured."),
     ("Private and secure by design", "Built inside your own Azure account, with Entra ID sign-in, access control and a record of each request."),
     ("Handover to your team", "Your engineers build with me, so they can run and extend it after I leave.")],
    """<p><strong>Compliance review platform.</strong> It reads policy documents, marks what is missing and writes a first audit report. A person checks it and decides.</p>
<p><strong>AI search in global logistics.</strong> I designed a RAG-based search that gives operations teams answers with sources from large document sets.</p>
<p><strong>AI agent for internal requests.</strong> I directed delivery of an agent that completes approvals, lookups and handoffs across systems.</p>""",
    [("Do you work only in Kuala Lumpur?", "I am based in Kuala Lumpur and can meet in the Klang Valley. I also work remotely with teams in other countries."),
     ("What is RAG, in simple words?", "RAG lets an AI model search your own documents first and then answer from what it found. This gives more accurate answers and lets you show the source."),
     ("Is our data used to train public AI models?", "With Azure OpenAI, Microsoft states that your prompts and data are not used to train the base models without your permission. We review your settings and contract before any real data is used."),
     ("Which AI project should we do first?", "Usually a task that happens every day, takes a lot of reading, and has a person who can check the result. It shows value quickly and the risk is low."),
     ("Can you work with our existing developers?", "Yes. I prefer it, because your team will own the system afterwards.")],
    "AI consulting, RAG and Azure OpenAI development")

service_page(
    "/ai-governance-cost-control/", "AI governance and cost control",
    "AI Governance and AI Cost Control | AI Gateway on Azure",
    "Control AI spending and risk across teams. One AI gateway for limits, safety rules and audit records on Azure. Practical AI governance for companies in Malaysia.",
    "AI governance and cost control: know what your AI costs, and what it said",
    "When several teams use AI, someone will soon ask two questions: what are we paying, and why did it give that answer? I build the platform that gives you the answers.",
    ["Every team has its own AI keys and its own way of writing prompts.",
     "The invoice is the first time anyone sees the cost.",
     "If a customer or auditor questions an answer, you cannot look it up.",
     "Changing the AI provider would mean changing every application.",
     "Staff already use AI tools, but there are no written rules."],
    [("One gateway for all AI calls", "Applications talk to your gateway, and the gateway talks to the AI models. This gives you one place to control everything."),
     ("Spending limits per team", "Each team has a budget, a live view of its use, and a warning before it runs out."),
     ("The right model for each question", "Simple questions go to small, cheaper models. Repeated questions can be answered from a cache."),
     ("Safety rules in one place", "Private data checks, blocked topics and access control are written once and used by every team."),
     ("A record you can search", "Who asked, what was sent, which sources were used and what came back."),
     ("Easy for teams to join", "If joining is hard, teams will avoid it. I keep it simple: usually one new address and one new key.")],
    """<p><strong>A central AI hub for several software teams.</strong> Teams joined one by one, without stopping their own work. After that, every request could be traced, managers could see what each team spent, and changing the AI provider meant changing a setting.</p>
<p>A hub adds a very small delay to each request. I accepted that in return for control, and ran two copies, so one failure would not stop everyone.</p>""",
    [("What is an AI gateway?", "It is a service that sits between your applications and the AI models. All requests pass through it, so you can control access, cost and safety in one place."),
     ("How much money can it save?", "It depends on your traffic. Savings come from using smaller models for simple questions, reusing repeated answers and shortening prompts. I would measure your current use before giving you a number."),
     ("Will it slow our teams down?", "It should not. Usually a team changes one address and one key. I plan it so teams can join one by one."),
     ("Do we need this if only one team uses AI?", "Probably not yet. Good logging and a budget alert may be enough. The gateway becomes useful when a second or third team starts.")],
    "AI governance and AI cost control", f'''<section class="case" id="work"><div class="wrap"><h2>Watch requests go through an AI hub</h2>
<p class="lead">Choose a request and see what the hub checks before an AI model answers.</p>{extra.DEMO}</div></section>''' + extra.CALC)

service_page(
    "/systems-integration/", "Salesforce, Planview and OutSystems",
    "Salesforce, Planview and OutSystems Integration | Malaysia",
    "I connect Salesforce, Planview and OutSystems with your finance, support and delivery systems, so nobody types the same data twice. Based in Kuala Lumpur.",
    "Salesforce, Planview and OutSystems, connected to the rest of your business",
    "I have experience with all three. I connect them with your other systems, so your people type something once and every system has it.",
    ["Your team types the same customer into two or three systems.",
     "Two reports show different numbers, and nobody knows which one is right.",
     "Project managers update Planview by hand at the end of every week.",
     "A deal is won in Salesforce, but finance hears about it days later.",
     "An old connection stops working, and you find out from a customer."],
    [("Salesforce", "When a customer or a won deal is saved in Salesforce, the right record is created in finance, support and your own software."),
     ("Planview", "Progress from the tools your teams use every day, such as Azure DevOps, goes into Planview. Leaders see the real status without asking for it."),
     ("OutSystems", "Apps built in OutSystems read and save data in your main systems through secure connections, with no second copy to look after."),
     ("Approvals and daily steps", "With Power Automate or Azure Logic Apps, a request goes to the right manager and the systems are updated after the decision."),
     ("AI where it helps", "AI can read an email or a document, take out the details and prepare the record. A person approves it before it is saved."),
     ("Errors you can see", "Every transfer is recorded. If one fails, it is tried again, and your team gets an alert with the reason.")],
    """<p><strong>Business systems.</strong> I have worked with Salesforce, Planview and OutSystems. On a call I can show you how I would connect them in your company.</p>
<p><strong>US payroll.</strong> I led the work that connected the payroll systems of large companies to a financial product.</p>
<p><strong>AI agent for internal requests.</strong> I directed the delivery of an agent that completes approvals and lookups across several systems.</p>""",
    [("Do we have to replace our current systems?", "No. The systems stay as they are, and I connect them. If an old system has no connection of its own, I can usually add one."),
     ("How do we start?", "With one connection that saves time every day, such as new customers from Salesforce to finance. When it works well, we add the next one."),
     ("Is our data safe?", "Each connection gets only the access it needs. Passwords and keys are stored in a secure vault, and every transfer is recorded."),
     ("Can our own team look after it later?", "Yes. I write down how it works and train your team, so they can change it without me.")],
    "Salesforce, Planview and OutSystems integration")

service_page(
    "/dotnet-azure-modernisation/", ".NET and Azure modernisation",
    ".NET Modernisation and Azure Migration | Consultant Malaysia",
    ".NET and Azure consultant in Kuala Lumpur. Move legacy ASP.NET systems to modern .NET and Azure step by step, without stopping the business. 13+ years in .NET.",
    "Move your old .NET system to Azure without stopping the business",
    "I have worked with .NET for 13+ years. I know why old systems are hard to change, and how to replace them in safe, small steps.",
    ["A small change takes weeks, because nobody is sure what it will break.",
     "Releases happen at night, by hand, with everyone waiting.",
     "The system runs on an old .NET Framework version or an ageing server.",
     "Only one or two people understand the important parts.",
     "You moved to Azure, but the bill grew and the speed did not."],
    [("A clear look at what you have", "I review the code, database, hosting and release process, then write down the main risks in plain language."),
     ("Step-by-step replacement", "We move one part at a time to modern .NET, while the old system keeps running beside it. A full rewrite is rarely the safest choice."),
     ("Azure set up properly", "Service Bus, Functions, Key Vault, Cosmos DB or SQL, defined as code with Bicep or Terraform so it can be rebuilt."),
     ("Safe releases without surprises", "Automatic builds, tests and approvals from development to production."),
     ("Microservices only where they help", "Splitting a system adds work. I recommend it only when it solves a real problem, such as teams that wait for each other to release."),
     ("Ready for AI later", "Clean APIs and organised data, so AI features can be added without another rebuild.")],
    """<p><strong>Global logistics platforms.</strong> I led teams on .NET and Angular products, owned the Azure platform, and designed the release pipeline from feature branch to production with approval gates.</p>
<p><strong>US healthcare software.</strong> I owned the architecture for regulated systems and wrote standards used across the company.</p>
<p><strong>US payroll integrations.</strong> I led enterprise payroll integrations built on ASP.NET Core and Angular.</p>""",
    [("Should we rewrite or migrate?", "In most cases, migrate step by step. A full rewrite takes a long time before it gives you anything, and the old system keeps changing meanwhile."),
     ("How long does it take?", "It depends on size and risk. The first review should be short, and the first moved part should be small enough to prove the approach."),
     ("Can we stay on our own servers?", "Yes. Modern .NET runs on Windows and Linux servers as well as in Azure. We can modernise first and decide on the cloud later."),
     ("Do you also write code?", "Yes. I lead teams, and I am still hands-on with .NET, Angular and Azure.")],
    ".NET modernisation and Azure migration")

# ------------------------------------------------------------------ hire page
JOBS = [
    ("Technical Manager", "AI and web products, Kuala Lumpur", "Feb 2026 to present", "Lead 20+ developers in three squads through tech leads. Own architecture, delivery, hiring and Azure cost."),
    ("Technical Lead", "AI and web products, Kuala Lumpur", "Nov 2025 to Feb 2026", "Led project teams delivering AI and web products. Promoted to Technical Manager."),
    ("Technical Lead", "Global logistics company, Kuala Lumpur", "Sep 2022 to Oct 2025", "Led teams on global logistics platforms. Delivered AI route planning and RAG search. Owned the Azure platform."),
    ("Senior Software Engineer and Lead", "Payroll technology company, remote (US)", "2019 to 2022", "Led enterprise payroll integrations. Set coding standards and the review process."),
    ("Senior Software Engineer, AI/ML", "University of Malaya", "Dec 2018 to Sep 2019", "Built face and emotion recognition APIs, chatbots and sentiment analysis."),
    ("Software Architect", "US healthcare software company, Islamabad", "2016 to 2018", "Owned architecture for US healthcare software. Wrote company-wide standards."),
    ("Software Engineer", "Software companies", "2013 to 2016", "Built web applications and APIs in ASP.NET and SQL Server."),
]
HIRE_FAQ = [
    ("Which roles are you interested in?", "Engineering Manager, Technical Manager, Solution Architect, AI Architect and Senior or Lead .NET roles."),
    ("Where can you work?", "I am based in Kuala Lumpur. On-site, hybrid and remote are all fine."),
    ("Are you still hands-on?", "Yes. I manage people and delivery, and I also design architecture and review code."),
    ("How large are the teams you lead?", "I lead 20+ developers in three squads, working through their tech leads."),
]
hire = f"""
<section class="hero sub"><div class="wrap split"><div><p class="crumb"><a href="/">Home</a> / Hire me</p>
<h1>Engineering manager and solution architect in Kuala Lumpur</h1>
<p class="lead">For companies that need someone to lead the team, own the architecture and still understand the code.</p>
<p class="acts"><a class="btn" href="{CV}" download data-ev="cv-download">Download my CV</a> <a class="btn line" href="{CAL}" target="_blank" rel="noopener" data-ev="book-call-hire">Book a call</a></p></div>
<dl class="facts"><div><dt>Experience</dt><dd>13+ years</dd></div><div><dt>Team today</dt><dd>20+ developers, three squads</dd></div><div><dt>Main stack</dt><dd>.NET, Angular, Azure, Azure OpenAI</dd></div><div><dt>Business systems</dt><dd>Salesforce, Planview, OutSystems</dd></div><div><dt>Industries</dt><dd>Logistics, payroll, healthcare</dd></div><div><dt>Based in</dt><dd>Kuala Lumpur, Malaysia</dd></div></dl></div></section>
<section><div class="wrap"><h2>What I can take off your hands</h2><div class="blocks">
<div><h3>A team that needs direction</h3><p>Clear product ownership, KPIs, a roadmap and a weekly scrum of scrums with tech leads.</p></div>
<div><h3>Architecture nobody owns</h3><p>Shared standards and build-or-buy decisions, explained to both engineers and executives.</p></div>
<div><h3>AI that needs a responsible owner</h3><p>RAG, agents and AI platforms with testing, access control and cost limits.</p></div>
</div></div></section>
<section class="tint"><div class="wrap narrow"><h2>Experience</h2><ol class="jobs">{''.join(f'<li><p class="when">{d}</p><div><h3>{r}</h3><p class="co">{c}</p><p>{t}</p></div></li>' for r, c, d, t in JOBS)}</ol>
<p><a class="more" href="{CV}" download data-ev="cv-download-2">Download the full CV (PDF)</a></p></div></section>
<section><div class="wrap narrow"><h2>Skills</h2><dl class="skills">
<div><dt>Leadership</dt><dd>Hiring, mentoring, performance reviews, roadmaps, Agile and Scrum, budgets, stakeholder management</dd></div>
<div><dt>Architecture</dt><dd>Solution architecture, microservices, event-driven design, CQRS, multi-tenant security, API integration</dd></div>
<div><dt>AI</dt><dd>RAG, Azure OpenAI, Azure AI Foundry, AI agents, Copilot Studio, Azure Machine Learning, vector search</dd></div>
<div><dt>Development</dt><dd>C#, .NET, ASP.NET Core, Angular, React, TypeScript, SQL Server, Cosmos DB, Redis</dd></div>
<div><dt>Cloud and DevOps</dt><dd>Microsoft Azure, Azure DevOps, GitHub Actions, Docker, Kubernetes, Bicep, Terraform</dd></div>
<div><dt>Business systems</dt><dd>Salesforce, Planview, OutSystems, Power Automate, Logic Apps, payroll and HR integrations</dd></div>
<div><dt>Education</dt><dd>MPhil/MS Computer Science, Arid Agriculture University. BS Computer Science, University of the Punjab. PhD coursework, University of Malaya</dd></div>
</dl></div></section>
<section class="faq"><div class="wrap narrow"><h2>Questions recruiters ask</h2>{faq_html(HIRE_FAQ)}</div></section>
{contact("hiring", "Tell me about the role", "Send the job title, location and what the team needs. I usually reply within a day.")}"""
page("/hire/", "Engineering Manager, Solution Architect Malaysia | Zain Tahir",
     "Technical Manager and Solution Architect in Kuala Lumpur. 13+ years in .NET, Azure and AI, leading 20+ developers. See experience and download the CV.",
     hire, HIRE_FAQ, "Hire me")


page("/ai-readiness-check/", "AI Readiness Check | Is Your AI Project Ready to Launch?",
     "Free one-minute AI readiness check. Answer six questions about your AI project and see what to fix first before real users. No email needed.",
     extra.READY + contact(), None, "Free AI check")

page("/projects/", f"{projects.COUNT} AI, .NET and Azure Projects | Zain Abbas Tahir",
     "Projects by Zain Abbas Tahir: AI assistants, document search, forecasting, payroll and healthcare integration, cloud platforms and business software.",
     f'''<section class="hero sub"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Projects</p><h1>{projects.COUNT} projects, from AI to payroll</h1><p class="lead">What each one does, in one sentence. Ask me about any of them on a call.</p></div></section>
{projects.projects_html()}{contact()}''', None, "Projects")

cards = "".join(f'<a href="/guides/{g[0]}/"><h2>{g[1]}</h2><p>{escape(g[3])}</p></a>' for g in extra.GUIDES)
page("/guides/", "Guides on AI, .NET and Azure for Business | Zain Abbas Tahir",
     "Short, practical guides on taking AI to production, controlling AI cost and modernising .NET systems, by a Technical Manager in Kuala Lumpur.",
     f'<section class="hero sub"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Guides</p><h1>Short guides for people who must make it work</h1><p class="lead">Plain language, one question each.</p></div></section><section><div class="wrap narrow guidelist">{cards}</div></section>', None, "Guides")
for slug, h1, title, desc, lead, text, href, link in extra.GUIDES:
    url = f"/guides/{slug}/"
    body = f'''<section class="hero sub"><div class="wrap"><p class="crumb"><a href="/">Home</a> / <a href="/guides/">Guides</a></p><h1>{h1}</h1><p class="lead">{lead}</p></div></section>
<article class="prose"><div class="wrap narrow">{text}<p class="act"><a class="btn dark" href="{href}">{link}</a></p></div></article>
{contact()}'''
    page(url, title, desc, body, None, h1, more={"@type": "Article", "headline": h1, "description": desc, "datePublished": PUBLISHED, "dateModified": TODAY,
         "image": BASE + "/assets/share.png", "author": {"@id": BASE + "/#zain"}, "mainEntityOfPage": BASE + url})


def simple(h, p):
    return f'<section class="hero sub"><div class="wrap"><h1>{h}</h1><p class="lead">{p}</p><p class="acts"><a class="btn" href="/">Go to the home page</a></p></div></section>'


page("/privacy/", "What this site records | Zain Abbas Tahir", "What zainabbastahir.com records about a visit, why, and for how long.",
     '<section class="hero sub"><div class="wrap"><h1>What this site records about a visit</h1><p class="lead">I want to know what people find useful here. I do not try to find out who you are.</p></div></section>' + extra.PRIVACY, index=False)
page("/thanks/", "Message sent | Zain Abbas Tahir", "Your message was sent.",
     simple("Thank you, your message was sent", "I usually reply within a day."), index=False)
page("/404.html", "Page not found | Zain Abbas Tahir", "This page does not exist.",
     simple("This page does not exist", "The link may be old. You can start again from the home page."), index=False)

urls = ["/", "/ai-consultant-malaysia/", "/ai-governance-cost-control/", "/dotnet-azure-modernisation/", "/systems-integration/", "/projects/", "/hire/",
        "/ai-readiness-check/", "/guides/"] + [f"/guides/{g[0]}/" for g in extra.GUIDES]
(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
(OUT / "_headers").write_text("""/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
/site.js
  Cache-Control: public, max-age=31536000, immutable
/assets/*
  Cache-Control: public, max-age=604800
""", encoding="utf-8")
(ROOT / "film" / "assets").mkdir(parents=True, exist_ok=True)
shutil.copy(OUT / "assets/portrait.json", ROOT / "film" / "assets" / "portrait.json")
print("built", len(urls) + 2, "pages")
