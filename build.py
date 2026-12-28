#!/usr/bin/env python3
"""Build the static site for yuxaconsultancy.com.

    python3 build.py

Reads content.py and writes, next to this file:
- Home pages: index.html, en/, fr/
- Work pages, one per field: matematik/, en/maths/, fr/maths/; bilgisayar-bilimleri/,
  en/computer-science/, fr/informatique/; sanat/, en/art/, fr/art/
- App pages: ritim-kasik/ in each language, konya-kasigi/, en/konya-spoon-studio/, fr/konya-spoon-studio/
- Terms of service: ritim-kasik/terms/
- App privacy policies: konya-kasigi/privacy/, ritim-kasik/privacy/
- Hash-preserving redirects: ahsap/ -> sanat/, en/woodwork/ -> en/art/, fr/bois/ -> fr/art/
- 404.html, sitemap.xml and robots.txt

Standard library only; the output is committed and served by GitHub Pages.
"""

import html
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import quote
from zlib import crc32

import content as C

ROOT = Path(__file__).resolve().parent
NBSP, NNBSP = "\u00a0", "\u202f"  # no-break space, narrow no-break space

LANG_NAMES = {"tr": "Türkçe", "en": "English", "fr": "Français"}

# Inline SVG controls and social marks.
ICONS = {
    "youtube": (
        '<svg class="ico ico-fill" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M22.54 6.42a2.78 2.78 0 0 0-1.95-1.96C18.88 4 12 4 12 4s-6.88 0-8.59.46'
        'a2.78 2.78 0 0 0-1.95 1.96A29 29 0 0 0 1 12a29 29 0 0 0 .46 5.58'
        'a2.78 2.78 0 0 0 1.95 1.96C5.12 20 12 20 12 20s6.88 0 8.59-.46'
        'a2.78 2.78 0 0 0 1.95-1.96A29 29 0 0 0 23 12a29 29 0 0 0-.46-5.58z'
        'M9.75 15.02V8.98L15.5 12l-5.75 3.02z"/></svg>'
    ),
    "instagram": (
        '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">'
        '<rect x="3" y="3" width="18" height="18" rx="5"/>'
        '<circle cx="12" cy="12" r="4"/>'
        '<circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>'
    ),
    "tiktok": (
        '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M14.5 4v10.2a3.8 3.8 0 1 1-3-3.7"/>'
        '<path d="M14.5 4c.9 2.4 2.7 4 5 4.3"/></svg>'
    ),
    "sun": (
        '<svg class="ico ico-sun" viewBox="0 0 24 24" aria-hidden="true">'
        '<circle cx="12" cy="12" r="4.2"/>'
        '<path d="M12 2.5v2.2M12 19.3v2.2M4.9 4.9l1.6 1.6M17.5 17.5l1.6 1.6'
        'M2.5 12h2.2M19.3 12h2.2M4.9 19.1l1.6-1.6M17.5 6.5l1.6-1.6"/></svg>'
    ),
    "moon": (
        '<svg class="ico ico-moon" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M20.2 14.8A8.2 8.2 0 0 1 9.2 3.8a8.4 8.4 0 1 0 11 11z"/></svg>'
    ),
    "menu": (
        '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M3 6h18M3 12h18M3 18h18"/></svg>'
    ),
}

# Pre-paint theme initializer (respects saved preference, falls back to prefers-color-scheme).
THEME_INIT_SCRIPT = (
    '<script>try{var t=localStorage.getItem("yuxa-theme");'
    'if(t==="dark"||t==="light")document.documentElement.dataset.theme=t;}catch(e){}</script>'
)


def typo(lang: str, text: str) -> str:
    """Keep numbers next to units and apply French spacing rules."""
    text = text.replace("Lean 4", "Lean" + NBSP + "4")
    text = re.sub(r"(\d) (TL|dk|min|h|mm|cm³|mL|ml)\b", r"\1" + NBSP + r"\2", text)
    if lang == "fr":
        text = re.sub(r"(\d) (\d{3})\b", r"\1" + NNBSP + r"\2", text)
        text = re.sub(r"(\d) %", r"\1" + NNBSP + "%", text)
        text = re.sub(r" :", NBSP + ":", text)
        text = re.sub(r" ([;!?])", NNBSP + r"\1", text)
    return text


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def mailto(subject: str, address: str | None = None) -> str:
    return f"mailto:{address or C.EMAIL}?subject={quote(subject)}"


def url(path: str) -> str:
    return f"{C.SITE}/{path}"


def prefix_of(path: str) -> str:
    """The relative way from the page at path back to the site root."""
    return "../" * path.count("/")


def route_path(key: str, lang: str) -> str:
    """Path of a work page or app page referred to by key."""
    if key in C.WORK_PAGES:
        return C.WORK_PAGES[key]["pages"][lang]["path"]
    if key in C.APP_PAGES:
        return C.APP_PAGES[key]["pages"][lang]["path"]
    raise KeyError(f"Unknown route key: {key}")


def listing_of(app):
    """The key of the work page that lists an app."""
    return next(key for key, spec in C.WORK_PAGES.items() if app in spec.get("apps", ()))


def jpeg_size(path: Path) -> tuple[int, int]:
    """Width and height of a JPEG file, read from its start-of-frame marker."""
    data = path.read_bytes()
    i = 2
    while i + 9 <= len(data):
        marker = data[i + 1]
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            return (int.from_bytes(data[i + 7:i + 9], "big"),
                    int.from_bytes(data[i + 5:i + 7], "big"))
        i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
    raise ValueError(f"{path}: no frame header")


def svg_size(path: Path) -> tuple[int, int]:
    size = re.search(r'<svg[^>]* width="(\d+)" height="(\d+)"', path.read_text(encoding="utf-8"))
    if size:
        return int(size.group(1)), int(size.group(2))
    vb = re.search(r'viewBox="0 0 (\d+) (\d+)"', path.read_text(encoding="utf-8"))
    if vb:
        return int(vb.group(1)), int(vb.group(2))
    return 600, 400


def media_size(rel_path: str) -> tuple[int, int]:
    full = ROOT / rel_path
    if rel_path.endswith(".svg"):
        return svg_size(full)
    return jpeg_size(full)


