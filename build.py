#!/usr/bin/env python3
"""Builds the static site into ./site.

Edit the CONTENT section below, then run:  python3 build.py
Preview locally with:                     python3 -m http.server -d site 8000
"""
import html
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "site"
YEAR = 2026

# =====================================================================
# CONTENT
# =====================================================================
NAME = "Kristelle Widjaja"
EMAIL = "kwidj@illinois.edu"
GITHUB = "https://github.com/kristellewidjaja"
LINKEDIN = "https://www.linkedin.com/in/kristelle-widjaja/"
SITE_TITLE = "Kristelle Widjaja — Software & Applied AI"
SITE_DESC = "CS + Statistics student at UIUC building applied AI systems: multi agent frameworks, computer vision, and RAG apps."

TAGLINE = "CS @ UIUC · Statistics minor · software + applied AI"

ABOUT = """Hi, I’m Kristelle. I study computer science at UIUC with a minor in statistics, and my focus so far has been on software development and applied AI.

As an AI research intern at USC’s Information Sciences Institute, I built an AI agent for SPHERE, their cybersecurity testbed. Instead of reading through documentation to get started, researchers can describe the experiment they want in natural language, and the agent turns it into a validated setup and runs it. We recently submitted a research paper on the work, and this semester I’m extending the agent so it can reproduce other researchers’ experiments. Before SPHERE, I built FinGuru, a financial literacy app with an AI chatbot that has helps teenagers build financial knowledge.

On campus, I serve as co-director of Team Tech in the Society of Women Engineers, where I lead students across different engineering disciplines on a project set by our corporate sponsor. I also try to give back with what I’ve learned, so I founded SheCanCode, a program where I teach middle school girls how to code."""

CURRENTLY = [
    "Extending the SPHERE agents to reproduce other researchers’ experiments, making cybersecurity research easier to validate and build on.",
    "Co-directing Team Tech in SWE Illinois, leading students across engineering disciplines on a corporate-sponsored project.",
]

HIGHLIGHTS = [
    {"file": "langchain.diff", "title": "LangChain contributor",
     "text": "Merged fix to the Chroma vectorstore, recognized in LangChain's first anniversary article.",
     "links": [("view PR", "https://github.com/langchain-ai/langchain/pull/8267"),
               ("read article", "https://www.langchain.com/blog/langchains-first-birthday")]},
    {"file": "finguru.award", "title": "2nd Place, Congressional App Challenge",
     "text": "Awarded in 2024 for FinGuru, a financial literacy app for teens.", "links": []},
    {"file": "ncwit.award", "title": "NCWIT Honorable Mention",
     "text": "National Honorable Mention for Aspirations in Computing, 2025.",
     "links": [("read article", "https://www.aspirations.org/news/award-programs/ncwit-announces-2025-national-aic-high-school-award-recipients#h_7415725062242371")]},
]

EDUCATION = {
    "school": "University of Illinois Urbana-Champaign",
    "degree": "B.S. in Computer Science, Statistics minor",
    "honors": "James Scholar, CS STARS Research Scholar",
    "coursework": ["Machine Learning", "Methods of Applied Statistics", "Natural Language Processing",
                   "Algorithms & Models of Computation", "Data Structures", "Computer Architecture",
                   "Probability & Statistics", "Statistical Analysis"],
}

TECH_STACK = [
    ("languages", ["Python", "C++", "Java", "JavaScript/TypeScript", "SQL", "HTML/CSS"]),
    ("frameworks & tools", ["React", "Node.js", "FastAPI", "Spring Boot", "Git", "Docker", "Terraform", "PostgreSQL", "MySQL"]),
    ("ai/ml & cloud", ["AWS (Lambda, S3, DynamoDB, API Gateway, Bedrock)", "Strands Agents SDK", "MCP", "RAG",
                       "OpenAI APIs", "PyTorch", "FAISS", "NumPy", "Pandas", "scikit-learn"]),
]
CERTS = "AWS Cloud Practitioner · Machine Learning Specialization (DeepLearning.AI, Stanford)"

