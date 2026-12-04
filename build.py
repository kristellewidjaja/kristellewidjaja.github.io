#!/usr/bin/env python3
"""Builds the static site into ./site from the files in ./content.

    python3 build.py                       # rebuild ./site
    python3 -m http.server -d site 8000    # preview at http://localhost:8000
"""
import datetime
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
CONTENT = ROOT / "content"
OUT = ROOT / "site"
YEAR = datetime.date.today().year
HLJS = "https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"


def load_json(name):
    return json.loads((CONTENT / name).read_text(encoding="utf-8"))


# =====================================================================
# Markdown (a small subset: headings, paragraphs, lists, blockquotes,
# code blocks, images, links, bold, italic, inline code, rules)
# =====================================================================
def e(s):
    return html.escape(s, quote=True)


def ext(url):
    return ' target="_blank" rel="noreferrer"' if url.startswith("http") else ""


def md_inline(text):
    stash = []

    def keep(fragment):
        stash.append(fragment)
        return f"\x00{len(stash) - 1}\x00"

    s = html.escape(text, quote=False)
    s = re.sub(r"`([^`]+)`", lambda m: keep(f"<code>{m[1]}</code>"), s)
    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)",
               lambda m: keep(f'<img src="{m[2]}" alt="{m[1]}" loading="lazy">'), s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)",
               lambda m: keep(f'<a href="{m[2]}"{ext(m[2])}>{md_emphasis(m[1])}</a>'), s)
    s = md_emphasis(s)
    return re.sub(r"\x00(\d+)\x00", lambda m: stash[int(m[1])], s)


def md_emphasis(s):
    s = re.sub(r"\*\*(?!\s)(.+?)(?<!\s)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    return re.sub(r"(?<!\w)_(?!\s)(.+?)(?<!\s)_(?!\w)", r"<em>\1</em>", s)


LIST_UL = r"\s*[-*+]\s+"
LIST_OL = r"\s*\d+[.)]\s+"
BLOCK_START = re.compile(rf"(```|#{{1,6}}\s|>|{LIST_UL}|{LIST_OL}|\s*(-{{3,}}|\*{{3,}})\s*$|<[a-zA-Z/!])")


def md(text):
    lines = text.replace("\r\n", "\n").split("\n")
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("```"):
            lang = line[3:].strip()
            i += 1
            buf = []
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            cls = f' class="language-{e(lang)}"' if lang else ""
            code = html.escape("\n".join(buf), quote=False)
            out.append(f"<pre><code{cls}>{code}</code></pre>")
        elif re.match(r"#{1,6}\s", line):
            level = len(line) - len(line.lstrip("#"))
            out.append(f"<h{level}>{md_inline(line[level:].strip())}</h{level}>")
            i += 1
        elif re.fullmatch(r"\s*(-{3,}|\*{3,})\s*", line):
            out.append("<hr>")
            i += 1
        elif re.match(LIST_UL, line) or re.match(LIST_OL, line):
            ordered = bool(re.match(LIST_OL, line))
            marker = LIST_OL if ordered else LIST_UL
            items = []
            while i < len(lines) and lines[i].strip():
                if re.match(marker, lines[i]):
                    items.append(re.sub(marker, "", lines[i], count=1))
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{md_inline(x)}</li>" for x in items) + f"</{tag}>")
        elif line.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i][1:].strip())
                i += 1
            out.append(f"<blockquote>{md(chr(10).join(buf))}</blockquote>")
        elif re.match(r"\s*<[a-zA-Z/!]", line):  # raw HTML block, passed through as-is
            buf = []
            while i < len(lines) and lines[i].strip():
                buf.append(lines[i])
                i += 1
            out.append("\n".join(buf))
        else:
            buf = [line.strip()]
            i += 1
            while i < len(lines) and lines[i].strip() and not BLOCK_START.match(lines[i]):
                buf.append(lines[i].strip())
                i += 1
            out.append(f"<p>{md_inline(' '.join(buf))}</p>")
    return "\n".join(out)