def product_name(spec, slug: str, lang: str) -> str:
    """The name of one of a work page's products, or of an album label."""
    for product in spec["products"]:
        if product["slug"] == slug:
            return dict(zip(C.LANGS, product["name"]))[lang]
    return dict(zip(C.LANGS, spec["album_labels"][slug]))[lang]


def cover_img(path: str, alt: str, prefix: str, eager: bool = False) -> str:
    width, height = media_size(path)
    image = (
        f'<img src="{prefix}{path}" width="{width}" height="{height}" '
        f'alt="{esc(alt)}" decoding="async"'
        + (' fetchpriority="high"' if eager else ' loading="lazy"')
        + ">"
    )
    webp = Path(path).with_suffix(".webp")
    if (ROOT / webp).is_file():
        return f'<picture><source type="image/webp" srcset="{prefix}{webp}">{image}</picture>'
    return image


SIZES = {}


def copy_size(path: str) -> tuple[int, int]:
    if path not in SIZES:
        if not (ROOT / path).exists():
            raise SystemExit(
                f"{path} is missing: run `make photos` in the private repository"
            )
        SIZES[path] = jpeg_size(ROOT / path)
    return SIZES[path]


def asset(path):
    """Let returning visitors reuse a file until its contents change."""
    return f"{path}?v={crc32((ROOT / path).read_bytes()):08x}"


def inline_svg(name, label):
    """Set a drawing into the page, where the stylesheet gives it the theme's colours."""
    source = (ROOT / "assets" / name).read_text(encoding="utf-8").strip()
    return source.replace("<svg ", f'<svg role="img" aria-label="{esc(label)}" ', 1)


def inline_script(name):
    """Set up controls as their markup arrives, before a long gallery loads."""
    source = (ROOT / "assets" / name).read_text(encoding="utf-8")
    return f"<script>\n{source}</script>"


def document(
    *,
    lang,
    prefix,
    title,
    description,
    canonical,
    locale,
    body,
    image="assets/og.png",
    jsonld=(),
    alternates=(),
    scripts=(),
    index=True,
    tab_title=None,
    about=None,
    page_class="",
):
    head = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<meta name="color-scheme" content="dark light">',
        f"<title>{esc(tab_title or title)}</title>",
        f'<meta name="description" content="{esc(description)}">',
    ]
    if not index:
        head.append('<meta name="robots" content="noindex">')
    if canonical:
        head.append(f'<link rel="canonical" href="{canonical}">')
    head += [f'<link rel="alternate" hreflang="{h}" href="{u}">' for h, u in alternates]
    head += [
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="YUXA Consultancy">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(description)}">',
    ]
    if canonical:
        head.append(f'<meta property="og:url" content="{canonical}">')
    head += [
        f'<meta property="og:image" content="{url(image)}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:locale" content="{locale}">',
    ]
    head += [
        f'<meta property="og:locale:alternate" content="{C.PAGES[h]["locale"]}">'
        for h, _ in alternates
        if h in C.PAGES and C.PAGES[h]["locale"] != locale
    ]
    head += [
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#222524">',
        '<meta name="theme-color" media="(prefers-color-scheme: light)" content="#fafaf7">',
        f'<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">',
        f'<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">',
        THEME_INIT_SCRIPT,
    ]
    for font in ("Go-Regular", "Go-Medium", "SourceSerif4-Semibold"):
        head.append(
            f'<link rel="preload" href="{prefix}assets/fonts/{font}.woff2" as="font" '
            'type="font/woff2" crossorigin>'
        )
    head.append(f'<link rel="stylesheet" href="{prefix}{asset("assets/style.css")}">')
    head += [f'<script src="{prefix}{asset(path)}" defer></script>' for path in scripts]
    if jsonld:
        webpage = {
            "@type": "WebPage",
            "@id": canonical,
            "url": canonical,
            "name": title,
            "description": description,
            "inLanguage": lang,
            "isPartOf": {"@id": WEBSITE},
            "primaryImageOfPage": url(image),
        }
        if about:
            webpage["about"] = {"@id": about}
        graph = {"@context": "https://schema.org", "@graph": [webpage, *jsonld]}
        head.append(
            '<script type="application/ld+json">'
            + json.dumps(graph, ensure_ascii=False)
            + "</script>"
        )
    head_html = "\n".join(head)
    cls = f' class="{page_class}"' if page_class else ""
    return (
        f'<!doctype html>\n<html lang="{lang}"{cls}>\n<head>\n{head_html}\n</head>\n'
        f"<body>\n{body}\n</body>\n</html>\n"
    )


def link(href, rel=""):
    """Attributes of a link: external links open in a new tab."""
    if href.startswith(("http://", "https://")):
        rel = " ".join(["noopener", *rel.split()]) if "noopener" not in rel else rel
        return f'href="{href}" target="_blank" rel="{rel}"'
    return f'href="{href}"' + (f' rel="{rel}"' if rel else "")


def header(*, lang, prefix, current):
    page = C.PAGES[lang]
    home = f"{prefix}{page['path']}" or "./"
    if current == "home":
        ids, base = page["ids"], ""
    elif current in C.WORK_PAGES:
        ids, base = C.WORK_PAGES[current]["pages"][lang]["ids"], ""
    elif current in C.APP_PAGES:
        ids, base = C.APP_PAGES[current]["pages"][lang]["ids"], ""
    else:
        ids, base = page["ids"], home

    listing = listing_of(current) if current in C.APP_PAGES else None
    sections = []
    for key, label in page["nav"]:
        if key in C.WORK_PAGES:
            href = f"{prefix}{route_path(key, lang)}"
        else:
            href = f"{base}#{ids[key]}"
        mark = ""
        if key == current:
            mark = ' aria-current="page"'
        elif key == listing:
            mark = ' aria-current="true"'
        sections.append(f'<a href="{href}"{mark}>{label}</a>')

    return (
        f'<a class="skip" href="#main">{page["skip"]}</a>\n'
        '<header class="site"><div class="wrap">\n'
        f'<a class="wordmark" href="{home}" aria-label="YUXA Consultancy">'
        'YUXA<span> Consultancy</span></a>\n'
        f'<button class="menu-toggle" type="button" aria-label="{page["nav_label"]}" '
        f'aria-controls="navigation" aria-expanded="false" hidden>{ICONS["menu"]}</button>\n'
        f'<nav id="navigation" class="sections" aria-label="{page["nav_label"]}">{"".join(sections)}</nav>\n'
        "</div></header>"
        + inline_script("site.js")
    )