PROJECT_CATEGORIES = ["AI & ML", "Web", "Research"]
PROJECTS = [
    {
        "slug": "ready2intern", "file": "ready2intern.py", "title": "Ready2Intern",
        "dates": "Oct 2025 – present", "categories": ["AI & ML", "Web"], "featured": True,
        "summary": "Agent based platform that evaluates internship resumes with company specialist agents, cutting review time by 70%.",
        "stack": ["Python", "Strands Agents SDK", "AWS Bedrock", "React", "FastAPI", "DynamoDB"],
        "card_links": [("repo", "https://github.com/kristellewidjaja/ready2intern")],
        "links": [("repo", "https://github.com/kristellewidjaja/ready2intern")],
        "description": [
            "A platform that evaluates resumes for internship applications using specialist agents for companies like Amazon, Meta, and Google. Each agent applies internship focused criteria including GPA analysis, project assessment, and alignment with company values.",
            "Built on a distributed AWS architecture with Bedrock AgentCore, S3, and API Gateway, it reduces resume evaluation time by 70% compared with manual review.",
        ],
        "screenshots": [],
        "built": ["Company specialist agents with the Strands Agents SDK on Bedrock AgentCore",
                  "FastAPI backend with S3 uploads, API Gateway, and DynamoDB persistence",
                  "React frontend for uploading resumes and reading structured feedback"],
        "learned": ["How to decompose evaluation into focused agents instead of one large prompt",
                    "Designing distributed AWS services for reliability and cost"],
    },
    {
        "slug": "finguru", "file": "finguru.py", "title": "FinGuru",
        "dates": "May 2023 – Jun 2025", "categories": ["AI & ML", "Web"], "featured": True,
        "badge": "2nd Place, Congressional App Challenge 2024",
        "summary": "Financial literacy app for teenagers and children with an AI-powered assistant answering questions about banking, credit, and saving from curated financial content.",
        "stack": ["Python", "AWS", "OpenAI APIs", "Flutter", "ChromaDB"],
        "card_links": [("repo", "https://github.com/kristellewidjaja/finguru_mobile")],
        "links": [("repo", "https://github.com/kristellewidjaja/finguru_mobile"),
                  ("YouTube demo", "https://www.youtube.com/watch?v=3WTeVQ2E7kM"),
                  ("API repo", "https://github.com/kristellewidjaja/finguru-api"),
                  ("LangChain PR #8267", "https://github.com/langchain-ai/langchain/pull/8267"),
                  ("LangChain's first birthday article", "https://www.langchain.com/blog/langchains-first-birthday")],
        "description": [
            "We developed FinGuru, an innovative financial literacy app tailored for teenagers and children designed to engage users through interactive chat platforms. Featuring an AI-powered financial assistant, the app answers questions on topics like banking, credit, and saving by pulling from a curated database of financial content.",
            "While building it, I found and fixed a bug in LangChain's Chroma vectorstore constructor. The fix was merged into the framework and recognized in LangChain's first anniversary article.",
        ],
        "screenshots": [
            ("finguru-app.png", "FinGuru financial literacy app with learning topics and chatbot screens"),
            ("finguru-certificate.png", "Kristelle Widjaja's second-place certificate for FinGuru in the 2024 Congressional App Challenge"),
            ("finguru-award-ceremony.png", "FinGuru team receiving second-place Congressional App Challenge certificates with Congressman Bill Foster"),
            ("finguru-presentation.png", "FinGuru team beside their project presentation with Congressman Bill Foster"),
        ],
        "built": ["Cross platform Flutter app for iOS and Android",
                  "Python API on AWS with a ChromaDB backed RAG chatbot",
                  "Upstream fix to LangChain's Chroma vectorstore (PR #8267)"],
        "learned": ["Shipping and supporting a real product for hundreds of users",
                    "Reading framework source closely enough to fix it upstream"],
    },
    {
        "slug": "coming-soon", "file": "next_project.py", "title": "Next project",
        "dates": "TBD", "categories": ["Research"],
        "summary": "Placeholder for the next project. Duplicate an entry in build.py to fill this in.",
        "stack": ["TBD"], "card_links": [], "links": [],
        "description": ["Details coming soon."], "screenshots": [], "built": [], "learned": [],
    },
]