def load_posts():
    posts = []
    for path in (CONTENT / "posts").glob("*.md"):
        text = path.read_text(encoding="utf-8")
        meta, body = {}, text
        if text.startswith("---"):
            _, front, body = text.split("---", 2)
            for line in front.strip().splitlines():
                key, _, value = line.partition(":")
                meta[key.strip().lower()] = value.strip()
        date = meta.get("date", "")
        posts.append({
            "slug": path.stem,
            "title": meta.get("title", path.stem),
            "date": None if date.lower() in ("", "draft") else date,
            "summary": meta.get("summary", ""),
            "tags": [t.strip().lstrip("#") for t in meta.get("tags", "").split(",") if t.strip()],
            "body": md(body.strip()),
        })
    published = sorted((p for p in posts if p["date"]), key=lambda p: p["date"], reverse=True)
    drafts = sorted((p for p in posts if not p["date"]), key=lambda p: p["slug"])
    return published + drafts


# =====================================================================
# Templates
# =====================================================================
ICONS = {
    "github": '<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/><path d="M9 18c-4.51 2-5-2-7-2"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>',
    "mail": '<path d="m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7"/><rect x="2" y="4" width="20" height="16" rx="2"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>',
    "moon": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
    "menu": '<path d="M4 5h16"/><path d="M4 12h16"/><path d="M4 19h16"/>',
}

NAV = [("README.md", "/", "home"), ("projects.py", "/projects/", "projects"),
       ("experience.md", "/experience/", "experience"), ("awards.md", "/awards/", "awards"),
       ("blog.md", "/blog/", "blog")]


def icon(name, cls=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
            f'class="{cls}" aria-hidden="true">{ICONS[name]}</svg>')


class Site:
    def __init__(self):
        self.profile = load_json("profile.json")
        self.about = md((CONTENT / "about.md").read_text(encoding="utf-8"))
        projects = load_json("projects.json")
        self.categories = projects["categories"]
        self.projects = projects["projects"]
        self.experience = load_json("experience.json")
        self.awards = load_json("awards.json")
        self.posts = load_posts()

    # ---------- shared pieces ----------
    def layout(self, title, section, body, description=None, code=False):
        p = self.profile
        description = description or p["site_description"]
        active = ' class="active" aria-current="page"'
        links = "".join(f'<li><a href="{href}"{active if key == section else ""}>{label}</a></li>'
                        for label, href, key in NAV)
        hljs = (f'<script src="{HLJS}"></script><script>hljs.highlightAll()</script>\n' if code else "")
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="author" content="{e(p['name'])}">
<meta name="description" content="{e(description)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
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
    <p class="mono sm muted"><span class="primary">&gt;</span> built by {e(p['name'])} · {YEAR}</p>
    <div class="footer-icons">
      <a href="{p['github']}" target="_blank" rel="noreferrer" aria-label="GitHub">{icon("github")}</a>
      <a href="{p['linkedin']}" target="_blank" rel="noreferrer" aria-label="LinkedIn">{icon("linkedin")}</a>
      <a href="mailto:{p['email']}" aria-label="Email">{icon("mail")}</a>
    </div>
  </div>
</footer>
<script src="/main.js"></script>
{hljs}</body>
</html>
"""

    @staticmethod
    def prompt(cmd):
        return (f'<p class="prompt"><span class="primary">kristelle@uiuc</span>:<span>~</span>'
                f'<span class="primary"> $ </span><span class="fg">{e(cmd)}</span></p>')

    @staticmethod
    def window(filename, inner, cls="", style=""):
        style_attr = f' style="{style}"' if style else ""
        return (f'<div class="window {cls}"{style_attr}><div class="titlebar"><div class="dots" aria-hidden="true">'
                f'<span></span><span></span><span></span></div><span class="tab">{e(filename)}</span></div>{inner}</div>')

    @staticmethod
    def tags(items, prefix=""):
        return '<div class="tags">' + "".join(f'<span class="tag">{prefix}{e(t)}</span>' for t in items) + "</div>"

    @staticmethod
    def h2(text):
        return f'<h2 class="h2"><span class="primary" aria-hidden="true">## </span>{e(text)}</h2>'

    @staticmethod
    def bullets(items):
        return '<ul class="bullets">' + "".join(
            f'<li><span class="dash" aria-hidden="true">-</span><span>{e(i)}</span></li>' for i in items) + "</ul>"

    @staticmethod
    def arrow_links(links, cls="link"):
        return "".join(f'<a href="{l["url"]}"{ext(l["url"])} class="{cls}">→ {e(l["text"])}</a>' for l in links)

    def filter_bar(self, label, values, target, prefix=""):
        btns = '<button type="button" class="filter" data-filter="all" aria-pressed="true">all</button>' + "".join(
            f'<button type="button" class="filter" data-filter="{e(v)}" aria-pressed="false">{prefix}{e(v)}</button>'
            for v in values)
        return f'<div class="filters" role="group" aria-label="{label}" data-filter-group="{target}">{btns}</div>'

    def project_card(self, p):
        badge = f'<span class="badge">★ {e(p["badge"])}</span>' if p.get("badge") else ""
        links = f'<div class="links">{self.arrow_links(p["card_links"])}</div>' if p.get("card_links") else ""
        inner = f"""<div class="body">
  <div class="head"><h3><a href="/projects/{p['slug']}/">{e(p['title'])}</a></h3><span class="mono xs muted">{e(p['dates'])}</span></div>
  {badge}<p class="summary">{e(p['summary'])}</p>
  {self.tags(p['stack'])}{links}