def contact_buttons(page, *, email_label, subject=None, booking=True, email_addr=None):
    """WhatsApp, optional call scheduling, and e-mail buttons."""
    links = []
    if C.WHATSAPP_LINK:
        links.append((link(C.WHATSAPP_LINK), page["cta_whatsapp"], True))
    if booking:
        target = C.BOOKING_LINK or mailto(page["book_subject"], email_addr)
        links.append((link(target), page["cta_book"], not links))
    links.append((f'href="{mailto(subject or page["mail_subject"], email_addr)}"', email_label, not links))
    items = "".join(
        f'<a class="btn{" primary" if primary else ""}" {attrs}><span>{label}</span></a>'
        for attrs, label, primary in links
    )
    return f'<div class="buttons">{items}</div>'


def section(anchor, title, *parts, cls=""):
    attrs = f' id="{anchor}"' if anchor else ""
    if cls:
        attrs += f' class="{cls}"'
    heading = f"<h2>{title}</h2>" if title else ""
    return "\n".join([f'<section{attrs}><div class="wrap">', heading, *parts, "</div></section>"])


def footer(*, lang, prefix, current):
    """The copyright, the social accounts, the languages and the light or dark theme."""
    page = C.PAGES[lang]
    translated = current == "home" or current in C.WORK_PAGES or current in C.APP_PAGES
    langs = []
    for code in C.LANGS:
        if current in C.WORK_PAGES or current in C.APP_PAGES:
            path = route_path(current, code)
        else:
            path = C.PAGES[code]["path"]
        mark = ' aria-current="page"' if translated and code == lang else ""
        target = f"{prefix}{path}" or "./"
        langs.append(
            f'<a href="{target}" hreflang="{code}" lang="{code}" '
            f'title="{LANG_NAMES[code]}"{mark}>{code.upper()}</a>'
        )
    theme_btn = (
        f'<button type="button" class="theme-toggle" hidden '
        f'aria-label="{esc(page["theme_toggle"])}" title="{esc(page["theme_toggle"])}">'
        f'{ICONS["sun"]}{ICONS["moon"]}</button>'
    )
    social = "".join(
        f'<li><a {link(href, "noopener me")}>{ICONS[key]}<span>{name}</span></a></li>'
        for key, name, _, href in C.SOCIAL
    )
    social_html = f'<ul class="social">{social}</ul>' if social else ""
    return (
        '<footer class="site"><div class="wrap">'
        f'<p class="copyright">{typo(lang, page["footer"])}</p>{social_html}'
        f'<div class="settings">'
        f'<nav class="langs" aria-label="Dil, Language, Langue">{"".join(langs)}</nav>'
        f'{theme_btn}</div></div></footer>'
        + inline_script("theme.js")
    )


def service_groups(offers, t):
    groups = []
    for offer in offers:
        anchor = f' id="{offer["id"]}"' if "id" in offer else ""
        features = "".join(
            f'<div><h4>{t(title)}</h4><p>{t(detail)}</p></div>'
            for title, detail in offer["features"]
        )
        groups.append(
            f'<article class="service"{anchor}>'
            f'<div><h3>{t(offer["title"])}</h3><p>{t(offer["body"])}</p></div>'
            f'<div class="features">{features}</div></article>'
        )
    return "".join(groups)


def youtube_showcase(lang, prefix):
    yt = C.YOUTUBE
    w = yt["pages"][lang]
    t = lambda s: typo(lang, s)  # noqa: E731
    return (
        '<div class="channel">'
        f'<a {link(yt["url"], "me")} tabindex="-1" aria-hidden="true">'
        f'{cover_img(yt["banner"], w["banner_alt"], prefix)}</a>'
        '<div>'
        f'<h2>{t(w["title"])}</h2>'
        f'<p>{t(w["lead"])}</p>'
        f'<a class="action" {link(yt["url"], "me")}>{ICONS["youtube"]}{t(w["cta"])}</a>'
        "</div></div>"
    )


def contact_section(anchor, title, buttons, *, lead="", back=""):
    """The way to reach us: the words on one side, the buttons on the other."""
    lead = lead and f"<p>{lead}</p>"
    words = f"<div><h2>{title}</h2>{lead}</div>"
    return section(anchor, None, words, f"<div>{buttons}{back}</div>", cls="contact")


# Structured data: one node per thing, linked by @id across the pages.
ORGANISATION, WEBSITE = url("#organisation"), url("#website")


def organisation(full=True):
    node = {
        "@type": "ProfessionalService",
        "@id": ORGANISATION,
        "name": "YUXA Consultancy",
        "url": url(""),
    }
    if full:
        node.update({
            "alternateName": "YUXA",
            "logo": url("assets/apple-touch-icon.png"),
            "image": url("assets/og.png"),
            "email": C.EMAIL,
            "address": {"@type": "PostalAddress", "addressCountry": "TR"},
            "knowsLanguage": C.LANGS,
            **({"sameAs": [href for _, _, _, href in C.SOCIAL]} if C.SOCIAL else {}),
            "founder": {"@id": person_id(C.TEAM[0])},
            "member": [{"@id": person_id(m)} for m in C.TEAM],
        })
    return node


def website():
    return {
        "@type": "WebSite",
        "@id": WEBSITE,
        "name": "YUXA Consultancy",
        "alternateName": "YUXA",
        "url": url(""),
        "inLanguage": C.LANGS,
        "publisher": {"@id": ORGANISATION},
    }


def person_id(person):
    return url(route_path(person["page"], "tr")) + "#person"


def person_node(person, lang):
    return {
        "@type": "Person",
        "@id": person_id(person),
        "name": person["name"],
        "jobTitle": person["role"][lang],
        "url": url(route_path(person["page"], lang)),
        "worksFor": {"@id": ORGANISATION},
        **person.get("facts", {}),
    }


