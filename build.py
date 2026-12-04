import os, json, html
R = os.path.dirname(os.path.abspath(__file__)); S = R + "/site"
os.makedirs(S + "/projects", exist_ok=True); os.makedirs(S + "/img", exist_ok=True)
CFG = json.load(open(R + "/site.config.json"))
RESUME = os.path.exists(S + "/Riya_Aranake_Resume.pdf")
def img(n): return os.path.exists(f"{S}/img/{n}")
e = html.escape

NAV = [("Home", "/"), ("Internships", "/internships.html"), ("Projects", "/projects.html"),
       ("About", "/about.html"), ("Beyond Work", "/beyond-work.html"), ("Let\u2019s Connect", "/lets-connect.html")]
RB = '<a class="btn" href="/Riya_Aranake_Resume.pdf" download>Download Resume \u2193</a>' if RESUME else ""

def page(path, title, desc, active, body):
    nav = "".join(f'<a href="{u}"{" aria-current=page" if u == active else ""}>{n}</a>' for n, u in NAV)
    foot = "".join(f'<a href="{u}">{n}</a>' for n, u in NAV)
    out = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css"></head><body>
<header><div class="wrap bar"><a class="logo" href="/">Riya.<i>\u2726</i></a><nav id="nav">{nav}</nav>
<div class="rt">{RB}<button id="mb" aria-label="Menu" aria-expanded="false">\u2630</button></div></div></header>
<main>{body}</main>
<footer><div class="wrap"><div class="fg"><div><a class="logo" href="/">Riya.<i>\u2726</i></a><p>Builder, business thinker and people person.</p></div>
<div class="fl">{foot}</div></div><p class="sm">\u00a9 2026 Riya Aranake \u00b7 I think. I build. I connect.</p></div></footer>
<script src="/site.js"></script></body></html>'''
    p = S + path
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(out)

def frame(name, label, cls=""):
    if img(name): return f'<img class="ph {cls}" src="/img/{name}" alt="{e(label)}" loading="lazy">'
    return f'<div class="ph ghost {cls}" role="img" aria-label="{e(label)}"><span>{e(label[:1])}</span></div>'

# ---------- DATA (content source: Portfolio.docx + approved brief) ----------
INTERN = [
 dict(co="Cummins India Limited", role="Corporate Responsibility", when="May\u201926 \u2013 June\u201926", loc="",
  tag="Sustainability strategy", stat="20+ initiatives proposed",
  resp=["Evaluated BRSR, UN SDGs and existing corporate responsibility initiatives.", "Identified opportunities to strengthen and scale corporate responsibility efforts."],
  ach=["Proposed 20+ initiatives aligned with strategic priorities and sustainability objectives.", "Designed 10+ campaign assets: posters, stickers and concept notes."],
  key="Turned framework analysis into scalable recommendations and campaign material."),
 dict(co="Wakefit Innovation Limited", role="Retail Sales Intern", when="May\u201925 \u2013 July\u201925", loc="Pune",
  tag="D2C home & sleep brand", stat="\u20b958L+ vs \u20b955L target",
  resp=["Converted walk-in customers across high-value furniture and mattress categories.", "Ran customer consultations, tailored recommendations and billing."],
  ach=["\u20b920.5L+ in sales revenue and a \u20b91.42L single-day sale.", "\u20b958L+ against a \u20b955L booster-sales target, supporting the store\u2019s rise to Rank 2 in Pune."],
  key="Consultative selling improved conversion and repeat purchase."),
 dict(co="Janwani NGO", role="Social Sector Intern \u2014 Solid Waste Management", when="May\u201924 \u2013 July\u201924", loc="Pune",
  tag="Waste segregation research", stat="55+ stakeholders engaged",
  resp=["Engaged 55+ stakeholders across PMC, SWaCH, Janwani and slum communities.", "Executed 10+ project activities, including household mapping and awareness for the Zero Garbage project."],
  ach=["Identified 4 waste segregation triggers using design thinking, empathy mapping and consumer behaviour insights.", "Translated household insights into targeted awareness initiatives."],
  key="Learned to ground community programmes in behavioural insight."),
]
ANUBHAV = dict(co="Anubhav (startup)", role="Research and Networking Intern", when="March\u201924 \u2013 August\u201924", loc="", tag="Research & networking", stat="Research \u00b7 Surveys",
  resp=["Contributed to survey design and data collection; analysed responses for actionable insights.", "Engaged students and stakeholders to gather feedback and support networking initiatives."],
  ach=["Collaborated with marketing and social media teams on research-driven activities and pricing-strategy discussions."], key="Research with cross-functional teams.")
if CFG.get("show_anubhav"): INTERN.append(ANUBHAV)

PROJ = [
 dict(slug="rythmic-beats", cat="Product \u00b7 Web App", title="Rythmic Beats", when="Oct\u201926 \u2013 Present",
  desc="A browser-based multitrack music-mixing app I conceived, built and launched for dance performers. Upload up to five tracks, trim segments, arrange them on a timeline, add crossfades and export a performance-ready mix, backed by a credit-based wallet and Dodo Payments.",
  links=[("Visit rythmicbeats.me", "https://www.rythmicbeats.me/")] + ([("Product Hunt launch", CFG["product_hunt"])] if CFG.get("product_hunt") else []),
  S=[("Project overview", ["Rythmic Beats is a browser-based multitrack music-mixing application: users upload tracks, trim audio segments, create seamless transitions with crossfades and volume automation, and export performance-ready mixes."]),
   ("The problem", ["Dance performers, particularly school and college students, work with several songs when preparing for performances. A polished mix means selecting portions of different songs, getting timestamps right, sequencing tracks, creating smooth transitions and previewing the result.", "The goal: make this simpler, more accessible and manageable in one place."]),
   ("My approach", ["Bring essential audio-editing into a single workflow so performers can build custom mixes without complicated editing software."]),
   ("Product and features", ["Upload & organise: up to five MP3 or WAV tracks.", "Trim & customise: select timestamps and the portions to include.", "Arrange & transition: multitrack timeline with fade-in, fade-out and crossfades.", "Preview & export: refine the arrangement, then export as MP3 or WAV."]),
   ("Business model", ["A credit-based wallet lets users buy credits for completed exports. I worked on integrating Dodo Payments for in-app purchases and connecting payments to the wallet, thinking through payments, credit allocation and export-related transactions."]),
   ("My contribution and execution", ["Product conceptualisation and feature prioritisation.", "User journey and interface planning.", "Audio-editing workflow development.", "Backend and database integration.", "Payment gateway and wallet integration.", "Business model and monetisation planning."]),
   ("Key learnings", ["Building a product is not just developing features; it is understanding a problem, creating a useful solution and thinking through the entire experience around it. The work strengthened product thinking, feature prioritisation, technical coordination and monetisation."])]),
 dict(slug="eikcai", cat="Startup \u00b7 Founder\u2019s Office", title="EIKCAI", when="",
  desc="A startup in astro and demi-fine jewellery where I worked in the Founder\u2019s Office across sourcing, customer success and operations: 50+ customer interactions, \u20b930K+ in offline sales and coordination with 30+ vendors.",
  links=[],
  S=[("Overview", ["EIKCAI is a startup in astro and demi-fine jewellery. My role was in the Founder\u2019s Office."]),
   ("My contribution", ["Sourcing, customer success and operations.", "Coordinated with 30+ vendors.", "Handled 50+ customer interactions."]),
   ("Outcomes", ["\u20b930K+ in offline sales."])]),
 dict(slug="make-in-india", cat="Strategy \u00b7 Systems Thinking", title="Make in India", when="Sep\u201925 \u2013 Dec\u201925",
  desc="A group strategy project examining why India\u2019s manufacturing push has fallen short of its ambitions. We mapped infrastructure, FDI, policy and workforce factors with systems-thinking tools and tested interventions with a KANE simulation.",
  links=[],
  S=[("Project overview", ["Launched in 2014, Make in India aimed to make India a global manufacturing hub by attracting investment, generating employment and strengthening domestic capabilities. As a group project we looked at why it struggled to meet those ambitions and which interconnected factors drive its performance."]),
   ("The problem", ["We examined the gap between intended objectives and outcomes across infrastructure and industrial capacity, FDI dependence, policy implementation, workforce development, domestic institutional capability, and employment and MSME participation.", "Central problem: weak manufacturing growth and poor integration across the manufacturing ecosystem."]),
   ("Systems-thinking approach", ["Entity relationship diagram: government, manufacturing sectors, foreign institutions, infrastructure and domestic stakeholders.", "Fishbone analysis: key entities and contributing factors behind weak growth.", "Influence diagram: infrastructure provisioning, policy churn, energy consumption, workforce participation and investment.", "Systems archetype: Shifting the Burden, between FDI-led growth and domestic infrastructure."]),
   ("Frameworks and scenarios", ["The 7S framework from a policy perspective (survival, stability, strength, sustainability, shanti) and the stages of ignorance, ambiguity and action.", "KANE simulation compared the system before and after four interventions: infrastructure provisioning, production incentive effectiveness, administrative process efficiency, and working people and workforce development."]),
   ("Findings", ["The simulation indicated improvements across the modelled attributes after the interventions, pointing to stronger domestic capability, administrative efficiency, skilled talent and infrastructure.", "Caveat: results depend on simulation assumptions, and the 12-year dataset limits long-term conclusions."]),
   ("Key learnings", ["Seemingly independent factors influence one another, isolated fixes rarely solve structural problems, and frameworks support integrated decisions. Look beyond symptoms to the system behind an outcome."])]),
 dict(slug="concorde", cat="Strategic Business Analysis", title="Concorde", when="Oct\u201925",
  desc="A strategic look at supersonic commercial aviation: Concorde\u2019s technology, premium positioning, noise and regulatory hurdles, and the economics behind its commercial retirement, framed around innovation, viability and sustainability.",
  links=[],
  S=[("Project overview", ["The project followed Concorde, one of the most ambitious developments in commercial aviation, to understand how supersonic technology changed air travel and what commercial, operational and regulatory challenges surrounded it."]),
   ("The technology", ["Flight speed regimes (subsonic, transonic, supersonic, hypersonic) and what made Concorde technologically distinct."]),
   ("Business and market positioning", ["Premium positioning: a differentiated passenger experience, a business-class offering and an exclusive private-travel proposition."]),
   ("Regulatory and operational challenges", ["Aircraft noise, regulatory restrictions and the debate over airport access, including the controversy around access to the US market."]),
   ("Commercial viability and retirement", ["Declining passenger revenue, rising maintenance costs and the difficulty of sustaining a highly specialised aircraft."]),
   ("Sustainability perspective", ["Connected the story to environmental sustainability, resilient communities and the wider impact of technological progress."]),
   ("Key learnings", ["Innovation alone does not guarantee commercial success; technology must be balanced with customer demand, operating economics, regulation and environmental responsibility."])]),
]

def btn(t, u, alt=False): return f'<a class="btn{" alt" if alt else ""}" href="{u}">{t}</a>'
def arrow(t, u): return f'<a class="lk" href="{u}">{t} \u2192</a>'
def stack(items): return "".join(f"<li>{e(i)}</li>" for i in items)

# ---------- HOME ----------
def exp_card(x): return f'<article class="card"><span class="eyebrow">{e(x["when"])}</span><h3>{e(x["co"])}</h3><p class="role">{e(x["role"])}</p><p class="stat">{e(x["stat"])}</p></article>'
def proj_row(p, i=0):
    links = f'<a class="btn" href="/projects/{p["slug"]}.html">Read Case Study \u2192</a>'
    return f'''<article class="proj"><div>{frame("proj-"+p["slug"]+".jpg", p["title"])}</div>