# Each entry: (title, org line, muted org suffix, dates, bullets, [(link text, url, internal?)])
EXPERIENCE = [
    ("research", "research", [
        ("AI Research Intern (REU)", "USC Information Sciences Institute, Los Angeles", " · with Dr. Alexey Tregubov", "May 2026 – present", [
            "Architecting a multi agent CLI framework in Python on the SPHERE cybersecurity testbed that automates experiment deployment from natural language and cuts setup time by 2 to 6 times",
            "Implementing 27 tools that cover the deployment lifecycle, container management, and knowledge base retrieval, with input validation and security guardrails",
            "Building automated evaluation across 60 deployment topologies and a 50 prompt adversarial safety suite, and coauthoring a CSET '26 paper on the findings",
        ], [("USC ISI REU program", "https://reu.isi.edu/about/index.html", False)]),
        ("Undergraduate Computer Vision Researcher", "UIUC, Champaign", " · with Professor Daniel Kang", "Jan 2026 – present", [
            "Developing a PyTorch pipeline for automated sports video analysis that answers natural language queries over long footage",
            "Integrating object detection, tracking, segmentation, and jersey number recognition with RF-DETR, SAM2, and SmolVLM2",
        ], []),
    ]),
    ("industry", "industry", [
        ("Software Engineer Intern", "Impekable, San Francisco", "", "May 2025 – Aug 2025", [
            "Owned development of a RAG chatbot that matches clients with consulting agencies by project requirements, budget, and work style",
            "Built a Python backend microservice with OpenAI APIs and refined the matching logic through client demos",
            "Built the data pipeline by scraping 500+ agency profiles and implementing FAISS vector search",
        ], []),
    ]),
    ("leadership", "leadership and teaching", [
        ("Team Tech Co-Director", "Society of Women Engineers at UIUC", "", "May 2026 – present", [
            "Leads a 50+ member program, manages subteam leads, and drives industry sponsor outreach",
            "Oversees a year long multidisciplinary engineering project from scoping through final presentation",
        ], [("SWE Illinois Team Tech", "https://sites.swe.org/illinoisurbana-champaignuniversityof/team-tech/", False),
            ("Team Tech projects · Co-Director & previous Subteam Lead", "/experience/team-tech/", True)]),
        ("Founder and Lead Instructor", "SheCanCode, Chicago", "", "Apr 2024 – present", [
            "Designed a 12 week Python curriculum with data science and ML capstones for 50+ middle school girls",
            "85% of participants went on to further STEM education, and the program was featured in Patch",
        ], []),
        ("Data Structures and Algorithms Teaching Assistant", "", "", "Aug 2024 – May 2025", [
            "Mentored 30 students through weekly office hours and debugged 50+ project submissions",
        ], []),
    ]),
]

TEAM_TECH = [
    ("current", "This year's project", "Co-Director", "Project details coming soon."),
    ("previous", "Last year's project", "Subteam Lead", "Project details coming soon."),
]

# (title, org · date, description or None, (link text, url) or None)
AWARDS = [
    ("NCWIT Aspirations in Computing — National Honorable Mention", "NCWIT · 2025",
     "National Honorable Mention for Aspirations in Computing.",
     ("National award announcement", "https://www.aspirations.org/news/award-programs/ncwit-announces-2025-national-aic-high-school-award-recipients#h_7415725062242371")),
    ("Congressional App Challenge — 2nd Place", "Congressional App Challenge · 2024",
     "Awarded for FinGuru, a financial literacy app for teenagers and children.", None),
    ("AP Scholar with Honor", "College Board · Jul 2024", None, None),
    ("Girls Who Code AI4FinancialGood Challenge Finalist", "Girls Who Code · Apr 2024", None, None),
    ("Scholastic Art and Writing Award Honorable Mention (Chicago Region)", "Scholastic Art and Writing Awards · Mar 2024", None, None),
    ("NCWIT Illinois Affiliate Winner", "NCWIT · Feb 2024", None, None),
    ("Congressional App Challenge Finalist", "Illinois Congressional District 10 · Dec 2023", None, None),
    ("STEAM Scholar", "Illinois Congressional District 10 · Sep 2023",
     "Selected as 1 of 2 Glenbrook North students by Congressman Brad Schneider for the prestigious STEAM Scholars program, recognizing exceptional STEM achievements. Engaged in business tours, dialogues with experts, and exploration of local STEM careers during the 2023–2024 school year.", None),
]