</div>"""
        keys = "|".join(p["categories"])
        return f'<article class="project" data-keys="{e(keys)}">{self.window(p["file"], inner)}</article>'

    # ---------- pages ----------
    def page_home(self):
        p = self.profile
        hl = ""
        for h in p["highlights"]:
            links = f'<div class="links">{self.arrow_links(h["links"])}</div>' if h["links"] else ""
            hl += self.window(h["file"], f'<div class="body"><h3>{e(h["title"])}</h3><p>{e(h["text"])}</p>{links}</div>',
                              "highlight hoverable")
        stack = "".join(f'<div class="stack-row"><dt>{e(row["label"])}:</dt><dd class="tags">'
                        + "".join(f'<span class="tag">{e(t)}</span>' for t in row["items"]) + "</dd></div>"
                        for row in p["tech_stack"])
        featured = "".join(self.project_card(x) for x in self.projects if x.get("featured"))
        latest = [x for x in self.posts if x["date"]][:2]
        posts = "".join(f'<li><span class="mono xs muted">{x["date"]}</span><a href="/blog/{x["slug"]}/">{e(x["title"])}</a>'
                        f'<p class="sm muted">{e(x["summary"])}</p></li>' for x in latest)
        edu = p["education"]
        name = e(p["name"])
        inner = f"""<div class="window-body">
<section class="hero">
  <div>
    <h1 class="hero-name"><span class="primary" aria-hidden="true"># </span><span class="typer" data-type="{name}"><span class="ghost" aria-hidden="true">{name}<span class="cursor-block"></span></span><span class="sr-only">{name}</span><span class="live" aria-hidden="true"><span class="typed"></span><span class="cursor-block"></span></span></span></h1>
    <p class="mono sm muted" style="margin-top:.75rem">{e(p["tagline"])}</p>
    <div class="chips">
      <a class="chip" href="{p['github']}" target="_blank" rel="noreferrer">{icon("github")}GitHub</a>
      <a class="chip" href="{p['linkedin']}" target="_blank" rel="noreferrer">{icon("linkedin")}LinkedIn</a>
      <a class="chip" href="mailto:{p['email']}">{icon("mail")}email</a>
    </div>
  </div>
  <img src="/img/kristelle-profile.jpg" alt="Portrait of {name}" width="160" height="160" class="avatar">
</section>
{self.h2("about")}
<div class="about maxw relaxed">{self.about}</div>
{self.h2("currently")}
{self.bullets(p["currently"])}
{self.h2("highlights")}
<div class="grid sm-2 lg-4">{hl}</div>
{self.h2("education")}
<div>
  <h3 class="mono" style="font-weight:600">{e(edu["school"])}</h3>
  <p class="sm" style="margin-top:.25rem">{e(edu["degree"])}</p>
  <p class="sm muted" style="margin-top:.25rem">Honors: {e(edu["honors"])}</p>
  <p class="mono xs muted" style="margin:1rem 0 .5rem">relevant coursework:</p>
  {self.tags(edu["coursework"])}
