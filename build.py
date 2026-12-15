import os, json, html, re
R = os.path.dirname(os.path.abspath(__file__)); S = R + "/site"
os.makedirs(S + "/projects", exist_ok=True); os.makedirs(S + "/img", exist_ok=True)
open(S+"/img/.gitkeep","w").close()
CFG = json.load(open(R + "/site.config.json"))
RESUME = os.path.exists(S + "/Riya_Aranake_Resume.pdf")
def img(n): return os.path.exists(f"{S}/img/{n}")
e = html.escape

NAV = [("Home", "/home.html"), ("Internships", "/internships.html"), ("Projects", "/projects.html"),
       ("Leadership", "/leadership.html"), ("Beyond Work", "/beyond-work.html"), ("About", "/about.html"), ("Let\u2019s Connect", "/lets-connect.html")]
SITE = "https://riya-aranake-portfolio-pi.vercel.app"
RB = '<a class="btn" href="/Riya_Aranake_Resume.pdf" download>Download Resume \u2193</a>' if RESUME else ""

FX = (f'<a href="mailto:{CFG["email"]}">{CFG["email"]}</a>' if CFG.get("email") else "") + ('<a href="/Riya_Aranake_Resume.pdf" download>Download Resume \u2193</a>' if RESUME else "")
def page(path, title, desc, active, body):
    def _a(n, u, cls=""): return f'<a href="{u}"{" aria-current=page" if u == active else ""}{cls}>{n}</a>'
    GROUPS = [("Home", "/home.html", []), ("Experience", "/internships.html", [("Internships", "/internships.html"), ("Leadership", "/leadership.html")]),
              ("Projects", "/projects.html", []), ("About", "/about.html", [("About me", "/about.html"), ("Beyond Work", "/beyond-work.html")]),
              ("Let\u2019s Connect", "/lets-connect.html", [])]
    nav = ""
    for n, u, kids in GROUPS:
        if not kids: nav += _a(n, u)
        else:
            on = any(k == active for _, k in kids)
            nav += f'<div class="dd"><a href="{u}"{" aria-current=page" if on else ""}>{n} <i aria-hidden="true">\u25be</i></a><div class="ddm">' + "".join(_a(kn, ku) for kn, ku in kids) + '</div></div>'
    nav += ('<a class="nr" href="/Riya_Aranake_Resume.pdf" download>Download Resume \u2193</a>' if RESUME else "")
    foot = "".join(f'<a href="{u}">{n}</a>' for n, u in NAV)
    out = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:site_name" content="Riya Aranake"><meta property="og:url" content="{SITE}{path if path != '/index.html' else '/'}"><meta property="og:image" content="{SITE}/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}/img/og.jpg"><meta name="theme-color" content="#F4EDE0"><link rel="canonical" href="{SITE}{path if path != '/index.html' else '/'}"><link rel="icon" type="image/png" href="/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=block" rel="stylesheet"><link rel="stylesheet" href="/style.css"></head><body>
