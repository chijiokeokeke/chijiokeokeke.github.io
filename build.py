"""Generates the static pages in ./site. Run: python3 build.py"""
import hashlib, html, pathlib

OUT = pathlib.Path("/home/claude/site")
EMAIL = "cokeke01@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/c-okeke"
PLAY = "https://play.google.com/store/apps/dev?id=YOUR_DEVELOPER_ID"
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">')

def h(s): return hashlib.sha1(s.encode()).hexdigest()[:7]

def head(title, desc):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Chijioke Okeke">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#15161C">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="styles.css">
</head>
"""

PAGES = ["index.html", "chapter-1.html", "chapter-2.html", "chapter-3.html", "chapter-4.html"]
RAIL_LABELS = ["Prologue", "Chapter 1", "Chapter 2", "Chapter 3", "Chapter 4"]

def rail(pos, current=None):
    """pos: 0..4 = position in story; 5 = after the story (apps/contact/privacy)."""
    items = []
    for i, (p, lab) in enumerate(zip(PAGES, RAIL_LABELS)):
        cls = "here" if i == pos else ("done" if i < pos else "")
        cur = ' aria-current="page"' if i == pos else ""
        items.append(f'<li class="{cls}"><a href="{p}"{cur}><span class="sr">{lab}</span></a></li>')
    def link(href, label):
        c = ' aria-current="page"' if current == href else ""
        return f'<a href="{href}"{c}>{label}</a>'
    return f"""<a class="skip" href="#main">Skip to content</a>
<nav class="rail" aria-label="Site"><div class="wrap">
  <a class="me" href="index.html">Chijioke Okeke</a>
  <ol aria-label="Story progress">{''.join(items)}</ol>
  <div class="links">{link('contact.html','Contact')}</div>
</div></nav>
"""

FOOT = f"""<footer><div class="wrap">
  <span>© 2026 Chijioke Okeke</span>
  <nav aria-label="Footer">
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    <a href="{LINKEDIN}">LinkedIn</a>
    <a href="privacy.html">Privacy policy</a>
  </nav>