</div>
{self.h2("tech stack")}
<dl class="stack">{stack}</dl>
<p class="sm muted" style="margin-top:1rem"><span class="mono primary">certs:</span> {e(p["certs"])}</p>
{self.h2("featured projects")}
<div class="grid md-2">{featured}</div>
<a class="link sm" style="display:inline-block;margin-top:1rem" href="/projects/">→ see all in projects.py</a>
{self.h2("latest posts")}
<ul class="posts-mini">{posts}</ul>
<a class="link sm" style="display:inline-block;margin-top:1rem" href="/blog/">→ read more in blog.md</a>
{self.h2("contact")}
<p>Say hi: <a href="mailto:{p['email']}" class="link">{p['email']}</a> or <a href="{p['linkedin']}" target="_blank" rel="noreferrer" class="link">LinkedIn</a>.</p>
</div>"""
        return self.layout(p["site_title"], "home", self.prompt("cat README.md") + self.window("README.md", inner))

    def page_projects(self):
        body = (self.prompt("ls projects") + '<h1 class="h1"><span class="primary">#</span> projects</h1>'
                + self.filter_bar("Filter projects", self.categories, ".project")
                + '<div class="grid md-2 gap-5" style="margin-top:2rem">'
                + "".join(self.project_card(p) for p in self.projects) + "</div>")
        return self.layout(f"Projects — {self.profile['name']}", "projects", body)

    def page_project(self, p):
        badge = f'<p class="badge" style="margin-top:.75rem">★ {e(p["badge"])}</p>' if p.get("badge") else ""
        desc = "".join(f"<p>{md_inline(d)}</p>" for d in p["description"])
        if p["screenshots"]:
            shots = '<div class="grid sm-2 shots">' + "".join(
                f'<img src="/img/{s["file"]}" alt="{e(s["alt"])}" loading="lazy">' for s in p["screenshots"]) + "</div>"
        else:
            shots = '<div class="placeholder-box">screenshots coming soon</div>'

        def sub(t):
            return f'<h2 class="h2-sub"><span class="primary">## </span>{t}</h2>'

        extra = (sub("what I built") + self.bullets(p["built"]) if p["built"] else "") + \
                (sub("what I learned") + self.bullets(p["learned"]) if p["learned"] else "")
        inner = f"""<div class="window-body">
<h1 class="h1"><span class="primary"># </span>{e(p['title'])}</h1>
<p class="mono sm muted" style="margin-top:.5rem">{e(p['dates'])}</p>
{badge}
<div style="margin-top:1rem">{self.tags(p['stack'])}</div>
<div class="project-links">{self.arrow_links(p['links'])}</div>
<div class="project-desc">{desc}</div>
{sub("screenshots")}{shots}{extra}
</div>"""
        body = (self.prompt(f"python {p['file']}") + '<a class="link sm" href="/projects/">← cd ..</a>'
                + self.window(p["file"], inner, style="margin-top:1rem"))
        return self.layout(f"{p['title']} — {self.profile['name']}", "projects", body, p["summary"])

    def page_experience(self):
        sections = ""
        for sec in self.experience["sections"]:
            items = ""
            for r in sec["roles"]:
                with_ = f'<span class="muted"> · with {e(r["with"])}</span>' if r.get("with") else ""
                links = ""
                for l in r.get("links", []):
                    display = "block" if l["url"].startswith("/") else "inline-block"
                    links += (f'<a href="{l["url"]}"{ext(l["url"])} class="link xs" '
                              f'style="display:{display};margin-top:.75rem">→ {e(l["text"])}</a>')
                items += f"""<li><span class="node" aria-hidden="true"></span>
<h3>{e(r['title'])}</h3>
<p class="sm" style="margin-top:.25rem">{e(r.get('org', ''))}{with_}</p>
<p class="mono xs muted" style="margin-top:.25rem">{e(r['dates'])}</p>
{self.bullets(r['bullets'])}{links}</li>"""
            sections += (f'<section aria-labelledby="{sec["id"]}" style="margin-top:3rem"><h2 id="{sec["id"]}" class="mono" '
                         f'style="margin-bottom:1.5rem;font-size:1.25rem;font-weight:600"><span class="primary">## </span>'
                         f'{e(sec["title"])}</h2><ol class="timeline">{items}</ol></section>')
        body = (self.prompt("git log --oneline experience.md")
                + '<h1 class="h1"><span class="primary">#</span> experience</h1>' + sections)
        return self.layout(f"Experience — {self.profile['name']}", "experience", body)

    def page_team_tech(self):
        tt = self.experience["team_tech"]
        secs = "".join(f"""<section aria-labelledby="{x['id']}" style="margin-top:2.5rem;border-top-width:1px;padding-top:1.5rem">