def app_node(spec, lang):
    w = spec["pages"][lang]
    return {
        "@type": "SoftwareApplication",
        "@id": url(spec["pages"]["tr"]["path"]) + "#app",
        "name": w["heading"],
        **spec["schema"],
        "operatingSystem": "Android",
        "identifier": spec["package_id"],
        "description": w["description"],
        "url": url(w["path"]),
        "inLanguage": spec["languages"],
        "publisher": {"@id": ORGANISATION},
    }


def breadcrumbs(lang, *crumbs):
    home = C.PAGES[lang]
    items = [
        {"@type": "ListItem", "position": 1, "name": home["home"], "item": url(home["path"])}
    ]
    for idx, (name, path) in enumerate(crumbs, start=2):
        items.append({"@type": "ListItem", "position": idx, "name": name, "item": url(path)})
    return {"@type": "BreadcrumbList", "itemListElement": items}


def home_alternates():
    return [*((code, url(C.PAGES[code]["path"])) for code in C.LANGS), ("x-default", url(""))]


def route_alternates(key):
    return [
        *((code, url(route_path(key, code))) for code in C.LANGS),
        ("x-default", url(route_path(key, "tr"))),
    ]


def app_summary(spec, lang, prefix):
    t = lambda s: typo(lang, s)  # noqa: E731
    w = spec["pages"][lang]
    summary = w["summary"]
    target = f"{prefix}{w['path']}"
    privacy = f"{prefix}{spec['privacy_path']}{w.get('privacy_anchor', '')}"
    return (
        '<article>'
        f'<a class="app-visual" href="{target}" tabindex="-1" aria-hidden="true">'
        f'{cover_img(spec["cover"], w["cover_alt"], prefix)}</a>'
        f'<h3><a href="{target}">{t(w["heading"])}</a></h3>'
        f'<p>{t(summary["text"])}</p>'
        '<div class="actions">'
        f'<a class="action" href="{target}">{t(summary["cta"])}</a>'
        f'<a href="{privacy}">{t(summary["privacy_link"])}</a>'
        '</div></article>'
    )


def showcase(spec, lang, prefix):
    """Photographs of three pieces, each linked to its place on the work page."""
    page = f"{prefix}{spec['pages'][lang]['path']}"
    links = []
    for stem, slug in spec["showcase"]:
        jpeg = f"{spec['photo_dir']}{stem}-1000.jpg"
        width, height = copy_size(jpeg)
        # The WebP copies are at most as wide as the largest JPEG.
        full = copy_size(f"{spec['photo_dir']}{stem}-2000.jpg")[0]
        copies = ", ".join(
            f"{prefix}assets/showcase/{stem}-{w}.webp {min(w, full)}w" for w in (640, 1280)
        )
        alt = typo(lang, spec["photo_alt"][lang].format(product_name(spec, slug, lang)))
        links.append(
            f'<a href="{page}#{slug}"><picture>'
            f'<source type="image/webp" sizes="(max-width: 56rem) 54vw, 27vw" srcset="{copies}">'
            f'<img src="{prefix}{jpeg}" width="{width}" height="{height}" '
            f'alt="{esc(alt)}" loading="lazy" decoding="async"></picture></a>'
        )
    return f'<figure class="showcase">{"".join(links)}</figure>'


def chapter_links(spec, lang):
    """The sections of a work page that its chapter on the home page leads to."""
    w = spec["pages"][lang]
    links = [(offer["id"], offer["title"]) for offer in w["offers"]]
    if "products" in spec:
        links.insert(0, (w["ids"]["gallery"], w["gallery_title"]))
    if "apps" in spec:
        links.append((w["ids"]["apps"], w["apps_title"]))
    return links


def chapter(key, lang, prefix):
    """A field on the home page: what we do, where to read more and something to look at."""
    spec, page = C.WORK_PAGES[key], C.PAGES[lang]
    w = spec["pages"][lang]
    t = lambda s: typo(lang, s)  # noqa: E731
    words = w["chapter"]
    target = f"{prefix}{w['path']}"
    links = "".join(
        f'<li><a href="{target}#{anchor}">{t(title)}</a></li>'
        for anchor, title in chapter_links(spec, lang)
    )
    if "showcase" in spec:
        visual = showcase(spec, lang, prefix)
    elif "drawing" in spec:
        visual = f'<figure class="panel">{inline_svg(spec["drawing"], t(words["alt"]))}</figure>'
    else:
        visual = f'<figure class="panel {spec["panel"]}" role="img" aria-label="{esc(t(words["alt"]))}"></figure>'
    return (
        f'<section id="{page["ids"][key]}" class="chapter {key}">\n'
        f'<div class="text"><h2><a href="{target}">{t(w["heading"])}</a></h2>'
        f'<p>{t(words["text"])}</p><ul class="links">{links}</ul></div>\n'
        f"{visual}\n</section>"
    )


def channel_chapter(lang, prefix):
    """The YouTube channel, in the last chapter of the home page."""
    yt = C.YOUTUBE
    w = yt["pages"][lang]
    t = lambda s: typo(lang, s)  # noqa: E731
    series = "".join(
        f"<li><h3>{t(title)}</h3><p>{t(text)}</p></li>" for title, text in w["series"]
    )
    return (
        f'<section id="{C.PAGES[lang]["ids"]["youtube"]}" class="chapter youtube">\n'
        f'<div class="text"><h2>{t(w["title"])}</h2><ul class="series">{series}</ul>'
        f'<a class="action" {link(yt["url"], "me")}>{ICONS["youtube"]}{t(w["cta"])}</a></div>\n'
        f'<figure class="panel"><a {link(yt["url"], "me")} tabindex="-1" aria-hidden="true">'
        f'{cover_img(yt["banner"], w["banner_alt"], prefix)}</a></figure>\n</section>'
    )