# Blog posts, newest first. date=None means draft. body is raw HTML (code already highlighted).
POSTS = [
    {
        "slug": "building-agents-on-sphere", "date": "2026-10-20",
        "title": "What I learned giving an LLM 27 tools",
        "summary": "Notes from building a multi agent CLI on the SPHERE testbed, and why guardrails matter more than prompts.",
        "tags": ["agents", "research", "python"],
        "body": """<p>This summer at USC ISI I worked on a multi agent CLI that turns natural language into cybersecurity experiment deployments. Here are a few things that surprised me.</p>
<h2>Tools beat prompts</h2>
<p>Every time an agent failed, the fix was rarely a better prompt. It was usually a better <strong>tool</strong>: tighter inputs, clearer errors, and smaller scope.</p>
<pre><code class="hljs"><span class="hljs-keyword">def</span> <span class="hljs-title function_">deploy_topology</span>(<span class="hljs-params">name: <span class="hljs-built_in">str</span>, nodes: <span class="hljs-built_in">int</span></span>) -&gt; <span class="hljs-built_in">dict</span>:
    <span class="hljs-string">&quot;&quot;&quot;Deploy a named topology. Fails fast on bad input.&quot;&quot;&quot;</span>
    <span class="hljs-keyword">if</span> <span class="hljs-keyword">not</span> <span class="hljs-number">1</span> &lt;= nodes &lt;= <span class="hljs-number">64</span>:
        <span class="hljs-keyword">raise</span> ValueError(<span class="hljs-string">&quot;nodes must be between 1 and 64&quot;</span>)
    <span class="hljs-keyword">return</span> {<span class="hljs-string">&quot;status&quot;</span>: <span class="hljs-string">&quot;queued&quot;</span>, <span class="hljs-string">&quot;name&quot;</span>: name, <span class="hljs-string">&quot;nodes&quot;</span>: nodes}</code></pre>
<h2>Evaluate adversarially</h2>
<p>We wrote a 50 prompt safety suite. Read more about the testbed at <a href="https://sphere-project.net">sphere-project.net</a>.</p>""",
    },
    {
        "slug": "hello-world", "date": "2026-09-02",
        "title": "Hello, world",
        "summary": "Why I'm starting a blog, and what to expect here.",
        "tags": ["meta", "teaching"],
        "body": """<p>I've wanted a place to write down what I'm building and learning for a while. This is it.</p>
<h2>What to expect</h2>
<ul>
<li>Research notes on agents and computer vision</li>
<li>Lessons from teaching Python with <strong>SheCanCode</strong></li>
<li>Occasional deep dives into bugs I fixed</li>
</ul>
<h3>A tiny example</h3>
<pre><code class="hljs"><span class="hljs-keyword">const</span> <span class="hljs-title function_">greet</span> = (<span class="hljs-params">name</span>) =&gt; <span class="hljs-string">`hello, <span class="hljs-subst">${name}</span>`</span>;
<span class="hljs-variable language_">console</span>.<span class="hljs-title function_">log</span>(<span class="hljs-title function_">greet</span>(<span class="hljs-string">&quot;world&quot;</span>));</code></pre>
<p>Thanks for reading.</p>""",
    },
    {"slug": "lovable-shebuilds", "date": None, "title": "My experience in Lovable SheBuilds",
     "summary": "", "tags": ["lovable", "shebuilds"], "body": ""},
    {"slug": "summer-internship", "date": None, "title": "My summer internship experience",
     "summary": "", "tags": ["internships"], "body": ""},
    {"slug": "swe-national-conference", "date": None, "title": "My experience at the SWE National Conference",
     "summary": "", "tags": ["swe", "conferences"], "body": ""},
]

# =====================================================================
# TEMPLATES
# =====================================================================
e = lambda s: html.escape(s, quote=True)

ICONS = {
    "github": '<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/><path d="M9 18c-4.51 2-5-2-7-2"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>',
    "mail": '<path d="m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7"/><rect x="2" y="4" width="20" height="16" rx="2"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>',
    "moon": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
    "menu": '<path d="M4 5h16"/><path d="M4 12h16"/><path d="M4 19h16"/>',
}


def icon(name, cls=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
            f'class="{cls}" aria-hidden="true">{ICONS[name]}</svg>')


NAV = [("README.md", "/", "home"), ("projects.py", "/projects/", "projects"),
       ("experience.md", "/experience/", "experience"), ("awards.md", "/awards/", "awards"),
       ("blog.md", "/blog/", "blog")]


def ext(url):
    return ' target="_blank" rel="noreferrer"' if url.startswith("http") else ""


def layout(title, section, body, description=SITE_DESC):
    active = ' class="active" aria-current="page"'
    links = "".join(
        f'<li><a href="{href}"{active if key == section else ""}>{label}</a></li>'
        for label, href, key in NAV)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="author" content="{NAME}">