<h2 id="{x['id']}" class="mono" style="font-size:1.25rem;font-weight:600"><span class="primary">## </span>{e(x['title'])}</h2>
<p class="mono sm primary" style="margin-top:.5rem">{e(x['role'])}</p>
<p class="maxw prewrap relaxed muted" style="margin-top:1rem">{e(x['details'])}</p></section>""" for x in tt["projects"])
        body = (self.prompt("cat team-tech.md") + '<a class="link sm" href="/experience/">← Back to experience</a>'
                + '<h1 class="h1" style="margin-top:1.5rem"><span class="primary"># </span>Team Tech</h1>'
                + f'<a href="{tt["link"]["url"]}" target="_blank" rel="noreferrer" class="link sm" '
                  f'style="display:inline-block;margin-top:1rem">→ {e(tt["link"]["text"])}</a>' + secs)
        return self.layout(f"Team Tech — {self.profile['name']}", "experience", body)

    def page_awards(self):
        items = ""
        for a in self.awards:
            meta = " · ".join(x for x in (a.get("org"), a.get("date")) if x)
            desc = f'<p class="maxw sm relaxed" style="margin-top:.75rem">{e(a["description"])}</p>' if a.get("description") else ""
            link = (f'<a href="{a["link"]["url"]}" target="_blank" rel="noreferrer" class="link sm" '
                    f'style="display:inline-block;margin-top:.75rem">→ {e(a["link"]["text"])}</a>') if a.get("link") else ""
            items += f'<li><h2>{e(a["title"])}</h2><p class="mono xs muted" style="margin-top:.5rem">{e(meta)}</p>{desc}{link}</li>'
        body = (self.prompt("cat awards.md") + '<h1 class="h1"><span class="primary"># </span>awards</h1>'
                + f'<ol class="awards divided">{items}</ol>')
        return self.layout(f"Awards — {self.profile['name']}", "awards", body)

    def page_blog(self):
        all_tags = sorted({t for p in self.posts for t in p["tags"]})
        items = "".join(f"""<li class="post-item" data-keys="{e('|'.join(p['tags']))}">
<p class="mono xs muted">{p['date'] or 'Draft'}</p>
<h2><a href="/blog/{p['slug']}/">{e(p['title'])}</a></h2>
<p class="maxw muted" style="margin-top:.5rem">{e(p['summary'])}</p>
<div style="margin-top:.75rem">{self.tags(p['tags'], '#')}</div></li>""" for p in self.posts)
        body = (self.prompt("cat blog.md") + '<h1 class="h1"><span class="primary">#</span> blog</h1>'
                + self.filter_bar("Filter posts by tag", all_tags, ".post-item", "#")
                + f'<ul class="post-list divided">{items}</ul>')
        return self.layout(f"Blog — {self.profile['name']}", "blog", body)

    def page_post(self, i, p):
        fname = f"{p['date']}-{p['slug']}.md" if p["date"] else f"{p['slug']}.md"
        words = len(re.sub(r"<[^>]+>", " ", p["body"]).split())
        # posts are newest-first: "previous" is the older post, "next" the newer one
        older = self.posts[i + 1] if i + 1 < len(self.posts) else None
        newer = self.posts[i - 1] if i > 0 else None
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
      <div class="fm-line pending"><p>date: {p['date'] or 'Draft'}</p></div>
      <div class="fm-line pending"><p>tags: {e(tag_line)}</p></div>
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
        return self.layout(f"{p['title']} — {self.profile['name']}", "blog", body,
                           p["summary"] or None, code="<pre>" in p["body"])

    def page_404(self):
        body = (self.prompt("cd ???") + '<h1 class="h1"><span class="primary"># </span>404</h1>'
                '<p class="mono sm muted" style="margin-top:1rem">bash: no such file or directory</p>'
                '<a class="link sm" style="display:inline-block;margin-top:1.5rem" href="/">← cd ~</a>')
        return self.layout(f"Not found — {self.profile['name']}", "", body)

    # ---------- build ----------
    def build(self):
        if OUT.exists():
            shutil.rmtree(OUT)
        shutil.copytree(ROOT / "static", OUT)
        pages = {"": self.page_home(), "projects": self.page_projects(),
                 "experience": self.page_experience(), "experience/team-tech": self.page_team_tech(),
                 "awards": self.page_awards(), "blog": self.page_blog()}
        for p in self.projects:
            pages[f"projects/{p['slug']}"] = self.page_project(p)
        for i, p in enumerate(self.posts):
            pages[f"blog/{p['slug']}"] = self.page_post(i, p)
        for path, content in pages.items():
            f = OUT / path / "index.html"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(content, encoding="utf-8")
        (OUT / "404.html").write_text(self.page_404(), encoding="utf-8")
        print(f"Built {len(pages) + 1} pages into {OUT}")


if __name__ == "__main__":
    Site().build()