def opening(lang):
    """The top of the home page: the fields of YUXA and a knot with one strand for each."""
    page = C.PAGES[lang]
    words = page["opening"]
    t = lambda s: typo(lang, s)  # noqa: E731
    fields = {
        key: f'<a class="{key}" href="#{page["ids"][key]}">{name}</a>'
        for key, name in words["fields"].items()
    }
    return (
        '<div class="opening">\n'
        f'<div class="text"><h1>{t(words["title"].format(**fields))}</h1>'
        f'<p class="lead">{t(words["lead"])}</p></div>\n'
        f'<figure>{inline_svg("trefoil.svg", t(words["drawing"]))}</figure>\n'
        "</div>"
    )


def home_page(lang):
    page = C.PAGES[lang]
    t = lambda s: typo(lang, s)  # noqa: E731
    prefix = prefix_of(page["path"])
    body = "\n".join([
        header(lang=lang, prefix=prefix, current="home"),
        '<main id="main">',
        opening(lang),
        *(chapter(key, lang, prefix) for key in C.WORK_PAGES),
        channel_chapter(lang, prefix),
        contact_section(
            page["ids"]["contact"], t(page["contact_title"]),
            contact_buttons(page, email_label=C.EMAIL),
            lead=t(page["contact_lead"]),
        ),
        "</main>",
        footer(lang=lang, prefix=prefix, current="home"),
    ])
    return document(
        lang=lang,
        prefix=prefix,
        title=page["title"],
        tab_title=C.HOME_TAB_TITLE,
        description=page["description"],
        canonical=url(page["path"]),
        locale=page["locale"],
        body=body,
        jsonld=[website(), organisation(), *(person_node(m, lang) for m in C.TEAM)],
        alternates=home_alternates(),
        about=ORGANISATION,
        page_class="page-home",
        scripts=["assets/symbols.js"],
    )


def photo_nodes(spec, lang):
    w = spec["pages"][lang]
    ask = url(f'{w["path"]}#{w["ids"]["contact"]}')
    return [
        {
            "@type": "ImageObject",
            "contentUrl": url(f"{spec['photo_dir']}{product['photos'][0]}-2000.jpg"),
            "name": spec["photo_alt"][lang].format(
                product_name(spec, product["slug"], lang)
            ),
            "creditText": "YUXA Consultancy",
            "copyrightNotice": "YUXA Consultancy",
            "creator": {
                "@type": "Organization",
                "@id": ORGANISATION,
                "name": "YUXA Consultancy",
            },
            "license": ask,
            "acquireLicensePage": ask,
        }
        for product in spec["products"]
    ]


def gallery(spec, lang, prefix, photos):
    # Use the small web copies for the grid. The viewer opens the full images.
    links = []
    for stem, key in photos:
        path = f"{spec['photo_dir']}{stem}"
        width, height = copy_size(f"{path}-400.jpg")
        copy_size(f"{path}-2000.jpg")
        name = product_name(spec, key, lang)
        alt = typo(lang, spec["photo_alt"][lang].format(name))
        links.append(
            f'<a style="--r:{width / height:.3f}" href="{prefix}{path}-2000.jpg">'
            f'<img src="{prefix}{path}-400.jpg" width="{width}" height="{height}" '
            f'alt="{esc(alt)}" loading="lazy" decoding="async"></a>'
        )
    return '<div class="gallery">' + "".join(links) + "</div>"


def products(spec, lang, prefix, w):
    t = lambda s: typo(lang, s)  # noqa: E731
    k = C.LANGS.index(lang)
    groups = []
    for key, *names in spec["categories"]:
        tabs = []
        for product in spec["products"]:
            if product["category"] != key:
                continue
            name = product_name(spec, product["slug"], lang)
            tabs.append(
                f'<li><a class="tab" href="#{product["slug"]}">'
                f"<span>{esc(t(name))}</span></a></li>"
            )
        groups.append(
            f'<div class="shelf-group"><h3>{t(names[k])}</h3>'
            f'<ul>{"".join(tabs)}</ul></div>'
        )
    panels = []
    for product in spec["products"]:
        slug, photos = product["slug"], product["photos"]
        name = product_name(spec, slug, lang)
        count = w["one_photo"] if len(photos) == 1 else w["count"].format(len(photos))
        panels.append(
            f'<div class="product" id="{slug}">'
            f'<h3>{esc(t(name))} <span class="count">'
            f'{t(count)}</span></h3>'
            + gallery(
                spec,
                lang,
                prefix,
                [(s, slug) for s in photos],
            )
            + "</div>"
        )
    return (
        '<div class="shelf-and-products">'
        f'<nav class="shelf" aria-label="{esc(w["index_label"])}">{"".join(groups)}</nav>'
        + inline_script("products.js")
        + f'<div class="products">{"".join(panels)}</div></div>'
    )


VIEWER_BUTTONS = {
    "close": "M6 6l12 12M18 6 6 18",
    "prev": "M15 5l-7 7 7 7",
    "next": "M9 5l7 7-7 7",
}


def viewer(lang, label):
    words = C.PAGES[lang]["viewer"]
    buttons = "".join(
        f'<button class="{name}" type="button" aria-label="{words[name]}">'
        f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{path}"/></svg></button>'
        for name, path in VIEWER_BUTTONS.items()
    )
    return (
        f'<dialog class="viewer" aria-label="{esc(label)}">{buttons}'
        '<div class="frame"></div>'
        '<p class="caption" aria-live="polite"><span class="text"></span> '
        '<span class="count"></span></p></dialog>'
    )