<meta name="description" content="{e(description)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=JetBrains+Mono:wght@400;500;600;700&amp;display=swap">
<link rel="stylesheet" href="/styles.css">
<script>document.documentElement.classList.add('js');try{{if(localStorage.getItem('theme')==='light')document.documentElement.classList.add('light')}}catch(e){{}}</script>
</head>
<body>
<a href="#main" class="skip-link">Skip to content</a>
<header class="site-header">
  <div class="container">
    <nav class="nav" aria-label="Main">
      <a class="brand" href="/"><span class="primary">~/</span>kristelle</a>
      <div class="nav-right">
        <ul class="nav-links">{links}</ul>
        <button type="button" class="icon-btn theme-toggle" aria-label="Switch to light mode">{icon("sun", "icon-sun")}{icon("moon", "icon-moon")}</button>
        <button type="button" class="icon-btn menu-btn" aria-label="Toggle menu" aria-expanded="false">{icon("menu")}</button>
      </div>
    </nav>
    <div class="mobile-menu"><ul>{links}</ul></div>
  </div>
</header>
<main id="main" class="container">
{body}
</main>
<footer class="site-footer">
  <div class="container footer-inner">
    <p class="mono sm muted"><span class="primary">&gt;</span> built by {NAME} · {YEAR}</p>
    <div class="footer-icons">
      <a href="{GITHUB}" target="_blank" rel="noreferrer" aria-label="GitHub">{icon("github")}</a>
      <a href="{LINKEDIN}" target="_blank" rel="noreferrer" aria-label="LinkedIn">{icon("linkedin")}</a>
      <a href="mailto:{EMAIL}" aria-label="Email">{icon("mail")}</a>
    </div>
  </div>
</footer>
<script src="/main.js"></script>
</body>
</html>
"""


def prompt(cmd):
    return (f'<p class="prompt"><span class="primary">kristelle@uiuc</span>:<span>~</span>'
            f'<span class="primary"> $ </span><span class="fg">{e(cmd)}</span></p>')


def window(filename, inner, cls="", dots_cls=""):
    return (f'<div class="window {cls}"><div class="titlebar"><div class="dots {dots_cls}" aria-hidden="true">'
            f'<span></span><span></span><span></span></div><span class="tab">{e(filename)}</span></div>{inner}</div>')


def tags(items, prefix=""):
    return '<div class="tags">' + "".join(f'<span class="tag">{prefix}{e(t)}</span>' for t in items) + "</div>"


def h2(text):
    return f'<h2 class="h2"><span class="primary" aria-hidden="true">## </span>{e(text)}</h2>'


def bullets(items):
    return '<ul class="bullets">' + "".join(
        f'<li><span class="dash" aria-hidden="true">-</span><span>{e(i)}</span></li>' for i in items) + "</ul>"


def project_card(p):
    badge = f'<span class="badge">★ {e(p["badge"])}</span>' if p.get("badge") else ""
    links = ""
    if p["card_links"]:
        links = '<div class="links">' + "".join(
            f'<a href="{u}"{ext(u)} class="link">→ {e(t)}</a>' for t, u in p["card_links"]) + "</div>"
    inner = f"""<div class="body">
  <div class="head"><h3><a href="/projects/{p['slug']}/">{e(p['title'])}</a></h3><span class="mono xs muted">{e(p['dates'])}</span></div>
  {badge}<p class="summary">{e(p['summary'])}</p>
  {tags(p['stack'])}{links}
</div>"""
    keys = "|".join(p["categories"])
    return f'<article class="project" data-keys="{e(keys)}">{window(p["file"], inner)}</article>'


def post_date(p):
    return p["date"] or "Draft"


# ---------- pages ----------
def page_home():
    hl = ""
    for h in HIGHLIGHTS:
        links = ""
        if h["links"]:
            links = '<div class="links">' + "".join(
                f'<a href="{u}" target="_blank" rel="noreferrer" class="link">→ {e(t)}</a>' for t, u in h["links"]) + "</div>"
        inner = f'<div class="body"><h3>{e(h["title"])}</h3><p>{e(h["text"])}</p>{links}</div>'
        hl += window(h["file"], inner, "highlight hoverable")

    stack = "".join(f'<div class="stack-row"><dt>{e(k)}:</dt><dd class="tags">'
                    + "".join(f'<span class="tag">{e(t)}</span>' for t in v) + "</dd></div>"
                    for k, v in TECH_STACK)

    featured = "".join(project_card(p) for p in PROJECTS if p.get("featured"))
    published = [p for p in POSTS if p["date"]][:2]
    posts = "".join(f'<li><span class="mono xs muted">{p["date"]}</span><a href="/blog/{p["slug"]}/">{e(p["title"])}</a>'
                    f'<p class="sm muted">{e(p["summary"])}</p></li>' for p in published)

    inner = f"""<div class="window-body">