<div class="pt"><span class="eyebrow">{e(p["cat"])}</span><h3>{e(p["title"])}</h3><p>{e(p["desc"])}</p>{links}</div></article>'''

home = f'''
<section class="hero wrap"><div><span class="eyebrow">Builder \u00b7 Business thinker \u00b7 People person</span>
<h1>Hi, I\u2019m <em>Riya.</em></h1><p class="lead">A builder at heart, a people person by nature, and a creator in many forms.</p>
<div class="cta">{btn("Explore My Journey \u2192", "/internships.html")}{btn("View Projects", "/projects.html", True)}</div></div>
<div class="collage">{frame("riya.jpg", "Riya", "arch")}</div></section>
<section class="band"><div class="wrap"><span class="eyebrow gold">Who I am</span><h2>I think, build, and <em>connect.</em></h2>
<div class="g3">
<article class="pill"><h3>Think</h3><p>Strategic thinking, curiosity, business understanding and problem-solving.</p></article>
<article class="pill"><h3>Build</h3><p>Initiative, ownership, entrepreneurship and execution.</p></article>
<article class="pill"><h3>Connect</h3><p>Communication, collaboration, stakeholder engagement and people skills.</p></article></div></div></section>
<section class="wrap sec"><span class="eyebrow">Education</span><h2>Foundations in Business, Strategy &amp; Leadership</h2>
<div class="g2"><article class="card"><span class="eyebrow">2026 \u2013 present</span><h3>Masters\u2019 Union</h3><p>PGP in Technology &amp; Business Management, Young Leaders Cohort.</p></article>
<article class="card"><span class="eyebrow">2023 \u2013 2026</span><h3>TAPMI</h3><p>BBA \u00b7 CGPA 8.4/10 \u00b7 Rank 22/189. Co-convenor, TAPMI Sustainability Committee.</p></article></div></section>
<section class="wrap sec"><span class="eyebrow">Experience</span><h2>Hands-On Ownership Across Teams</h2>
<div class="g3">{"".join(exp_card(x) for x in INTERN)}</div><p class="more">{arrow("Explore all internships", "/internships.html")}</p></section>
<section class="wrap sec"><span class="eyebrow">Featured projects</span><h2>Things I\u2019ve Built &amp; Analysed</h2>
{"".join(proj_row(p) for p in PROJ)}<p class="more">{arrow("See all projects", "/projects.html")}</p></section>
<section class="wrap sec"><div class="split"><div><span class="eyebrow">Beyond work</span><h2>Dance, photography and good conversations.</h2><p>The interests that keep me curious, alongside the work.</p>{arrow("Explore Beyond Work", "/beyond-work.html")}</div>
<div class="g3 mini"><div class="card">Dance</div><div class="card">Photography</div><div class="card">People &amp; conversations</div></div></div></section>
<section class="band close"><div class="wrap"><h2>Good things begin with <em>good conversations.</em></h2>{btn("Let\u2019s Connect \u2192", "/lets-connect.html")}</div></section>'''
page("/index.html", "Riya Aranake \u2014 Builder, Business Thinker, Connector", "Portfolio of Riya Aranake: business, strategy, Founder\u2019s Office experience, product building and case studies.", "/", home)

# ---------- INTERNSHIPS ----------
def tl(x):
    meta = " \u00b7 ".join(v for v in [x["when"], x["loc"]] if v)
    return f'''<article class="card tl"><div class="tlh"><div><h2>{e(x["co"])}</h2><p class="role">{e(x["role"])}</p></div><span class="chip">{e(meta)}</span></div>
