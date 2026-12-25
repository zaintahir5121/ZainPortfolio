"""All projects (from the earlier website) and the systems Zain connects."""

# name, what it does, result or None, technology
GROUPS = [
    ("ai", "AI for daily work", [
        ("Central AI hub", "One controlled way for several software teams to use AI, with limits, safety checks and a record of each request.", None, ".NET 8, Azure OpenAI, SQL Server, Service Bus"),
        ("AI compliance review platform", "Reads policy documents, marks what is missing and writes a first audit report for a person to check.", None, "Azure OpenAI, RAG, .NET Core"),
        ("Operations report generator", "Collects live data and writes the operations reports that analysts used to put together by hand.", None, "Azure OpenAI, Cosmos DB"),
        ("Document chat", "Staff ask a question and get the answer from thousands of PDFs, Word files and reports.", None, "RAG, Azure AI Search, Azure OpenAI, Angular"),
        ("Customer support assistant", "Answers common questions day and night, using the full history of the conversation.", None, "RAG, Azure OpenAI"),
        ("Internal AI agents", "Several agents plan a task, use the right tools and finish approvals, lookups and handoffs between systems.", None, "Copilot Studio, Azure OpenAI"),
        ("Contract risk analyser", "Compares each clause with the company's approved wording, scores the risk and suggests changes for the lawyer to accept or reject.", None, "Azure OpenAI, RAG, .NET Core"),
        ("Invoice reader", "Reads supplier invoices in different layouts, picks out each line and marks differences before anything is paid.", None, "Document AI, .NET Core, Azure"),
        ("Voice assistant in three languages", "Staff speak in English, Malay or German and hear the answer in their own language.", None, "Azure Speech, RAG"),
        ("Sales and lead assistant", "Scores new leads, drafts a personal message and sends good leads to the CRM.", None, "Azure OpenAI, CRM APIs, Angular"),
    ]),
    ("data", "Data and prediction", [
        ("Delivery route planning", "Changes delivery routes when traffic or vehicle space changes, to save fuel and arrive on time.", None, "Azure AI, microservices, .NET Core"),
        ("Demand and churn forecasting", "Forecasts demand, shows which customers may leave and puts both in live dashboards.", None, "Azure Machine Learning, Data Factory, Power BI"),
        ("Customer feedback dashboard", "Collects feedback from email, reviews and social media, and shows how customers feel over time.", None, "Python, Power BI, Azure"),
        ("Performance monitoring", "Finds slowdowns early and recommends or applies a fix before users complain.", None, "Azure Machine Learning, Application Insights, Power BI"),
        ("Anomaly detection", "Watches transactions and systems, and sends an alert when something looks wrong.", None, "Azure Monitor, Python, .NET"),
        ("Data cleaning pipeline", "Checks, corrects and removes duplicate data before it reaches reports and AI models.", None, "Azure Data Factory, Python, SQL"),
        ("Adaptive learning platform", "Scores each answer and chooses the next lesson for each learner.", None, "Python, machine learning, Angular"),
    ]),
    ("cloud", "Cloud and integration", [
        ("US healthcare enrolment service", "Moved insurance enrolment files (EDI 834) from local servers to a shared cloud product for many clients.", None, "ASP.NET, multi-tenant SaaS"),
        ("US payroll integrations", "Connected enterprise payroll systems to a US financial product.", None, ".NET Core, REST APIs, SQL Server"),
        ("Live sensor data hub", "Receives data from thousands of field devices and shows it on live dashboards with alerts.", None, "Azure Event Hubs, Service Bus"),
        ("Delivery dashboard for leaders", "Shows progress, risk and blocked work across six teams, straight from Azure DevOps and Git.", None, "Azure DevOps API, Angular, Power BI"),
    ]),
    ("apps", "Business software", [
        ("Document management system", "Stores documents for many companies, with roles, PDF viewing, sharing by email and WhatsApp, and a full history.", None, ".NET Core, Azure, Angular"),
        ("Face recognition login", "Lets staff sign in without a password, and checks that a real person is there.", None, "Python, .NET, machine learning"),
        ("Point of sale", "Handles sales, stock, barcodes, customer debt and reports for shops.", None, "C#, WinForms, SQL Server"),
        ("Short links with statistics", "Creates short web links and shows clicks and locations.", None, ".NET Core MVC"),
    ]),
    ("research", "Machine learning and research", [
        ("Disease risk predictor", "Uses a patient's medical history to estimate risk, so a clinician can look earlier.", None, "Python, machine learning"),
        ("Automatic translator", "Translates between several languages and keeps the context.", None, "Python, deep learning"),
        ("Image and text classifier", "Sorts pictures and text, and turns a series of images into a short video.", None, "Python, TensorFlow"),
        ("Food recognition", "Recognises food in photos, with only a small set of training pictures.", None, "Python, transfer learning"),
        ("Blockchain records for AI decisions", "Research on keeping a record of AI decisions that nobody can change later.", None, "Python, blockchain"),
        ("Pattern finder", "Finds links between items and customers that can suggest what to offer next.", None, "Python, graph analytics"),
    ]),
]
COUNT = sum(len(g[2]) for g in GROUPS)