<header><div class="wrap bar"><a class="logo logo-img" href="/home.html" aria-label="Riya Aranake \u2014 Home"><img src="/img/logo-riya-aranake.png" alt="Riya Aranake" width="640" height="163"></a><nav id="nav">{nav}</nav>
<div class="rt">{RB}<button id="mb" aria-label="Menu" aria-expanded="false">\u2630</button></div></div></header>
<main>{body}</main>
<footer><div class="wrap"><div class="fg"><div><a class="logo" href="/home.html">Riya.<i>\u2726</i></a><p>Builder, business thinker and people person.</p></div>
<div class="fl">{foot}{FX}</div></div><p class="sm">\u00a9 2026 Riya Aranake \u00b7 Think \u2022 Build \u2022 Connect</p></div></footer>
<button id="top" type="button" aria-label="Back to top">\u2191</button><div id="sp" aria-hidden="true"></div><script src="/site.js"></script><script defer src="/_vercel/insights/script.js"></script></body></html>'''
    p = S + path
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(out)

def vid(slug, label):
    # Optional case-study video: if img/<slug>-video.mp4 exists it replaces the placeholder frame.
    if not os.path.exists(f"{S}/img/{slug}-video.mp4"): return ""
    return (f'<div class="vid"><video controls preload="metadata" playsinline aria-label="{e(label)} case study video">'
            f'<source src="/img/{slug}-video.mp4" type="video/mp4">Your browser does not support embedded video.</video></div>')

def frame(name, label, cls=""):
    # Placeholder always renders; a real image at /img/<name> covers it automatically (no code change, no rebuild).
    st = ""
    if img(name) and "arch" not in cls and "polsq" not in cls and "nat" not in cls:  # real photo present: match the frame to the photo's shape (clamped) so people are not cropped
        from PIL import Image
        w, h = Image.open(f"{S}/img/{name}").size
        st = f' style="aspect-ratio:{min(max(w / h, 4 / 3), 2.0):.3f}"'
    if img(name) and "nat" in cls:
        from PIL import Image
        w, h = Image.open(f"{S}/img/{name}").size
        st = f' style="aspect-ratio:{w}/{h}"'
    return (f'<div class="ph ghost {cls}"{st} role="img" aria-label="{e(label)}"><span>{e(label[:1])}</span>'
            f'<img src="/img/{name}" alt="{e(label)}" loading="lazy" onerror="this.remove()"></div>')

# ---------- DATA (content source: Portfolio.docx + approved brief) ----------
INTERN = [
 dict(co="Wakefit Innovation Limited", role="Retail Sales Intern", when="May\u201925 \u2013 July\u201925", loc="Pune",
  tag="D2C home & sleep brand", stat="\u20b958L+ vs \u20b955L target",
  resp=["Converted walk-in customers across high-value furniture and mattress categories.", "Ran customer consultations, tailored recommendations and billing.", "Opened and set up the store daily, completing PAZO app checklists and arranging bedroom and living-area displays.", "Ran stock counts and barcode scans to match physical inventory with system data, and assisted with the cash-and-carry report.", "Worked with the Backoffice CRM and SAP (MB52) for customer registration and inventory tracking, and learned retail KPIs such as ASP, AOV and UPT."],
  ach=["\u20b920.5L+ in sales revenue and a \u20b91.42L single-day sale.", "\u20b958L+ against a \u20b955L booster-sales target, supporting the store\u2019s rise to Rank 2 in Pune."],
  key="I learned that people buy when they feel listened to, not pushed. Asking first and recommending second turned walk-ins into buyers, and many came back."),
 dict(co="Janwani NGO", role="Social Sector Intern \u2014 Solid Waste Management", when="May\u201924 \u2013 July\u201924", loc="Pune",
  tag="Waste segregation research", stat="55+ stakeholders engaged",
  resp=["Engaged 55+ stakeholders across PMC, SWaCH, Janwani and slum communities.", "Executed 10+ project activities, including household mapping and awareness for the Zero Garbage project.", "Helped build the Kelewadi household survey: coded households, mapped the area on the ground and framed section-wise questions."],
  ach=["Identified 4 waste segregation triggers using design thinking, empathy mapping and consumer behaviour insights.", "Translated household insights into targeted awareness initiatives."],
  key="Fieldwork is nothing like office work: people only open up once they trust you. When residents did not want to be on camera, I switched to voice interviews, and consent forms helped us clear permission delays."),
]
ANUBHAV = dict(co="Anubhav", role="Research and Networking Intern", when="March\u201924 \u2013 August\u201924", loc="", tag="Startup \u00b7 Research & networking", stat="Research \u00b7 Survey design",
  resp=["Conducted research and contributed to survey design and data collection to generate actionable insights.", "Engaged students and stakeholders to gather feedback, strengthen participation and support networking initiatives."],
  ach=["Analysed participant responses to identify insights and brainstorm ideas for improving initiative effectiveness.", "Collaborated with cross-functional teams across marketing and social media on research-driven activities and contributed to pricing strategy discussions."],
  key="Turned survey insights into ideas for improving how an early-stage initiative engages its participants.")
if CFG.get("show_anubhav"): INTERN.append(ANUBHAV)

PROJ = [
 dict(slug="rythmic-beats", cat="Product \u00b7 Web App", title="Rythmic Beats", when="Oct\u201926",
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
 dict(slug="cummins-india", cat="Live Project \u00b7 Corporate Responsibility", title="Cummins India Limited", when="May\u201926 \u2013 June\u201926",
  desc="A live corporate responsibility project with Cummins India Limited: evaluating BRSR, UN SDGs and existing initiatives, proposing 20+ initiatives and designing 10+ campaign assets.",
  links=[],
  S=[("Project overview", ["A live project with Cummins India Limited in corporate responsibility."]),
   ("My contribution", ["Evaluated BRSR, UN SDGs and existing corporate responsibility initiatives.", "Identified opportunities to strengthen and scale corporate responsibility efforts."]),
   ("Outcomes", ["Proposed 20+ initiatives aligned with strategic priorities and sustainability objectives.", "Designed 10+ campaign assets: posters, stickers and concept notes."]),
   ("Key contribution", ["Turned framework analysis into scalable recommendations and campaign material."])]),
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
def ic(n): return f'<span class="ms" aria-hidden="true">{n}</span>'
W1 = "M0,32 C320,72 720,0 1440,40 L1440,64 L0,64 Z"
W2 = "M0,40 C480,0 960,64 1440,24 L1440,64 L0,64 Z"
def wave(bg, fill, d): return f'<div class="wv" style="background:var(--{bg})" aria-hidden="true"><svg viewBox="0 0 1440 64" preserveAspectRatio="none"><path style="fill:var(--{fill})" d="{d}"/></svg></div>'
def band(inner, close=False):
    return wave("iv", "wine", W1) + f'<section class="band{" close" if close else ""}">{inner}</section>' + ("" if close else wave("wine", "iv", W2))
def polaroid(n, l, pos): return f'<figure class="pol {pos}">{frame(n, l, "sq polsq")}<figcaption>{l}</figcaption></figure>'
EI = ["work_history", "storefront", "diversity_1", "science"]
def exp_link(x, i=0):
    slug = re.sub(r"[^a-z0-9]+", "-", x["co"].split()[0].lower()).strip("-")
    return f'<a class="card xl" href="/internships.html#{slug}">{ic(EI[i % 4])}<span class="eyebrow">{e(x["when"])}</span><h3>{e(x["co"])}</h3><p class="role">{e(x["role"])}</p><p class="stat">{e(x["stat"])}</p><span class="lk">Read more \u2192</span></a>'
def exp_card(x, i=0): return f'<article class="card">{ic(EI[i % 4])}<span class="eyebrow">{e(x["when"])}</span><h3>{e(x["co"])}</h3><p class="role">{e(x["role"])}</p><p class="stat">{e(x["stat"])}</p></article>'
ONE = {"rythmic-beats": "A browser-based music-mixing web app for dance performers and creators.", "eikcai": "Founder\u2019s Office work at an astro and demi-fine jewellery startup."}
def proj_link(p):
    return f'<a class="card xl" href="/projects/{p["slug"]}.html"><span class="eyebrow">{e(p["cat"])}</span><h3>{e(p["title"])}</h3><p>{e(ONE.get(p["slug"], p["desc"][:90]))}</p><span class="lk">Read case study \u2192</span></a>'
def proj_row(p, i=0):
    return f'''<article class="proj"><div>{frame("proj-"+p["slug"]+".jpg", p["title"], "thumb" if img("proj-"+p["slug"]+".jpg") else "")}</div>