</div></footer>
</body>
</html>
"""

def nxt(href, small, strong, color):
    return f'<a class="next" href="{href}" style="--to:var(--{color})"><div class="wrap"><div><small>{small}</small><strong>{strong}</strong></div><span class="go">Continue reading</span></div></a>\n'

# ---------- architecture diagrams ----------
def box(x, y, label, sub, key=False, w=120):
    k = ' class="key"' if key else ""
    return (f'<rect{k} x="{x}" y="{y}" width="{w}" height="52" rx="6"/>'
            f'<text x="{x+12}" y="{y+22}">{html.escape(label)}</text><text class="sub" x="{x+12}" y="{y+38}">{html.escape(sub)}</text>')

def diagram(aria, boxes, paths, cap):
    body = "".join(box(*b) for b in boxes) + "".join(f'<path d="{p}"/>' for p in paths)
    return (f'<figure class="arch-fig"><svg class="arch" viewBox="0 0 430 230" role="img" aria-label="{html.escape(aria)}">{body}</svg>'
            f'<figcaption class="arch-cap">{cap}</figcaption></figure>')

D = {
 1: diagram("Sensors feed a microcontroller that drives relays; a GSM modem and a desktop control app connect it to people over SMS",
     [(5,20,"Sensors","voltage, temp"),(155,20,"Microcontroller","Embedded C, ASM",True),(305,20,"Relays","actuators"),
      (5,150,"Control app","VB.NET"),(155,150,"GSM modem","AT commands"),(305,150,"Phone","SMS")],
     ["M125 46 H155","M275 46 H305","M215 72 V150","M275 176 H305","M125 176 H155","M65 150 V110 H215"],
     "The shape of most systems in this chapter"),
 2: diagram("User devices connect through LTE, WiMAX or Wi-Fi access to a hotspot portal that handles sign-in and ads; billing middleware links it to the billing platform, with directory services behind the network",
     [(5,20,"User devices","phones, laptops"),(155,20,"Access network","LTE, WiMAX, Wi-Fi"),(305,20,"Hotspot portal","auth, ads",True),
      (5,150,"Directory","AD, DNS, DHCP"),(155,150,"Billing platform","rating, accounts"),(305,150,"Middleware","integration")],
     ["M125 46 H155","M275 46 H305","M365 72 V150","M305 176 H275","M215 72 V110 H65 V150"],
     "Access, identity and billing: the network as a product"),
 3: diagram("An on-premises virtualised data centre connects over a hybrid link to an AWS VPC with app and data tiers; security controls apply across both",
     [(5,20,"Data centre","VMware, virtualised"),(155,20,"Hybrid link","VPN, routing"),(305,20,"AWS VPC","cloud workloads",True),
      (5,150,"Security","hardening, VA"),(155,150,"Data tier","RDS, S3"),(305,150,"App tier","ELB, EC2")],
     ["M125 46 H155","M275 46 H305","M365 72 V150","M305 176 H275","M65 150 V72","M125 176 H155"],
     "Hybrid cloud, with security designed in at every layer"),
 4: diagram("Channels and partners call an API gateway in front of microservices on Kubernetes and OpenShift, which sit on core systems; a DevSecOps pipeline deploys the services and an MLOps and AI layer works through the gateway",
     [(5,20,"Channels","apps, partners"),(155,20,"API gateway","auth, metering",True),(305,20,"Microservices","K8s, OpenShift"),
      (5,150,"DevSecOps","GitOps, Ansible"),(155,150,"MLOps and AI","agents, models"),(305,150,"Core systems","modernised")],
     ["M125 46 H155","M275 46 H305","M365 72 V150","M125 176 H155","M65 150 V110 H340 V72","M215 150 V72"],
     "Platforms other teams build on"),
}

def chips(items): return '<ul class="chips">' + "".join(f"<li>{html.escape(i)}</li>" for i in items) + "</ul>"

def commits(rows):
    out = ['<ol class="commits">']
    for date, title, desc, stack in rows:
        out.append(f'<li class="commit"><p class="meta"><span class="h">{h(title)}</span>{date}</p>'
                   f'<h3>{title}</h3><p>{desc}</p>{chips(stack)}</li>')
    out.append("</ol>")
    return "\n".join(out)

CHAPTERS = {
 1: dict(slug="hello-hardware", years="2009–2014", title="Hardware, then software",
   toc="Embedded systems, SMS banking and voice recognition",
   intro="I started where the code meets the circuit: Assembly, Embedded C and Visual Basic .NET, writing software that switched relays, read sensors and talked over SMS.",
   prose=["In my early programming days, every project had a physical result. A light switched on, a reading came back, a message arrived on a phone.",
          "That habit stuck. I still judge software by whether it works in the real world, not just in the demo. By the end of this chapter I was building the business systems that companies run their back offices on."],
   log=[("2009","Industrial home automation over Ethernet","Full control and monitoring of a building through Ethernet and the AT-command protocol.",["VB.NET","Assembly","AT commands"]),
        ("2009","Smart voltage monitoring and control","A computerised system that watches supply voltage and acts on it automatically.",["VB.NET","Assembly"]),
        ("2009","Oil well log software","Tracks daily maintenance operations on oil wells, replacing paper logs.",["VB.NET"]),
        ("2010","Prototype SMS banking system","An embedded prototype that let users carry out banking transactions by text message.",["Embedded C","GSM"]),
        ("Apr 2010","SMS banking application","Turned the prototype into an application for carrying out banking transactions over SMS.",[".NET","SMS gateway"]),
        ("2013","Invoicing, expense, vendor and document management","Architected and developed a suite of back-office systems for business customers.",[".NET","SQL"]),
        ("Feb 2014","SMS report process control system","Monitors temperature and instrument status at a remote field site and sends reports to a central application.",["Embedded C","SMS"]),
        ("Mar 2014","Voice recognition control system","A voice-enabled control system spanning firmware and desktop software.",["Embedded C",".NET"])]),
 2: dict(slug="networks", years="2014–2017", title="Building for networks",
   toc="Hotspot apps, telecom billing and business software",
   intro="Next came networks: the infrastructure, identity and billing that turn connectivity into a product people pay for.",
   prose=["As Lead, IT Infrastructure and Software Engineering at Swift Network, I worked across both sides of a telecom operator: the systems that keep the network running, and the software that customers actually touch.",
          "This is where architecture became as important as code. A hotspot app is easy. Getting it to authenticate users, bill them correctly and survive a billing platform upgrade is the real work."],
   log=[("Oct 2014","Directory, network and server foundation","Installed and configured Active Directory, DNS, DHCP, NFS, SFTP, proxy, web and email servers across LAN and WLAN.",["Active Directory","Linux","Networking"]),
        ("2015","Enterprise software distribution","Built a system that pushes software updates automatically to every desktop and device on the network.",["Automation","Scripting"]),
        ("Jan 2016","Paid hotspot app for LTE and WiMAX","Developed and deployed a paid hotspot service app that runs on both LTE and WiMAX networks.",["Web","LTE","WiMAX"]),
        ("Apr 2016","Telecom billing infrastructure and security upgrade","Upgraded the network billing infrastructure and management systems, and hardened their security.",["Billing","Security"]),
        ("Jan 2017","Ad-funded free Wi-Fi","A free commercial hotspot service with a built-in ad module that serves ads to connected users at intervals.",["Web","Ad serving"]),
        ("Jun 2017","Accounting and business ERP for SMEs","An ERP for small businesses covering stock, vendors, sales agents, debits and credits.",[".NET","SQL"])]),
 3: dict(slug="cloud", years="2017–2021", title="Into the cloud",
   toc="AWS architecture, zero-downtime virtualisation and cyber defence",
   intro="As System Architect at Vodacom, I moved from building systems to designing how whole estates fit together, across data centres, cloud and security.",
   prose=["Hybrid cloud was the reality: workloads in our own data centres and on AWS, connected securely and run as one estate.",
          "Security stopped being a separate project. Hardened configurations, vulnerability assessment and cyber defence controls became part of every design. This is also when I earned my AWS, security and ethical hacking certifications."],
   log=[("Nov 2017","AWS cloud infrastructure architecture","Designed, set up and deployed multiple AWS environments using the full range of cloud services.",["AWS","Networking","Hybrid cloud"]),
        ("2017","Data centre virtualisation upgrade, zero downtime","Upgraded the virtualisation hosting and management infrastructure without taking services offline.",["VMware","Data centre"]),
        ("2018","Information security controls for cyber defence","Secure configurations for hardware, software and network devices, plus ongoing vulnerability assessment.",["Hardening","Vulnerability assessment","SIEM"])]),
 4: dict(slug="platforms", years="2021–now", title="Platforms, teams and AI",
   toc="Leading engineering for enterprise digital platforms",
   intro="Today I'm Head of Engineering for KPMG Nigeria's Digital Factory, leading the teams that build secure, scalable platforms and bring AI into production.",
   prose=["I joined KPMG Nigeria in Operations and IT Enablement, working on Open Banking, enterprise IT strategy and digital strategy. Now I lead engineering, and the work spans financial services, telecoms, energy and other regulated industries in Africa and beyond.",
          "The job is both strategic and hands-on. I set direction with executives, then stay close enough to the architecture and the pipelines to know it will hold up in production."],
   log=[("Now","Building and scaling engineering organisations","Leading and mentoring teams that deliver complex, mission-critical platforms for banks, energy companies and telecom operators.",["Engineering leadership","Agile delivery"]),
        ("Now","Open Banking and API productisation","Designing API products, integration architecture and the platforms that manage and secure them.",["Open API","API management","Integration"]),
        ("Now","Legacy to cloud-native","Modernising legacy systems into cloud-native microservices, and running large cloud migration programmes.",["Microservices","Kubernetes","OpenShift","Azure","AWS"]),
        ("Now","DevSecOps and GitOps","Embedding security, automated testing and GitOps into how software is built and shipped.",["Azure DevOps","GitOps","Ansible","Test automation"]),
        ("Now","Enterprise AI, from MLOps to agents","Taking AI from experiment to production value: MLOps optimisation, agentic AI workflows and secure AI pipelines.",["MLOps","Agentic AI","Responsible AI"]),
        ("Now","FinOps","Optimising cloud spend so platforms scale without the bill scaling with them.",["FinOps","Cost optimisation"])]),
}

COLORS = {1: "c1", 2: "c2", 3: "c3", 4: "c4"}

def write(name, text): (OUT / name).write_text(text)

# ---------- index ----------
toc = []
for n, c in CHAPTERS.items():
    toc.append(f'<li class="ch{n}"><a href="chapter-{n}.html"><span class="tag">v{n} {c["slug"]}</span><div><h2>{c["title"]}</h2><p>{c["toc"]}</p></div><span class="yrs">{c["years"]}</span></a></li>')
index = head("Chijioke Okeke — Software, architecture and engineering leadership",
             "Chijioke Okeke designs systems and writes the software that runs on them: from embedded systems in 2009 to cloud-native platforms and AI today. Head of Engineering, Nigeria.")
index += "<body>\n" + rail(0) + f"""<main id="main">
<header class="prologue"><div class="wrap">
  <p class="prompt">$ git log --reverse <b>chijioke-okeke</b></p>
  <h1>I design systems and write the software that runs on them.</h1>
  <p class="lede">Since 2009, from firmware and SMS gateways to cloud-native platforms and AI. Four chapters, oldest first.</p>
  <div class="who"><img class="avatar" src="me.jpg" alt="Chijioke Okeke" width="56" height="56"><div><strong>Chijioke Okeke</strong>Nigeria &nbsp;<a href="{LINKEDIN}">LinkedIn</a></div></div>