def work_page(key, lang):
    spec, page = C.WORK_PAGES[key], C.PAGES[lang]
    w = spec["pages"][lang]
    t = lambda s: typo(lang, s)  # noqa: E731
    prefix = prefix_of(w["path"])
    ids = w["ids"]
    person = next(m for m in C.TEAM if m["name"] == spec["person"])
    buttons = dict(subject=w["mail_subject"], booking=spec["booking"])

    sections, scripts = [], ["assets/symbols.js"]
    if "products" in spec:
        sections.append(
            section(
                ids["gallery"],
                t(w["gallery_title"]),
                products(spec, lang, prefix, w),
                "" if "album" in spec else viewer(lang, w["gallery_title"]),
            )
        )
    if "album" in spec:
        sections.append(
            section(
                ids["album"],
                t(w["album_title"]),
                gallery(spec, lang, prefix, spec["album"]),
                f'<button type="button" class="btn show-album" hidden>'
                f'{t(w["show_album"].format(len(spec["album"])))}</button>',
                viewer(lang, w["gallery_title"]),
            )
        )
    if "products" in spec or "album" in spec:
        scripts.append("assets/viewer.js")

    sections.append(
        section(
            ids["offers"],
            t(w["offers_title"]),
            service_groups(w["offers"], t),
        )
    )

    if "apps" in spec:
        apps = "".join(app_summary(C.APP_PAGES[app], lang, prefix) for app in spec["apps"])
        sections.append(section(ids["apps"], t(w["apps_title"]), f'<div class="pair apps">{apps}</div>'))

    if spec.get("show_youtube"):
        sections.append(section(None, None, youtube_showcase(lang, prefix)))

    if spec.get("show_kasik_callout") and "kasik_callout" in w:
        kc = w["kasik_callout"]
        kasik_href = f"{prefix}{route_path('kasik', lang)}"
        callout = (
            f'<img class="app-icon" src="{prefix}{C.KASIK_APP["icon"]}" width="60" height="60" alt="" loading="lazy">'
            f'<div><h2>{t(kc["title"])}</h2><p>{t(kc["text"])}</p>'
            f'<a class="action" href="{kasik_href}">{t(kc["link"])}</a></div>'
        )
        sections.append(section(None, None, callout, cls="related-app"))

    sections.append(contact_section(
        ids["contact"], t(w["contact_title"]),
        contact_buttons(page, email_label=C.EMAIL, **buttons),
        lead=t(w["contact_lead"]),
        back=f'<a class="back-link" href="{prefix}{page["path"]}">{t(page["back"])}</a>',
    ))
    body = "\n".join([
        header(lang=lang, prefix=prefix, current=key),
        '<main id="main">',
        '<div class="wrap intro"><div>',
        f'<p class="author">{person["name"]}</p>',
        f'<h1>{t(w["heading"])}</h1>',
        f'<p class="lead">{t(w["lead"])}</p>',
        contact_buttons(page, email_label=page["cta_email"], **buttons),
        f'</div><div class="drawing" aria-hidden="true"><span class="{spec["ornament"]}"></span></div></div>',
        *sections,
        "</main>",
        footer(lang=lang, prefix=prefix, current=key),
    ])
    jsonld = [
        person_node(person, lang),
        organisation(full=False),
        breadcrumbs(lang, (dict(page["nav"])[key], w["path"])),
    ]
    if "products" in spec:
        jsonld += photo_nodes(spec, lang)
    jsonld += [app_node(C.APP_PAGES[app], lang) for app in spec.get("apps", ())]
    return document(
        lang=lang,
        prefix=prefix,
        title=w["title"],
        description=w["description"],
        canonical=url(w["path"]),
        locale=page["locale"],
        body=body,
        image=spec["image"],
        jsonld=jsonld,
        alternates=route_alternates(key),
        scripts=scripts,
        about=person_id(person),
        page_class=f"page-{key}",
    )


def all_apps_link(app, lang, prefix):
    """The way back from an app's page to the list of apps."""
    w = C.WORK_PAGES[listing_of(app)]["pages"][lang]
    return f'<a class="back-link" href="{prefix}{w["path"]}#{w["ids"]["apps"]}">{w["all_apps"]}</a>'


def studio_body(spec, lang, page, w, prefix):
    key = spec["key"]
    t = lambda s: typo(lang, s)  # noqa: E731
    ids = w["ids"]
    privacy_href = f"{prefix}{spec['privacy_path']}{w['privacy_anchor']}"

    specs = "".join(
        f'<div><dt>{t(label)}</dt><dd>{t(value)}</dd></div>'
        for value, label in w["specs"]
    )
    formats = "".join(
        f'<div><dt>{esc(fmt)}</dt><dd><h3>{t(title)}</h3><p>{t(desc)}</p></dd></div>'
        for fmt, title, desc in w["exports"]
    )
    support = (
        '<div class="buttons">'
        f'<a class="btn primary" href="{mailto(w["mail_subject"], spec["support_email"])}">'
        f'{spec["support_email"]}</a>'
    )
    if C.WHATSAPP_LINK:
        support += f'<a class="btn" {link(C.WHATSAPP_LINK)}>{page["cta_whatsapp"]}</a>'
    support += "</div>"

    return "\n".join([
        header(lang=lang, prefix=prefix, current=key),
        '<main id="main">',
        '<div class="wrap">'
        '<div class="app-intro"><div>'
        f'<h1>{t(w["heading"])}</h1>'
        f'<p class="lead">{t(w["lead"])}</p>'
        f'<p>{t(w["status"])}</p>'
        '<div class="buttons">'
        f'<a class="btn primary" href="#{ids["contact"]}">{t(w["cta_contact"])}</a>'
        f'<a class="btn" href="{privacy_href}">{t(w["cta_privacy"])}</a>'
        '</div></div>'
        f'{cover_img(spec["cover"], w["cover_alt"], prefix, eager=True)}</div>'
        f'<dl class="specs">{specs}</dl></div>',
        section(ids["features"], t(w["features_title"]), service_groups(w["pillars"], t)),
        section(
            ids["exports"], t(w["exports_title"]),
            f'<p>{t(w["exports_lead"])}</p><dl class="formats">{formats}</dl>',
        ),
        section(
            ids["privacy"], t(w["privacy_title"]),
            f'<p>{t(w["privacy_body"])}</p>',
            f'<a class="action" href="{privacy_href}">{t(w["privacy_cta"])}</a>',
        ),
        contact_section(
            ids["contact"], t(w["contact_title"]), support,
            lead=t(w["contact_lead"]), back=all_apps_link(key, lang, prefix),
        ),
        "</main>",
        footer(lang=lang, prefix=prefix, current=key),
    ])