<section class="hero">
  <div>
    <h1 class="hero-name"><span class="primary" aria-hidden="true"># </span><span class="typer" data-type="{NAME}"><span class="ghost" aria-hidden="true">{NAME}<span class="cursor-block"></span></span><span class="sr-only">{NAME}</span><span class="live" aria-hidden="true"><span class="typed"></span><span class="cursor-block"></span></span></span></h1>
    <p class="mono sm muted" style="margin-top:.75rem">{e(TAGLINE)}</p>
    <div class="chips">
      <a class="chip" href="{GITHUB}" target="_blank" rel="noreferrer">{icon("github")}GitHub</a>
      <a class="chip" href="{LINKEDIN}" target="_blank" rel="noreferrer">{icon("linkedin")}LinkedIn</a>
      <a class="chip" href="mailto:{EMAIL}">{icon("mail")}email</a>
    </div>
  </div>
  <img src="/img/kristelle-profile.jpg" alt="Portrait of {NAME}" width="160" height="160" class="avatar">
</section>
{h2("about")}
<p class="maxw prewrap relaxed">{e(ABOUT)}</p>
{h2("currently")}
{bullets(CURRENTLY)}
{h2("highlights")}
<div class="grid sm-2 lg-4">{hl}</div>
{h2("education")}
<div>
  <h3 class="mono" style="font-weight:600">{e(EDUCATION["school"])}</h3>
  <p class="sm" style="margin-top:.25rem">{e(EDUCATION["degree"])}</p>
  <p class="sm muted" style="margin-top:.25rem">Honors: {e(EDUCATION["honors"])}</p>
  <p class="mono xs muted" style="margin:1rem 0 .5rem">relevant coursework:</p>
  {tags(EDUCATION["coursework"])}
</div>
{h2("tech stack")}
<dl class="stack">{stack}</dl>
<p class="sm muted" style="margin-top:1rem"><span class="mono primary">certs:</span> {e(CERTS)}</p>
{h2("featured projects")}
<div class="grid md-2">{featured}</div>
<a class="link sm" style="display:inline-block;margin-top:1rem" href="/projects/">→ see all in projects.py</a>
{h2("latest posts")}
<ul class="posts-mini">{posts}</ul>
<a class="link sm" style="display:inline-block;margin-top:1rem" href="/blog/">→ read more in blog.md</a>
{h2("contact")}
<p>Say hi: <a href="mailto:{EMAIL}" class="link">{EMAIL}</a> or <a href="{LINKEDIN}" target="_blank" rel="noreferrer" class="link">LinkedIn</a>.</p>
</div>"""
    body = prompt("cat README.md") + window("README.md", inner)
    return layout(SITE_TITLE, "home", body)


def filter_bar(label, values, target, prefix=""):
    btns = '<button type="button" class="filter" data-filter="all" aria-pressed="true">all</button>' + "".join(
        f'<button type="button" class="filter" data-filter="{e(v)}" aria-pressed="false">{prefix}{e(v)}</button>' for v in values)
    return f'<div class="filters" role="group" aria-label="{label}" data-filter-group="{target}">{btns}</div>'


def page_projects():
    body = (prompt("ls projects") + '<h1 class="h1"><span class="primary">#</span> projects</h1>'
            + filter_bar("Filter projects", PROJECT_CATEGORIES, ".project")
            + '<div class="grid md-2 gap-5" style="margin-top:2rem">' + "".join(project_card(p) for p in PROJECTS) + "</div>")
    return layout(f"Projects — {NAME}", "projects", body)


def page_project(p):
    badge = f'<p class="badge" style="margin-top:.75rem">★ {e(p["badge"])}</p>' if p.get("badge") else ""
    links = "".join(f'<a href="{u}"{ext(u)} class="link">→ {e(t)}</a>' for t, u in p["links"])
    desc = "".join(f"<p>{e(d)}</p>" for d in p["description"])
    if p["screenshots"]:
        shots = '<div class="grid sm-2 shots">' + "".join(
            f'<img src="/img/{f}" alt="{e(a)}" loading="lazy">' for f, a in p["screenshots"]) + "</div>"
    else:
        shots = '<div class="placeholder-box">screenshots coming soon</div>'
    sub = lambda t: f'<h2 class="h2-sub"><span class="primary">## </span>{t}</h2>'
    extra = ""
    if p["built"]:
        extra += sub("what I built") + bullets(p["built"])
    if p["learned"]:
        extra += sub("what I learned") + bullets(p["learned"])
    inner = f"""<div class="window-body">