<div class="pt"><span class="eyebrow">{e(p["cat"])}</span><h3>{e(p["title"])}</h3><p>{e(p["desc"])}</p><a class="btn" href="/projects/{p["slug"]}.html">Read Case Study \u2192</a></div></article>'''
IDS = [("rocket_launch", "Builder", "Rythmic Beats"), ("lightbulb", "Strategic Thinker", "Systems & business analysis"), ("groups", "People Person", "55+ stakeholders engaged"), ("self_improvement", "Dancer \u0026 Athlete", "Kathak dancer \u00b7 Kho Kho")]
strip = "".join(f'<div class="idc">{ic(a)}<div><b>{e(b)}</b><small>{e(c)}</small></div></div>' for a, b, c in IDS)
pil = "".join(f'<article class="pill">{ic(i)}<h3>{t}</h3><p>{d}</p></article>' for i, t, d in [
 ("psychology", "Think", "Strategic thinking, curiosity, business understanding and problem-solving."),
 ("construction", "Build", "Initiative, ownership, entrepreneurship and execution."),
 ("diversity_3", "Connect", "Communication, collaboration, stakeholder engagement and people skills.")])
who = f'<div class="wrap two"><div><span class="eyebrow gold">Who I am</span><h2>I think, build, and <em>connect.</em></h2><p>Strategy, execution and people are the three threads running through my work.</p><a class="lk gl" href="/about.html">Read My Story \u2192</a></div><div class="g3">{pil}</div></div>'
bw = "".join(f'<div class="bwc{" off" if i == 1 else ""}">{frame(n, l, "tall polsq")}<span>{l}</span></div>' for i, (n, l) in enumerate([("beyond-dance.jpg", "Dance"), ("beyond-khokho.jpg", "Kho Kho")]))
close = '<div class="wrap"><span class="eyebrow gold">Let\u2019s Connect</span><h2>Good things begin with <em>good conversations.</em></h2><p class="lead">Always open to conversations about business, strategy, early-stage ventures and meaningful collaborations.</p>' + btn("Let\u2019s Connect \u2192", "/lets-connect.html") + '</div>'
MQ = "".join(f"<span>{x}</span>" for x in ['Founder, Rythmic Beats', '₹58L+ sales at Wakefit', '55+ stakeholders engaged', 'Kathak diploma', 'Kho Kho · National School Games', 'Inter-FRAT dance winner', 'Co-convenor, TAPMI Sustainability Committee', '30+ vendors negotiated'])
marq = f'<div class="mq" aria-label="Highlights"><div class="mqt">{MQ}{MQ}</div></div>'
home = f'''
<section class="hero wrap"><div><span class="eyebrow">Builder \u00b7 Business thinker \u00b7 People person</span>
<h1>Hi, I\u2019m <em>Riya.</em></h1><p class="lead hook">I build, experiment, and bring ideas to life <span class="sy">:)</span></p>
<svg class="brush" viewBox="0 0 200 12" aria-hidden="true"><path d="M2 9.5C52 3.5 130 2.5 198 6.5" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" fill="none"/></svg>
<div class="cta">{btn("Explore My Journey \u2192", "/internships.html")}{btn("View Projects", "/projects.html", True)}</div></div>
<div class="collage">{frame("riya.jpg", "Riya", "arch")}{polaroid("collage-ideas.jpg", "Building Ideas", "p1")}{polaroid("collage-dance.jpg", "Dance", "p2")}{polaroid("collage-lens.jpg", "Through My Lens", "p3")}</div>
<div class="strip">{strip}</div></section>
{marq}
{band(who)}
<section class="wrap sec"><span class="eyebrow">Education</span><h2>Where I Learned to Think, Lead &amp; <em>Build.</em></h2>
<div class="g2"><article class="card">{ic("school")}<span class="eyebrow">2026 \u2013 present</span><h3>Masters\u2019 Union</h3><p>PGP in Technology &amp; Business Management, Young Leaders Cohort \u00b7 Member, SEWA Club.</p></article>
<article class="card">{ic("account_balance")}<span class="eyebrow">2023 \u2013 2026</span><h3>TAPMI</h3><p>BBA \u00b7 CGPA 8.4/10 \u00b7 Rank 22/189. Co-convenor, TAPMI Sustainability Committee.</p></article></div></section>
<section class="tint"><div class="wrap sec"><span class="eyebrow">Experience</span><h2>Hands-On Ownership Across Teams</h2>
<div class="g2">{"".join(exp_link(x, i) for i, x in enumerate(INTERN[:2]))}</div><p class="more">{arrow("Explore all internships", "/internships.html")}</p></div></section>
<section class="wrap sec"><span class="eyebrow">Featured projects</span><h2>Things I\u2019ve Built &amp; Analysed</h2>
<div class="g2">{"".join(proj_link(p) for p in PROJ[:2])}</div><p class="more">{arrow("View all projects", "/projects.html")}</p</p></section>
<section class="tint"><div class="wrap sec split"><div><span class="eyebrow">Beyond work</span><h2>Because Life Happens Beyond the Workdesk.</h2><p>Dance and Kho Kho \u2014 the two things that keep me moving.</p>{arrow("Explore Beyond Work", "/beyond-work.html")}</div><div class="g3 bw b2">{bw}</div></div></section>
{band(close, True)}'''
page("/home.html", "Riya Aranake \u2014 Builder, Business Thinker, Connector", "Portfolio of Riya Aranake: business, strategy, Founder\u2019s Office experience, product building and case studies.", "/home.html", home)

# ---------- INTERNSHIPS ----------
II = ["apartment", "storefront", "volunteer_activism", "science"]
def tl(x, i=0):
    meta = " \u00b7 ".join(v for v in [x["when"], x["loc"]] if v)
    slug = re.sub(r"[^a-z0-9]+", "-", x["co"].split()[0].lower()).strip("-")
    return f'''<article id="{slug}" class="card tl n{i % 2}"><div class="tlh"><div class="tlt"><span class="tile">{ic(II[i % 4])}</span><div><h2>{e(x["co"])}</h2><p class="role">{e(x["role"])}</p></div></div><span class="chip">{ic("calendar_today")} {e(meta)}</span></div>