</div></header>
<section class="toc" aria-label="Chapters"><div class="wrap">
<ol>{''.join(toc)}</ol>
<p class="after">After the story: <a href="contact.html">how to reach me</a>.</p>
</div></section>
""" + nxt("chapter-1.html", "Start: chapter 1, 2009–2014", CHAPTERS[1]["title"], "c1") + """</main>
""" + FOOT
write("index.html", index)

# ---------- chapters ----------
for n, c in CHAPTERS.items():
    page = head(f"Chapter {n}: {c['title']} — Chijioke Okeke", f"{c['title']} ({c['years']}). {c['intro']}")
    page += f'<body class="ch{n}">\n' + rail(n)
    page += f"""<main id="main">
<header class="chapter-open"><div class="wrap chapter-grid">
  <div>
    <p class="tag">Chapter {n} &nbsp;v{n} {c['slug']} &nbsp;{c['years']}</p>
    <h1>{c['title']}</h1>
    <p class="intro">{c['intro']}</p>
  </div>
  {D[n]}
</div></header>
<section class="story"><div class="wrap">
  <div class="prose">{''.join(f'<p>{p}</p>' for p in c['prose'])}</div>
  <p class="kicker">Build log</p>
  {commits(c['log'])}
"""
    if n == 4:
        page += """  <p class="kicker">Toolbox</p>
  <div class="toolbox">
    <div><h3>Certifications</h3><ul class="list">
      <li>AWS Certified Solutions Architect – Professional</li><li>AWS Certified Security – Specialty</li>
      <li>Microsoft Certified: Azure DevOps Engineer Expert</li><li>Microsoft Certified: Azure Associate</li>
      <li>Certified Ethical Hacker, EC-Council</li><li>PECB ISO/IEC 27035 Lead Incident Manager</li>
      <li>API Penetration Testing, APIsec University</li><li>VMware Certified Professional – Data Center Virtualization</li>
      <li>Cisco CCNA (Routing and Switching)</li><li>Certified ScrumMaster</li></ul></div>
    <div><h3>Also</h3><ul class="list">
      <li>Enterprise Design Thinking, IBM</li><li>Big Data Specialist, IBM</li>
      <li>Google Project Management Professional</li><li>Automation Engineering, AETI</li>
      <li>Section4 Certified Strategist</li><li>ITIL Certified</li>
      <li>Outside work: good music, creating content, and mentoring young adults</li></ul></div>
  </div>