<h1 class="h1"><span class="primary"># </span>{e(p['title'])}</h1>
<p class="mono sm muted" style="margin-top:.5rem">{e(p['dates'])}</p>
{badge}
<div style="margin-top:1rem">{tags(p['stack'])}</div>
<div class="project-links">{links}</div>
<div class="project-desc">{desc}</div>
{sub("screenshots")}{shots}{extra}
</div>"""
    body = (prompt(f"python {p['file']}") + '<a class="link sm" href="/projects/">← cd ..</a>'
            + window(p["file"], inner, "").replace('class="window "', 'class="window" style="margin-top:1rem"', 1))
    return layout(f"{p['title']} — {NAME}", "projects", body, p["summary"])


def page_experience():
    sections = ""
    for sid, title, roles in EXPERIENCE:
        items = ""
        for role, org, org_muted, dates, pts, links in roles:
            lk = ""
            for i, (t, u, internal) in enumerate(links):
                style = "display:block;margin-top:.75rem" if internal else "display:inline-block;margin-top:.75rem"
                lk += f'<a href="{u}"{ext(u)} class="link xs" style="{style}">→ {e(t)}</a>'
            items += f"""<li><span class="node" aria-hidden="true"></span>
<h3>{e(role)}</h3>
<p class="sm" style="margin-top:.25rem">{e(org)}<span class="muted">{e(org_muted)}</span></p>
<p class="mono xs muted" style="margin-top:.25rem">{e(dates)}</p>
{bullets(pts)}{lk}</li>"""
        sections += (f'<section aria-labelledby="{sid}" style="margin-top:3rem"><h2 id="{sid}" class="mono" '
                     f'style="margin-bottom:1.5rem;font-size:1.25rem;font-weight:600"><span class="primary">## </span>{e(title)}</h2>'
                     f'<ol class="timeline">{items}</ol></section>')
    body = prompt("git log --oneline experience.md") + '<h1 class="h1"><span class="primary">#</span> experience</h1>' + sections
    return layout(f"Experience — {NAME}", "experience", body)


def page_team_tech():
    secs = "".join(f"""<section aria-labelledby="{sid}" style="margin-top:2.5rem;border-top-width:1px;padding-top:1.5rem">
<h2 id="{sid}" class="mono" style="font-size:1.25rem;font-weight:600"><span class="primary">## </span>{e(t)}</h2>
<p class="mono sm primary" style="margin-top:.5rem">{e(role)}</p>
<p class="maxw prewrap relaxed muted" style="margin-top:1rem">{e(d)}</p></section>""" for sid, t, role, d in TEAM_TECH)
    body = (prompt("cat team-tech.md") + '<a class="link sm" href="/experience/">← Back to experience</a>'
            + '<h1 class="h1" style="margin-top:1.5rem"><span class="primary"># </span>Team Tech</h1>'
            + '<a href="https://sites.swe.org/illinoisurbana-champaignuniversityof/team-tech/" target="_blank" rel="noreferrer" '
              'class="link sm" style="display:inline-block;margin-top:1rem">→ SWE Illinois Team Tech</a>' + secs)
    return layout(f"Team Tech — {NAME}", "experience", body)


def page_awards():
    items = ""
    for title, meta, desc, link in AWARDS:
        d = f'<p class="maxw sm relaxed" style="margin-top:.75rem">{e(desc)}</p>' if desc else ""
        lk = (f'<a href="{link[1]}" target="_blank" rel="noreferrer" class="link sm" '
              f'style="display:inline-block;margin-top:.75rem">→ {e(link[0])}</a>') if link else ""
        items += f'<li><h2>{e(title)}</h2><p class="mono xs muted" style="margin-top:.5rem">{e(meta)}</p>{d}{lk}</li>'
    body = (prompt("cat awards.md") + '<h1 class="h1"><span class="primary"># </span>awards</h1>'
            + f'<ol class="awards divided">{items}</ol>')
    return layout(f"Awards — {NAME}", "awards", body)


def page_blog():
    all_tags = sorted({t for p in POSTS for t in p["tags"]})
    items = "".join(f"""<li class="post-item" data-keys="{'|'.join(p['tags'])}">