<div class="tlb"><div class="tlx"><div class="g2"><div><h4>Responsibilities</h4><ul>{stack(x["resp"])}</ul></div><div><h4>Achievements</h4><ul>{stack(x["ach"])}</ul></div></div>
<div class="key"><b>Key contribution</b><p>{e(x["key"])}</p></div></div>
<figure class="tlp">{frame("internship-"+slug+".jpg", "Photo", "nat" if slug=="anubhav" else "")}</figure></div></article>'''
page("/internships.html", "Internships & Field Experience \u2014 Riya Aranake", "Retail sales and social-sector research experience.", "/internships.html",
 f'<section class="wrap ph1"><span class="eyebrow">Professional experience</span><h1>Internships &amp; <em>Field Experience.</em></h1><p class="lead">Learning through execution, stakeholder engagement and real-world projects.</p></section><section class="wrap sec tlw"><span class="gh" aria-hidden="true"><img src="/img/ghungroo.png" alt="" width="134" height="107"></span>{"".join(tl(x, i) for i, x in enumerate(INTERN))}</section>')

# ---------- PROJECTS + CASE STUDIES ----------
def prow(p, i):
    if i in (1, 3): return band(f'<div class="wrap">{proj_row(p)}</div>')
    return f'<section class="wrap {"sec" if i != 2 else "sec2"}"><div class="pc{" t" if i > 1 else ""}">{proj_row(p)}</div></section>'
page("/projects.html", "Projects \u2014 Riya Aranake", "Product building, startup operations and strategy case studies.", "/projects.html",
 f'<section class="wrap ph1"><span class="eyebrow">Selected work</span><h1>Ventures, Strategy &amp; <em>Case Studies.</em></h1><p class="lead">What I built, what I analysed, and what I learned.</p></section>' + "".join(prow(p, i) for i, p in enumerate(PROJ)))
for p in PROJ:
    secs = ""
    for h, b in p["S"]:
        body = "<ul>" + stack(b) + "</ul>" if len(b) > 1 and all(len(t) < 140 for t in b) else "".join(f"<p>{e(t)}</p>" for t in b)
        secs += f'<section class="kl"><span class="eyebrow">{e(h)}</span><p>{e(b[0])}</p></section>' if h == "Key learnings" else f'<section class="cs"><h2>{e(h)}</h2><div>{body}</div></section>'
    ln = "".join(btn(t + " \u2197", u) for t, u in p["links"])
    page(f'/projects/{p["slug"]}.html', f'{p["title"]} \u2014 Case Study | Riya Aranake', p["desc"][:150], "/projects.html",
     f'<section class="wrap ph1 narrow"><a class="lk" href="/projects.html">\u2190 Back to Projects</a><span class="eyebrow db">{e(p["cat"])}{" \u00b7 "+e(p["when"]) if p["when"] else ""}</span><h1>{e(p["title"])}</h1><p class="lead">{e(p["desc"])}</p><div class="cta">{ln}</div></section><div class="wrap narrow">{vid(p["slug"], p["title"]) or frame("proj-"+p["slug"]+".jpg", p["title"], "wide")}{secs}<p class="more">{arrow("All projects", "/projects.html")}</p></div>')

# ---------- ABOUT ----------
BR = [("Strategic Thinking", "Mapped Make in India\u2019s manufacturing challenges with systems-thinking frameworks.", "psychology"),
 ("Ownership", "Conceived, built and launched Rythmic Beats end to end.", "flag"),
 ("Problem Solving", "Identified 4 waste segregation triggers at Janwani using design thinking and empathy mapping.", "extension"),
 ("Communication", "Consultative selling at Wakefit: \u20b958L+ against a \u20b955L target.", "forum"),
 ("Stakeholder Management", "Engaged 55+ stakeholders across PMC, SWaCH, Janwani and communities.", "handshake"),
 ("Cross-functional Collaboration", "Worked with marketing and social media teams at Anubhav, and coordinated 30+ vendors at EIKCAI.", "hub"),
 ("0\u20131 Execution", "Took Rythmic Beats from idea to a live product with payments and a wallet.", "rocket_launch"),
 ("Business Operations", "Sourcing, customer success and operations at EIKCAI.", "settings")]
MV = [("bolt", "Entrepreneurial mindset", "Taking ideas from concept to a live product, as with Rythmic Beats."),
 ("groups", "Leadership approach", "Co-convenor of the TAPMI Sustainability Committee."),
 ("forum", "Communication strengths", "Consultative selling at Wakefit and stakeholder engagement at Janwani."),
 ("explore", "Values & aspirations", "Curiosity, ownership and building useful things, growing as a business leader.")]
bring = f'<div class="wrap"><span class="eyebrow gold">Grounded strengths</span><h2>What I Bring <em>to the Table.</em></h2><div class="g4">{"".join(f"<article class=pill>{ic(i)}<h3>{e(a)}</h3><p>{e(b)}</p></article>" for a, b, i in BR)}</div></div>'
# ---------- LEADERSHIP ----------
LEAD = [
 dict(slug="sewa", org="SEWA Club, Masters\u2019 Union", role="Core Team Member", when="Present", loc="Gurugram", icon="diversity_3",
  pts=["Selected as a core team member to coordinate student-led initiatives and community engagement.", "Owned event communication and logistics: emails, WhatsApp messages, posters, post copy, attendance files and Google Forms."],
  lrn="Seva means service to the community, and it gave me more than I expected. At an event for acid attack survivors, hearing their stories sparked something in me. Not sympathy, and not quite self-motivation, but an inner push to do more with what I have."),
 dict(slug="google-frat", org="Google Fraternity, Masters\u2019 Union", role="Core Member", when="Present", loc="Gurugram", icon="groups",
  pts=["Core member of the Google fraternity at Masters\u2019 Union.", "Won the Duo Dance category at the Inter-FRAT Competition (Sep\u201926), representing the fraternity.", "Choreographed the performance in three days: chose the song, coordinated with my partner, then taught and coordinated the other groups."],
  lrn="When you stop chasing the reward and keep doing the work well, it comes back bigger. That is how we won."),
 dict(slug="scot", org="Sustainability Committee of TAPMI (SCOT)", role="Co-convenor", when="Feb\u201924 \u2013 Apr\u201926", loc="Bengaluru", icon="eco",
  pts=["Led end-to-end execution of SustainShikhar 2.0, coordinating a 30-member cross-functional team across 5 events.", "Coordinated with stakeholders, vendors and founders to deliver the events."],
  lrn="Leadership means getting things done through people: managing vendors, speaking professionally with founders and keeping a team moving. Marketing was the hardest part, because many people find sustainability vague and are not convinced by it. I learned to sell an idea people do not yet believe in."),
 dict(slug="vso", org="Voluntary Social Organization (VSO)", role="Social Impact", when="Aug\u201923 \u2013 Apr\u201926", loc="", icon="volunteer_activism",
  pts=["Supported stakeholder engagement for 50+ visually impaired students through the Happy Festival.", "Organised and led street-mob performances during Utsaav to drive public awareness and engagement."],
  lrn="The Happy Festival changed what happiness means to me. We get stressed over petty things, and the visually impaired students showed me what real happiness looks like. Teaching in government schools and visiting old-age homes exposed me to ground-level challenges and taught me to stay rooted in my community."),
]
ACH = [
 ("emoji_events", "Sep\u201926", "Won the Duo Dance category at the Inter-FRAT Competition at Masters\u2019 Union, representing the Google fraternity."),
 ("school", "Jan\u201926", "Awarded the \u20b937,500 Dr. Ramdas Pai Merit Scholarship; ranked 22nd among 189 students in the BBA programme."),
 ("grade", "Nov\u201925", "Achieved a perfect score (100/100) in the Sales Internship Course among a cohort of 189 students."),
 ("military_tech", "Jan\u201925", "Ranked 3rd in the Social Internship Course (91/100) among 189 students, earning an Outstanding Performance Award."),
 ("groups", "Aug\u201924", "Represented TAPMI as a delegate at the Young Leaders\u2019 Summit, Vista 2024, hosted by IIM Bangalore."),
]
CERT = [
 ("McKinsey Forward Exchange Program", "McKinsey & Company", "Dec\u201925", "Used SMART problem statements and structured, hypothesis-led estimation to analyse business case scenarios."),
 ("Fundamentals of Digital Marketing", "Google Digital Garage", "May\u201923", "Built foundations in SEO, social media marketing, content marketing and digital analytics."),
]
def lgo(x):
    import os
    f=f"{S}/img/logo-{x['slug']}.png"
    if os.path.exists(f): return f'<span class="tile tilelogo"><img src="/img/logo-{x["slug"]}.png" alt="{e(x["org"])} logo" width="84" height="84"></span>'
    return f'<span class="tile">{ic(x["icon"])}</span>'
def ld_card(x):
    meta = " \u00b7 ".join(v for v in [x["when"], x["loc"]] if v)
    return f'''<article class="card ld"><div class="tlh"><div class="tlt">{lgo(x)}<div><h2>{e(x["org"])}</h2><p class="role">{e(x["role"])}</p></div></div><span class="chip">{ic("calendar_today")} {e(meta)}</span></div>