def rhythm_body(spec, lang, page, w, prefix):
    t = lambda s: typo(lang, s)  # noqa: E731
    ids = w["ids"]
    features = "".join(
        '<article>'
        f'<h3>{t(title)}</h3><p>{t(text)}</p></article>'
        for title, text in w["features"]
    )
    return "\n".join([
        header(lang=lang, prefix=prefix, current=spec["key"]),
        '<main id="main">',
        '<div class="wrap app-intro"><div>'
        f'<p class="platform">{t(w["platform"])}</p>'
        f'<h1>{t(w["heading"])}</h1>'
        f'<p class="lead">{t(w["lead"])}</p>'
        '<div class="buttons">'
        f'<a class="btn primary" href="#{ids["features"]}"><span>{t(w["free"])}</span></a>'
        f'<a class="btn" href="#usta"><span>{t(w["usta"])}</span></a>'
        '</div></div>'
        '<figure class="rhythm-sample">'
        f'{cover_img(spec["cover"], w["cover_alt"], prefix, eager=True)}'
        f'<figcaption id="sample">{t(w["sample"])}</figcaption>'
        f'<audio controls preload="none" aria-labelledby="sample" src="{prefix}{spec["audio"]}"></audio>'
        '</figure></div>',
        section(ids["features"], t(w["free"]), f'<div class="columns">{features}</div>'),
        section(
            "usta", t(w["usta"]),
            f'<p class="lead">{t(w["upgrade"])}</p>',
            f'<p>{t(w["extras"])}</p>',
            f'<p>{t(w["mic"])}</p>',
            '<div class="buttons">'
            f'<a class="btn" href="{prefix}{spec["privacy_path"]}" hreflang="tr">{t(w["summary"]["privacy_link"])}</a>'
            f'<a class="btn" href="{prefix}{C.RITIM_TERMS["path"]}" hreflang="tr">{t(w["terms_link"])}</a>'
            '</div>',
        ),
        contact_section(
            ids["contact"], t(w["contact"]),
            contact_buttons(page, email_label=C.EMAIL, subject=w["heading"], booking=False),
            back=all_apps_link(spec["key"], lang, prefix),
        ),
        "</main>",
        footer(lang=lang, prefix=prefix, current=spec["key"]),
    ])


def app_page(key, lang):
    spec = C.APP_PAGES[key]
    page = C.PAGES[lang]
    w = spec["pages"][lang]
    prefix = prefix_of(w["path"])
    render_body = {"ritim": rhythm_body, "kasik": studio_body}[key]
    body = render_body(spec, lang, page, w, prefix)
    app_ld = app_node(spec, lang)
    listing = listing_of(key)
    jsonld = [
        app_ld,
        organisation(full=False),
        breadcrumbs(
            lang,
            (dict(page["nav"])[listing], route_path(listing, lang)),
            (w["heading"], w["path"]),
        ),
    ]
    return document(
        lang=lang,
        prefix=prefix,
        title=w["title"],
        description=w["description"],
        canonical=url(w["path"]),
        locale=page["locale"],
        body=body,
        image=spec["image"],
        jsonld=jsonld,
        alternates=route_alternates(key),
        about=app_ld["@id"],
        page_class="page-app",
        scripts=["assets/symbols.js"],
    )


def policy_clauses(sections, tag):
    items = []
    for heading, paragraphs in sections:
        paras = "".join(f"<p>{para}</p>" for para in paragraphs)
        items.append(f'<article class="policy-clause"><{tag}>{heading}</{tag}>{paras}</article>')
    return f'<div class="policy-clauses">{"".join(items)}</div>'


def rhythm_policy_page(policy, related):
    app = C.RITIM_APP
    path = policy["path"]
    prefix = prefix_of(path)
    tr = C.PAGES["tr"]
    app_path = route_path("ritim", "tr")
    body = "\n".join([
        header(lang="tr", prefix=prefix, current=None),
        '<main id="main">',
        '<div class="hero"><div class="wrap">',
        '<div class="app-hero-title">'
        f'<img class="app-icon" src="{prefix}{app["icon"]}" width="60" height="60" alt="">'
        f'<div><a class="subheading" href="{prefix}{app_path}">Ritim Kaşık</a>'
        f'<h1>{policy["heading"]}</h1></div></div>',
        '<div class="policy-meta">'
        f'<span>Son güncelleme: {policy["updated"]}</span>'
        f'<code>{app["package_id"]}</code>'
        f'<a href="mailto:{C.EMAIL}">{C.EMAIL}</a></div>',
        f'<a href="{prefix}{related["path"]}">{related["heading"]}</a>',
        policy_clauses(policy["sections"], "h2"),
        '</div></div></main>',
        footer(lang="tr", prefix=prefix, current=None),
    ])
    return document(
        lang="tr", prefix=prefix, title=policy["title"], description=policy["description"],
        canonical=url(path), locale=tr["locale"], body=body, image=app["image"],
        jsonld=[
            organisation(full=False),
            breadcrumbs("tr", ("Ritim Kaşık", app_path), (policy["heading"], path)),
        ],
        page_class="page-privacy",
    )


def privacy_page():
    """Authoritative bilingual (EN + TR) Privacy Policy page for Google Play Console."""
    p = C.KASIK_PRIVACY
    prefix = prefix_of(p["path"])

    def policy_block(block_id, block_lang, data):
        return (
            f'<section id="{block_id}" lang="{block_lang}" class="policy-lang">'
            '<div class="wrap">'
            f'<h2>{data["heading"]}</h2>'
            f'{policy_clauses(data["sections"], "h3")}'
            "</div></section>"
        )

    meta_bar = (
        '<div class="policy-meta">'
        f'<span><strong>Effective Date / Yürürlük:</strong> <code>{p["effective_date"]}</code></span>'
        f'<span><strong>Package ID:</strong> <code>{p["package_id"]}</code></span>'
        f'<span><strong>Contact / İletişim:</strong> '
        f'<a href="mailto:{p["contact_email"]}">{p["contact_email"]}</a></span>'
        "</div>"
    )

    body = "\n".join([
        header(lang="tr", prefix=prefix, current=None),
        '<main id="main">',
        '<div class="hero">'
        '<div class="wrap">'
        '<div class="app-hero-title">'
        f'<img class="app-icon" src="{prefix}{C.KASIK_APP["icon"]}" width="60" height="60" alt="" decoding="async">'
        '<div>'
        '<p class="subheading">Konya Spoon Studio / Konya Kaşığı Atölyesi</p>'
        '<h1>Privacy Policy / Gizlilik Politikası</h1>'
        "</div></div>"
        f"{meta_bar}"
        '<div class="buttons">'
        f'<a class="btn primary" href="#english"><span>English</span></a>'
        f'<a class="btn" href="#turkce"><span>Türkçe</span></a>'
        f'<a class="btn" href="{prefix}{route_path("kasik", "tr")}"><span>Konya Kaşığı Atölyesi</span></a>'
        f'<a class="btn" href="{prefix}{route_path("kasik", "en")}"><span>Konya Spoon Studio (EN)</span></a>'
        "</div></div></div>",
        policy_block("english", "en", p["english"]),
        policy_block("turkce", "tr", p["turkish"]),
        "</main>",
        footer(lang="tr", prefix=prefix, current=None),
    ])
    jsonld = [
        organisation(full=False),
        breadcrumbs(
            "tr",
            ("Konya Kaşığı", route_path("kasik", "tr")),
            ("Privacy Policy / Gizlilik Politikası", p["path"]),
        ),
    ]
    return document(
        lang="en",
        prefix=prefix,
        title=p["title"],
        description=p["description"],
        canonical=url(p["path"]),
        locale="en_US",
        body=body,
        jsonld=jsonld,
        page_class="page-privacy",
    )