<p class="mono xs muted">{post_date(p)}</p>
<h2><a href="/blog/{p['slug']}/">{e(p['title'])}</a></h2>
<p class="maxw muted" style="margin-top:.5rem">{e(p['summary'])}</p>
<div style="margin-top:.75rem">{tags(p['tags'], '#')}</div></li>""" for p in POSTS)
    body = (prompt("cat blog.md") + '<h1 class="h1"><span class="primary">#</span> blog</h1>'
            + filter_bar("Filter posts by tag", all_tags, ".post-item", "#")
            + f'<ul class="post-list divided">{items}</ul>')
    return layout(f"Blog — {NAME}", "blog", body)


def page_post(i, p):
    fname = f"{p['date']}-{p['slug']}.md" if p["date"] else f"{p['slug']}.md"
    words = len(re.sub(r"<[^>]+>", " ", p["body"]).split())
    # POSTS is newest-first: "previous" = older post, "next" = newer post
    older = POSTS[i + 1] if i + 1 < len(POSTS) else None
    newer = POSTS[i - 1] if i > 0 else None
    prev_html = f'<a href="/blog/{older["slug"]}/"><small>← previous</small>{e(older["title"])}</a>' if older else ""
    next_html = f'<a href="/blog/{newer["slug"]}/"><small>next →</small>{e(newer["title"])}</a>' if newer else ""
    tag_line = " ".join("#" + t for t in p["tags"])
    body = f"""<article class="post">
<a class="link sm" style="display:inline-block;margin-bottom:1.5rem" href="/blog/">← Back to blog</a>
<p class="post-cmd" aria-label="$ cat posts/{fname}"><span aria-hidden="true"></span></p>
<div class="post-window">
  <div class="titlebar"><div class="dots all-primary" aria-hidden="true"><span></span><span></span><span></span></div><span class="tab">{fname}</span></div>
  <div class="post-inner">
    <div class="frontmatter">
      <div class="fm-line pending"><h1>{e(p['title'])}</h1></div>
      <div class="fm-line pending"><p>date: {post_date(p)}</p></div>
      <div class="fm-line pending"><p>tags: {tag_line}</p></div>
    </div>
    <div class="post-body-wrap pending">
      <div class="gutter" aria-hidden="true"><div>1</div></div>
      <div class="prose-post">{p['body']}</div>
    </div>
  </div>
  <div class="status-bar" role="status" aria-label="Reading status"><span>{words} words</span><span class="read-pct">0% read</span></div>
</div>
<nav class="post-nav" aria-label="More posts"><div>{prev_html}</div><div class="next">{next_html}</div></nav>
</article>"""
    return layout(f"{p['title']} — {NAME}", "blog", body, p["summary"] or SITE_DESC)


def page_404():
    body = (prompt("cd ???") + '<h1 class="h1"><span class="primary"># </span>404</h1>'
            '<p class="mono sm muted" style="margin-top:1rem">bash: no such file or directory</p>'
            '<a class="link sm" style="display:inline-block;margin-top:1.5rem" href="/">← cd ~</a>')
    return layout(f"Not found — {NAME}", "", body)


# =====================================================================
# BUILD
# =====================================================================
def write(path, content):
    f = OUT / path / "index.html" if not path.endswith(".html") else OUT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)
    write("", page_home())
    write("projects", page_projects())
    for p in PROJECTS:
        write(f"projects/{p['slug']}", page_project(p))
    write("experience", page_experience())
    write("experience/team-tech", page_team_tech())
    write("awards", page_awards())
    write("blog", page_blog())
    for i, p in enumerate(POSTS):
        write(f"blog/{p['slug']}", page_post(i, p))
    write("404.html", page_404())
    print(f"Built {sum(1 for _ in OUT.rglob('*.html'))} pages into {OUT}")


if __name__ == "__main__":
    main()