<div class="ldb"><div class="ldt"><ul>{stack(x["pts"])}</ul>{("<p class=lrn><b>What I learned</b>"+e(x["lrn"])+"</p>") if x.get("lrn") else ""}</div><div class="ldp">{frame("leadership-"+x["slug"]+"-1.jpg", "Photo", "")}{frame("leadership-"+x["slug"]+"-2.jpg", "Photo", "")}</div></div></article>'''
def ach_card(a): return f'<article class="card ac">{ic(a[0])}<span class="eyebrow">{e(a[1])}</span><p>{e(a[2])}</p></article>'
def cert_card(c): return f'<article class="card ac">{ic("workspace_premium")}<span class="eyebrow">{e(c[2])}</span><h3>{e(c[0])}</h3><p class="role">{e(c[1])}</p><p>{e(c[3])}</p></article>'
page("/leadership.html", "Leadership & Achievements \u2014 Riya Aranake", "Leadership roles, positions of responsibility, awards and certifications of Riya Aranake.", "/leadership.html",
 f'<section class="wrap ph1"><span class="eyebrow">Leadership &amp; recognition</span><h1>Leading Teams, <em>Earning Trust.</em></h1><p class="lead">Positions of responsibility, awards and recognition across TAPMI and Masters\u2019 Union.</p></section>'
 f'<section class="wrap sec" style="padding-bottom:8px"><span class="eyebrow">Positions of responsibility</span><h2>Leadership &amp; Community</h2></section><section class="wrap sec tlw ldw" style="padding-top:20px"><span class="gh" aria-hidden="true"><img src="/img/ghungroo.png" alt="" width="134" height="107"></span>{"".join(ld_card(x) for x in LEAD)}</section>'
 f'<section class="tint"><div class="wrap sec"><span class="eyebrow">Recognition</span><h2>Achievements &amp; Awards</h2><div class="g3 acg">{"".join(ach_card(a) for a in ACH)}</div></div></section>'
 f'<section class="wrap sec"><span class="eyebrow">Learning</span><h2>Certifications</h2><div class="g3 acg cg">{"".join(cert_card(c) for c in CERT)}</div></section>')

page("/about.html", "About \u2014 Riya Aranake", "Education, mindset and strengths of Riya Aranake.", "/about.html",
 f'''<section class="wrap ph1 two2"><div><span class="eyebrow">About me</span><h1>The Person Behind the <em>Ambition.</em></h1><p class="lead">Business student and builder with experience in entrepreneurship, Founder\u2019s Office, customer operations, corporate responsibility and social impact.</p></div><div>{frame("riya-about.jpg", "Riya", "arch")}</div></section>