<div class="g2"><div><h4>Responsibilities</h4><ul>{stack(x["resp"])}</ul></div><div><h4>Achievements</h4><ul>{stack(x["ach"])}</ul></div></div>
<p class="key"><b>Key contribution:</b> {e(x["key"])}</p></article>'''
page("/internships.html", "Internships & Field Experience \u2014 Riya Aranake", "Retail sales, social-sector research and corporate responsibility experience.", "/internships.html",
 f'<section class="wrap ph1"><span class="eyebrow">Experience</span><h1>Internships &amp; <em>Field Experience.</em></h1><p class="lead">Learning through execution, stakeholder engagement and real-world projects.</p></section><section class="wrap sec tlw">{"".join(tl(x) for x in INTERN)}</section>')

# ---------- PROJECTS + CASE STUDIES ----------
page("/projects.html", "Projects \u2014 Riya Aranake", "Product building, startup operations and strategy case studies.", "/projects.html",
 f'<section class="wrap ph1"><span class="eyebrow">Selected work</span><h1>Projects &amp; <em>Case Studies.</em></h1><p class="lead">What I built, what I analysed, and what I learned.</p></section><section class="wrap sec">{"".join(proj_row(p) for p in PROJ)}</section>')
for p in PROJ:
    secs = "".join(f'<section class="cs"><h2>{e(h)}</h2>' + ("<ul>"+stack(b)+"</ul>" if len(b) > 1 and all(len(t) < 140 for t in b) else "".join(f"<p>{e(t)}</p>" for t in b)) + "</section>" for h, b in p["S"])
    ln = "".join(btn(t + " \u2197", u) for t, u in p["links"])
    page(f'/projects/{p["slug"]}.html', f'{p["title"]} \u2014 Case Study | Riya Aranake', p["desc"][:150], "/projects.html",
     f'<section class="wrap ph1 narrow"><a class="lk" href="/projects.html">\u2190 Back to projects</a><span class="eyebrow">{e(p["cat"])}{" \u00b7 "+e(p["when"]) if p["when"] else ""}</span><h1>{e(p["title"])}</h1><p class="lead">{e(p["desc"])}</p><div class="cta">{ln}</div></section><div class="wrap narrow">{frame("proj-"+p["slug"]+".jpg", p["title"], "wide")}{secs}<p class="more">{arrow("All projects", "/projects.html")}</p></div>')

# ---------- ABOUT ----------
BR = [("Strategic Thinking", "Mapped Make in India\u2019s manufacturing challenges with systems-thinking frameworks."),
 ("Ownership", "Conceived, built and launched Rythmic Beats end to end."),
 ("Problem Solving", "Identified 4 waste segregation triggers at Janwani using design thinking and empathy mapping."),
 ("Communication", "Consultative selling at Wakefit: \u20b958L+ against a \u20b955L target."),
 ("Stakeholder Management", "Engaged 55+ stakeholders across PMC, SWaCH, Janwani and communities."),
 ("Cross-functional Collaboration", "Coordinated with 30+ vendors and customers in EIKCAI\u2019s Founder\u2019s Office."),
 ("0\u20131 Execution", "Took Rythmic Beats from idea to a live product with payments and a wallet."),
 ("Business Operations", "Sourcing, customer success and operations at EIKCAI.")]
page("/about.html", "About \u2014 Riya Aranake", "Education, mindset and strengths of Riya Aranake.", "/about.html",
 f'''<section class="wrap ph1"><span class="eyebrow">About</span><h1>The Person Behind the <em>Ambition.</em></h1><p class="lead">Business student and builder with experience in entrepreneurship, Founder\u2019s Office, customer operations, corporate responsibility and social impact.</p></section>