"""
    prev = "index.html" if n == 1 else f"chapter-{n-1}.html"
    prev_label = "Back to the prologue" if n == 1 else f"Back to chapter {n-1}"
    page += f'  <a class="prev" href="{prev}">{prev_label}</a>\n</div></section>\n'
    if n < 4:
        m = CHAPTERS[n+1]
        page += nxt(f"chapter-{n+1}.html", f"Next: chapter {n+1}, {m['years']}", m['title'], COLORS[n+1])
    else:
        page += nxt("contact.html", "Next: epilogue", "Let's build the future together", "c2")
    page += "</main>\n" + FOOT
    write(f"chapter-{n}.html", page)

# ---------- contact ----------
contact = head("Contact — Chijioke Okeke", "Contact Chijioke Okeke by email or LinkedIn.")
contact += '<body class="ch2">\n' + rail(5, "contact.html") + f"""<main id="main">
<header class="chapter-open plain"><div class="wrap chapter-grid"><div>
  <img class="portrait" src="me.jpg" alt="Chijioke Okeke" width="96" height="96">
  <p class="tag">Epilogue &nbsp;git commit -m "let's talk"</p>
  <h1>Let's build the future together</h1>
  <p class="intro">For partnerships, speaking, mentoring or anything else, email is the fastest way to reach me. I reply within two business days.</p>