<section class="wrap sec"><h2>Education</h2><div class="g2"><article class="card">{ic("school")}<h3>Masters\u2019 Union</h3><p>PGP in Technology &amp; Business Management, Young Leaders Cohort (2026 \u2013 present).</p></article>
<article class="card">{ic("account_balance")}<h3>TAPMI</h3><p>BBA (2023 \u2013 2026) \u00b7 CGPA 8.4/10 \u00b7 Rank 22/189 \u00b7 Co-convenor, TAPMI Sustainability Committee.</p></article></div>
<div class="g4 mv">{"".join(f"<article class=card>{ic(i)}<h3>{e(a)}</h3><p>{e(b)}</p></article>" for i, a, b in MV)}</div></section>
{band(bring)}
<section class="wrap sec int"><span class="eyebrow">Beyond the resume</span><h2>The part of me that doesn\u2019t fit <em>on a CV.</em></h2><p class="lead">Two things I\u2019d never trade for a free weekend. Tap in to see the stage, the court and the story behind them.</p>
<div class="g2 intg"><a class="icard ik" href="/beyond-work.html#dance"><img class="dsym" src="/img/dance-symbol.png" alt="" aria-hidden="true"><span class="ict"><span class="eyebrow gold">01 \u00b7 Movement</span><h3>Dance</h3><p>Classical-trained, stage-tested. It\u2019s the reason Rythmic Beats exists.</p><b>Click to explore more \u2192</b></span></a>
<a class="icard ik" href="/beyond-work.html#kho-kho"><img class="dsym kk" src="/img/khokho-symbol.png" alt="" aria-hidden="true"><span class="ict"><span class="eyebrow gold">02 \u00b7 On the field</span><h3>Kho Kho</h3><p>Represented CBSE at the 65th National School Games \u2014 speed, strategy, and trusting your team.</p><b>Click to explore more \u2192</b></span></a></div></section>''')

# ---------- BEYOND WORK ----------
def pf(n, l, cap, rot, fc="sq"): return f'<figure class="pol st {rot}">{frame(n, l, fc)}<figcaption>{cap}</figcaption></figure>'
def bart(k, t, txt, media, flip=False, tint=False, extra=""):
    return f'<article id="{re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")}" class="bwa{" flip" if flip else ""}{" pc" if tint else ""}"><div class="bwm">{media}</div><div><span class="eyebrow">{k}</span><h2>{t}</h2><p>{txt}</p>{extra}</div></article>'
def gal():
    n = 0
    while img(f"gallery-{n + 1:02d}.jpg"): n += 1
    total = max(6, n)
    wides = [1, 3][:(-n) % 3]  # wide photos (spanning two columns) keep every row full
    return '<div class="g3 gal">' + "".join(frame(f"gallery-{i:02d}.jpg", "Photograph", "sq" + (" w2" if i in wides else "")) for i in range(1, total + 1)) + "</div>"
DI = CFG.get("dance_instagram", ""); YT = CFG.get("youtube", "")
DANCE_X = '<blockquote class="bwq">\u201cI don\u2019t see dance as a hobby, or even just a passion. It defines who I am. Without dance, Riya as a person would be incomplete.\u201d</blockquote>' + \
  '<p class="bwl">' + (f'<a class="btn" href="{DI}" target="_blank" rel="noopener">Follow my dance page on Instagram \u2197</a>' if DI else "") + '</p>'
page("/beyond-work.html", "Beyond Work \u2014 Riya Aranake", "Dance and Kho Kho \u2014 the personal side of Riya Aranake.", "/beyond-work.html",
 f'''<section class="wrap ph1"><span class="eyebrow">Personal side</span><h1>Because Life Happens <em>Beyond the Workdesk.</em></h1><p class="lead">The interests that keep me curious, expressive and grounded.</p></section>
