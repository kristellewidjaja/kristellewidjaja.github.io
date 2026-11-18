# personal_website

A static rebuild of https://kristelle-widjaja.lovable.app. Plain HTML, CSS and JS: no framework and no npm.

## Edit
All content (about, projects, experience, awards, blog posts) lives in the **CONTENT** section at the top of `build.py`.
Styles are in `static/styles.css`, and the interactive pieces (theme toggle, typing name, filters, blog animation) are in `static/main.js`. Images go in `static/img/`.

```sh
python3 build.py                       # regenerate ./site
python3 -m http.server -d site 8000    # preview at http://localhost:8000
```

## Deploy
Upload the `site/` folder to any static host (Netlify, Vercel, Cloudflare Pages, or GitHub Pages).
Links use root paths (`/projects/`), so host the site at a domain root, for example `username.github.io` or a custom domain, not in a subfolder.
