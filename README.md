# violetumleditor.github.io

Website of **Violet**, the free diagram editor: product page and user guide, in English and French.

Live at <https://violetumleditor.github.io> — the online editor itself is at <https://violetumleditor.github.io/product> (its page is in the folder `product/`, which the build writes: never edit it here; the application itself is given by a server of its own, to this website only, so never put its `.js` and `.data` files here).

## Structure

| Path | Content |
|---|---|
| `index.html`, `fr/index.html` | Product page (EN / FR) |
| `docs/`, `fr/docs/` | User guide (EN / FR) |
| `ai-skill.html`, `fr/skill-ia.html` | The Violet skill for AI assistants, with the link to its download page (`/product/get-skill.html`) (EN / FR) |
| `about.html`, `privacy.html`, `fr/a-propos.html`, `fr/confidentialite.html` | About / contact and privacy pages (EN / FR) |
| `assets/css`, `assets/js` | Styles and the small script (mobile menu, window scaling, ad slots, cookie choices link) |
| `assets/img`, `assets/video` | Logo, screenshots of Violet, demo recording |
| `ads.txt` | AdSense publisher declaration |
| `sitemap.xml`, `sitemap.txt`, `robots.txt`, `404.html` | Search engines and error page (`sitemap-violet.xml` is a copy of `sitemap.xml`) |
| `tools/sitemap.py` | Regenerates the sitemaps from the pages |

Plain static HTML, no build step: GitHub Pages serves the files as they are (`.nojekyll` disables Jekyll).

## Search engines

Every content page has a canonical URL, `hreflang` links to its other language and structured data (JSON-LD). Pages that are not content carry `<meta name="robots" content="noindex">`: the 404, about / contact and privacy pages here (`noindex, follow`), and the online editor in the [product](https://github.com/violetumleditor/product) repository. `robots.txt` blocks nothing, so that search engines can read those tags.

After adding, removing or changing pages, regenerate the sitemaps (it lists every page with a self-referencing canonical and no `noindex`):

```
python3 tools/sitemap.py . YYYY-MM-DD
```

## Advertising

The Google AdSense unit sits after the content: as a 200 × 200 square at the top of the left menu of each documentation page (hidden with the menu on small screens), and in the hero of the home page, under the "No sign-up" line. The about and privacy pages have none. Its publisher id and slot are in each `<ins class="adsbygoogle">` element, and the slot hides itself when no ad is served.

The consent message for visitors from the EEA, the UK and Switzerland is Google's own (AdSense, *Privacy & messaging*). The *Manage cookies* link of the footer reopens it.

Keep version numbers out of the pages, so that they do not go out of date with each release.