<section class="wrap sec bws">{bart("01 \u00b7 Movement", "Dance", "Dance is not a hobby for me. It is who I am. Trained in classical dance and a performer on many stages, I have spent years finding myself in rhythm, expression and discipline \u2014 and it is also the reason Rythmic Beats exists.", pf("beyond-dance-1.jpg", "Dance", "On stage", "r1") + pf("beyond-dance-2.jpg", "Dance", "Rhythm &amp; discipline", "r2"), extra=DANCE_X)}
{bart("02 \u00b7 On the field", "Kho Kho", "I play Kho Kho, a fast, strategic team sport that keeps me agile, alert and in sync with my team.", pf("beyond-khokho-1.jpg", "Kho Kho", "65th National School Games · Kho-Kho U17", "r3", "nat"), True, True)}
</section>
<section class="wrap sec"><span class="eyebrow">Gallery</span><h2>Moments</h2>{gal()}</section>''')

# ---------- CONNECT ----------
em, li, ig, ep = (CFG.get(k, "") for k in ("email", "linkedin", "instagram", "form_endpoint"))
def cc(icon, label, val, url, ext=False):
    return f'<a class="card cc" href="{url}"{" target=_blank rel=noopener" if ext else ""}>{ic(icon)}<span class="eyebrow">{label}</span><b>{e(val)}</b></a>'
rows = (cc("mail", "Email", em, f"mailto:{em}") if em else "") + (cc("work", "LinkedIn", li.replace("https://www.", ""), li, True) if li else "") + (cc("photo_camera", "Instagram", ig.rstrip("/").split("/")[-1], ig, True) if ig else "")
if ep:
    form = f'''<form class="card" id="cf" action="{e(ep)}" method="post" data-email="{e(em)}"><h2>Send a Note</h2><label>Your name<input name="name" required autocomplete="name"></label><label>Email address<input type="email" name="email" required autocomplete="email"></label>
