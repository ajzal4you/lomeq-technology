# LOMEQ Technical Services — website

Static site (plain HTML/CSS/JS, no build step). Deploys as-is to Hostinger, Vercel or any static host.

- `index.html`: home (services, interactive "layers of protection" site plan, process, about)
- Service pages: `door-automation`, `hvm-hydraulic`, `gates-parking`, `entrance-control`, `steel-glass`, `turnkey-mep`, `maintenance-amc`
- `about.html`, `contact.html` (enquiry form opens email or WhatsApp; no server needed), `404.html`
- `assets/css/site.css`, `assets/js/site.js`, `assets/img/`
- `_source/build.py`: generator for all pages. Edit it, then run `python3 _source/build.py .` from the repo root
- `sitemap.xml`, `robots.txt`, `vercel.json` (clean URLs + redirects from old pages), `.htaccess` (same for Hostinger/Apache)