def redirect_page(src_path: str, dst_path: str) -> str:
    """Hash-preserving static redirect page for renamed legacy URLs."""
    prefix = prefix_of(src_path)
    rel_target = f"{prefix}{dst_path}"
    abs_target = url(dst_path)
    return (
        '<!doctype html>\n<html lang="tr">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="robots" content="noindex">\n'
        f'<link rel="canonical" href="{abs_target}">\n'
        f'<meta http-equiv="refresh" content="0; url={rel_target}">\n'
        f"<title>Yönlendiriliyor</title>\n"
        f'<script>location.replace("{rel_target}" + location.hash);</script>\n'
        "</head>\n<body>\n"
        f'<p><a href="{rel_target}">{abs_target}</a></p>\n'
        "</body>\n</html>\n"
    )


def not_found_page():
    page = C.PAGES["tr"]
    body = "\n".join([
        header(lang="tr", prefix="/", current=None),
        '<main id="main"><div class="hero">'
        '<div class="wrap">',
        '<p class="subheading">404</p>',
        "<h1>Sayfa bulunamadı.</h1>",
        '<p class="lead"><span lang="en">Page not found.</span> '
        '<span lang="fr">Page introuvable.</span></p>',
        '<div class="buttons">'
        f'<a class="btn primary" href="/"><span>Ana sayfa</span></a>'
        f'<a class="btn" href="/en/"><span>Home</span></a>'
        f'<a class="btn" href="/fr/"><span>Accueil</span></a>'
        "</div></div></div></main>",
        footer(lang="tr", prefix="/", current=None),
    ])
    return document(
        lang="tr",
        prefix="/",
        title="Sayfa bulunamadı",
        description=page["description"],
        canonical=None,
        locale="tr_TR",
        body=body,
        index=False,
    )


def sitemap(lastmod, extras):
    urls = "".join(
        f"<url><loc>{url(p)}</loc><lastmod>{day}</lastmod>{extras.get(p, '')}</url>\n"
        for p, day in lastmod.items()
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        f"{urls}</urlset>\n"
    )


def sitemap_extras():
    def links(alternates):
        return "".join(
            f'<xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>'
            for h, u in alternates
        )

    extras = {C.PAGES[lang]["path"]: links(home_alternates()) for lang in C.LANGS}
    for key, spec in C.WORK_PAGES.items():
        stems = [s for p in spec.get("products", ()) for s in p["photos"]]
        stems += [s for s, _ in spec.get("album", ())]
        photos = "".join(
            f"<image:image><image:loc>{url(spec['photo_dir'])}{stem}-2000.jpg"
            "</image:loc></image:image>"
            for stem in dict.fromkeys(stems)
        )
        for lang in C.LANGS:
            extras[route_path(key, lang)] = links(route_alternates(key)) + photos
    for key in C.APP_PAGES:
        for lang in C.LANGS:
            extras[route_path(key, lang)] = links(route_alternates(key))
    return extras


NOT_PAGES = ("README.md", "build.py", "content.py", "woodwork_photos.py", "tools/")


def write(path: str, text: str) -> bool:
    target = ROOT / path
    changed = not target.exists() or target.read_text(encoding="utf-8") != text
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"wrote {path}")
    return changed


def main() -> None:
    pages = {
        C.PAGES[lang]["path"]: lambda lang=lang: home_page(lang) for lang in C.LANGS
    }
    pages.update({
        route_path(key, lang): lambda key=key, lang=lang: work_page(key, lang)
        for key in C.WORK_PAGES
        for lang in C.LANGS
    })
    pages.update({
        route_path(key, lang): lambda key=key, lang=lang: app_page(key, lang)
        for key in C.APP_PAGES
        for lang in C.LANGS
    })
    pages[C.KASIK_PRIVACY["path"]] = privacy_page
    pages[C.RITIM_PRIVACY["path"]] = lambda: rhythm_policy_page(C.RITIM_PRIVACY, C.RITIM_TERMS)
    pages[C.RITIM_TERMS["path"]] = lambda: rhythm_policy_page(C.RITIM_TERMS, C.RITIM_PRIVACY)

    old = ROOT / "sitemap.xml"
    known = dict(
        re.findall(
            r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>",
            old.read_text(encoding="utf-8") if old.exists() else "",
        )
    )
    today = date.today().isoformat()
    lastmod = {}
    for path, make in pages.items():
        changed = write(f"{path}index.html", make())
        lastmod[path] = today if changed or url(path) not in known else known[url(path)]

    for src, dst in C.REDIRECTS:
        write(f"{src}index.html", redirect_page(src, dst))

    write("404.html", not_found_page())
    write("sitemap.xml", sitemap(lastmod, sitemap_extras()))
    private = "".join(f"Disallow: /{name}\n" for name in NOT_PAGES)
    write(
        "robots.txt",
        f"User-agent: *\nAllow: /\n{private}\nSitemap: {url('sitemap.xml')}\n",
    )


if __name__ == "__main__":
    main()