<label>Topic<select name="topic"><option>Internship / Full-Time Opportunity</option><option>Project or Venture Collaboration</option><option>Rythmic Beats Inquiry</option><option>Coffee Chat / Networking</option><option>Other / General Inquiry</option></select></label>
<label>Message<textarea name="message" rows="5" required></textarea></label><input type="hidden" name="_subject" value="New message from your portfolio website"><input type="text" name="_gotcha" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<button class="btn" type="submit">Send Message \u2192</button><p id="cs" role="status" aria-live="polite"></p></form>'''
else:
    form = f'<div class="card"><h2>Send a Note</h2><p>The quickest way to reach me is email.</p><a class="btn" href="mailto:{em}?subject=Hello%20Riya">Write to me \u2192</a></div>' if em else ""
page("/lets-connect.html", "Let\u2019s Connect \u2014 Riya Aranake", "Get in touch with Riya Aranake.", "/lets-connect.html",
 f'<section class="wrap ph1"><span class="eyebrow">Get in touch</span><h1>Have an Idea? <em>Let\u2019s Talk.</em></h1><p class="lead">Whether it\u2019s a collaboration, an opportunity or a good conversation, I\u2019d love to hear from you.</p></section><section class="wrap sec split"><div class="stk">{rows}</div>{form}</section>')

open(S + "/vercel.json", "w").write('{"cleanUrls":false}')
print("built", len(os.listdir(S)), "items; resume:", RESUME)

_urls = ["/", "/home.html", "/internships.html", "/projects.html", "/leadership.html", "/beyond-work.html", "/about.html", "/lets-connect.html"] + [f"/projects/{f}" for f in sorted(os.listdir(S + "/projects")) if f.endswith(".html")]
open(S + "/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in _urls) + "</urlset>")
open(S + "/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")

# ---------- COVER (first page: click to open the portfolio) ----------
_cv = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Riya\u2019s Portfolio</title><meta name="description" content="Riya Aranake \u2014 portfolio of business, strategy, product building and people. Click to open."><meta property="og:title" content="Riya\u2019s Portfolio"><meta property="og:description" content="Builder \u00b7 Business thinker \u00b7 People person. Click to open."><meta property="og:type" content="website"><meta property="og:url" content="{SITE}/"><meta property="og:image" content="{SITE}/img/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}/img/og.jpg"><meta name="theme-color" content="#F4EDE0"><link rel="canonical" href="{SITE}/"><link rel="icon" type="image/png" href="/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet"><link rel="stylesheet" href="/style.css"></head>
<body class="cv"><a class="cvf" href="/home.html" id="cvgo" aria-label="Open Riya\u2019s portfolio"><div class="cvk">
<div class="cvp">{frame("riya.jpg", "Riya", "arch")}</div>
<div class="cvt"><span class="eyebrow">Welcome</span><h1>Riya\u2019s <em>Portfolio</em></h1><p class="lead">Builder \u00b7 Business thinker \u00b7 People person</p><span class="btn cvb">Open Portfolio \u2192</span><small>or click anywhere to enter</small></div></div></a>
<div class="cur cl" aria-hidden="true"></div><div class="cur cr" aria-hidden="true"></div>
<script>(function(){{var a=document.getElementById('cvgo'),go=false;a.addEventListener('click',function(e){{if(go)return;e.preventDefault();go=true;try{{sessionStorage.setItem('curtain','1')}}catch(x){{}}
if(matchMedia('(prefers-reduced-motion: reduce)').matches){{location.href='/home.html';return}}document.body.classList.add('shut');setTimeout(function(){{location.href='/home.html'}},850)}})}})();</script>
<script defer src="/_vercel/insights/script.js"></script></body></html>'''
open(S + "/index.html", "w", encoding="utf-8").write(_cv)