<section class="wrap sec"><h2>Education</h2><div class="g2"><article class="card"><h3>Masters\u2019 Union</h3><p>PGP in Technology &amp; Business Management, Young Leaders Cohort (2026 \u2013 present).</p></article>
<article class="card"><h3>TAPMI</h3><p>BBA (2023 \u2013 2026) \u00b7 CGPA 8.4/10 \u00b7 Rank 22/189 \u00b7 Co-convenor, TAPMI Sustainability Committee.</p></article></div></section>
<section class="band"><div class="wrap"><h2>What I Bring <em>to the Table.</em></h2><div class="g4">{"".join(f'<article class="pill"><h3>{e(a)}</h3><p>{e(b)}</p></article>' for a, b in BR)}</div></div></section>
<section class="wrap sec"><div class="split"><div><h2>Interests</h2><p>Dance, photography, creativity and meeting people.</p></div><div>{arrow("Beyond Work", "/beyond-work.html")}</div></div></section>''')

# ---------- BEYOND WORK ----------
def gal():
    g = sorted(f for f in os.listdir(S + "/img") if f.startswith("gallery-"))
    return '<div class="g3 gal">' + "".join(f'<img class="ph" src="/img/{f}" alt="Photograph by Riya" loading="lazy">' for f in g) + "</div>" if g else ""
page("/beyond-work.html", "Beyond Work \u2014 Riya Aranake", "Dance, photography and conversations.", "/beyond-work.html",
 f'''<section class="wrap ph1"><span class="eyebrow">Beyond work</span><h1>Because Life Happens <em>Beyond the Workdesk.</em></h1></section>