</div></div></header>
<section class="story"><div class="wrap">
  <ul class="contact-lines">
    <li><span class="k">Email</span><a class="big" href="mailto:{EMAIL}">{EMAIL}</a></li>
    <li><span class="k">LinkedIn</span><a class="big" href="{LINKEDIN}">linkedin.com/in/c-okeke</a></li>
    <li><span class="k">Location</span><span>Nigeria</span></li>
  </ul>
</div></section>
""" + nxt("index.html", "The end", "Read the story again", "c0").replace("Continue reading","Back to the start") + """</main>
""" + FOOT
write("contact.html", contact)

# ---------- privacy ----------
legal = pathlib.Path("/home/claude/legal_body.html").read_text()
priv = head("Privacy policy — Chijioke Okeke", "Privacy policy for Chijioke Okeke's personal website.")
priv += "<body>\n" + rail(5) + f"""<main id="main">
<header class="chapter-open plain" style="--accent:var(--c0)"><div class="wrap chapter-grid"><div>
  <h1>Privacy policy</h1>
  <p class="intro">Effective 27 November 2026. Applies to this website.</p>
</div></div></header>
{legal}</main>
""" + FOOT
write("privacy.html", priv)

# ---------- 404 ----------
write("404.html", head("Page not found — Chijioke Okeke", "Page not found.").replace('href="favicon.svg"','href="/favicon.svg"').replace('href="styles.css"','href="/styles.css"')
      + """<body><main class="chapter-open plain" style="min-height:100vh;--accent:var(--c1)"><div class="wrap">
<p class="tag">error: pathspec did not match any file</p><h1>Page not found</h1>
<p class="intro">That address doesn't exist. <a href="/" style="color:var(--c2)">Start the story</a> or <a href="/contact.html" style="color:var(--c2)">get in touch</a>.</p>
</div></main></body></html>
""")

# sitemap
urls = ["", "chapter-1.html", "chapter-2.html", "chapter-3.html", "chapter-4.html", "contact.html", "privacy.html"]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"  <url><loc>https://chijiokeokeke.github.io/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
print("built", sorted(p.name for p in OUT.iterdir()))