# system, example of what can move
SYSTEMS = [
    ("Salesforce", "A new customer in Salesforce is also created in your finance and support systems."),
    ("Planview", "Progress from your team's task tool, such as Azure DevOps, shows in Planview without manual updates."),
    ("OutSystems", "Apps built in OutSystems read and save data in your main systems, through secure connections."),
    ("Power Automate and Logic Apps", "A request goes to the right manager, and the system is updated after the decision."),
    ("Payroll and HR systems", "A new employee is entered once, and payroll receives the same details."),
    ("Your own older software", "I add a secure connection (an API), so new tools can work with it before you replace it."),
]


def systems_html():
    rows = "".join(f'<li><b>{n}</b><i aria-hidden="true"><em></em></i><span>{t}</span></li>' for n, t in SYSTEMS)
    return f'''<section class="systems" id="integrations"><div class="wrap"><h2>I connect Salesforce, Planview and OutSystems</h2>
<p class="lead">I have experience with all three, and I connect them with your other systems. Your people type something once, and every system has it. Some examples:</p>
<ul class="wires">{rows}</ul><p class="act"><a class="btn dark" href="#contact" data-prefill="I would like to connect these systems: " data-ev="systems-contact">Tell me which systems to connect</a> <a href="/systems-integration/" data-ev="systems-page">How I connect systems</a></p></div></section>'''


PHOTOS = [
    ("team", 800, 600, "A large group of colleagues in an office", "Our team in the office"),
    ("workshop", 800, 450, "Colleagues around a table with paper plans", "A planning workshop"),
]


def teams_html():
    pics = "".join(f'<figure><span><img src="/assets/{f}.webp" width="{w}" height="{h}" loading="lazy" alt="{a}"></span><figcaption>{c}</figcaption></figure>' for f, w, h, a, c in PHOTOS)
    return f'''<section class="teams" id="teams"><div class="wrap"><h2>Good software needs a good team</h2><div class="pics">{pics}</div></div></section>'''


def projects_html():
    jump = "".join(f'<a href="#{i}">{g} <span>{len(p)}</span></a>' for i, g, p in GROUPS)
    out = ""
    for i, g, items in GROUPS:
        rows = "".join(f'<li><h3>{n}</h3>{f"<strong>{r}</strong>" if r else ""}<p>{t}</p><small>{k}</small></li>' for n, t, r, k in items)
        out += f'<section class="pgroup" id="{i}"><div class="wrap"><h2>{g}</h2><ul>{rows}</ul></div></section>'
    return f'<nav class="jump" aria-label="Project groups"><div class="wrap">{jump}</div></nav>{out}'