<section class="wrap sec g3"><article class="card"><h3>Dance</h3><p>Classical dance and performance, and the reason Rythmic Beats exists.</p></article>
<article class="card"><h3>Photography</h3><p>Noticing light, framing and small human moments.</p></article>
<article class="card"><h3>People &amp; Conversations</h3><p>Meeting people, exchanging ideas and exploring new experiences.</p></article></section>
<section class="wrap sec">{gal()}</section>''')

# ---------- CONNECT ----------
em = CFG.get("email", "")
rows = "".join(f'<a class="card" href="{u}"><span class="eyebrow">{l}</span><br>{e(v)}</a>' for l, v, u in
  [("Email", em, f"mailto:{em}")] * bool(em) + [("LinkedIn", "LinkedIn", CFG["linkedin"])] * bool(CFG.get("linkedin")) + [("Instagram", "Instagram", CFG["instagram"])] * bool(CFG.get("instagram")))
form = f'''<form class="card" action="mailto:{em}" method="post" enctype="text/plain"><label>Name<input name="name" required></label><label>Email<input type="email" name="email" required></label>
<label>Message<textarea name="message" rows="5" required></textarea></label><button class="btn" type="submit">Send Message</button></form>''' if em else ""
page("/lets-connect.html", "Let\u2019s Connect \u2014 Riya Aranake", "Get in touch with Riya Aranake.", "/lets-connect.html",
 f'<section class="wrap ph1"><span class="eyebrow">Get in touch</span><h1>Have an Idea? <em>Let\u2019s Talk.</em></h1></section><section class="wrap sec split"><div class="stk">{rows}</div>{form}</section>')

open(S + "/vercel.json", "w").write('{"cleanUrls":false}')
print("built", len(os.listdir(S)), "items; resume:", RESUME)
