#!/usr/bin/env python3
"""Build the static site for yuxaconsultancy.com.

    python3 build.py

Reads content.py and writes, next to this file:
- Home pages: index.html, en/, fr/
- Practice pages: matematik/, en/maths/, fr/maths/; sanat/, en/art/, fr/art/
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

import content as C

ROOT = Path(__file__).resolve().parent
NBSP, NNBSP = "\u00a0", "\u202f"  # no-break space, narrow no-break space
JOINER = "\u2060"  # word joiner: no line break on either side

LANG_NAMES = {"tr": "Türkçe", "en": "English", "fr": "Français"}

# Inline SVG UI and domain icons (24 x 24 viewBox, stroke-based except social marks).
ICONS = {
    "education": (
        '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M12 3L2 8.5l10 5.5 10-5.5L12 3z"/>'
        '<path d="M6 11v5.2c0 1.4 2.7 2.8 6 2.8s6-1.4 6-2.8V11"/>'
        '<path d="M22 8.5V15"/></svg>'
    ),
    "lean": (
        '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M6 4l4 0 8 16"/>'
        '<path d="M12.2 12.2L6.5 20"/>'
        '<path d="M15.5 6.5l2 2 4-4"/></svg>'
    ),
    "solutions": (
        '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">'
        '<circle cx="6" cy="12" r="2.5"/>'
        '<circle cx="18" cy="6" r="2.5"/>'
        '<circle cx="18" cy="18" r="2.5"/>'
        '<path d="M8.3 10.9l7.4-3.8M8.3 13.1l7.4 3.8M18 8.5v7"/></svg>'
    ),
    "commissions": (
        '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M12 3c4.2 2.4 7 6.3 7 10.2A7 7 0 0 1 5 13.2C5 9.3 7.8 5.4 12 3z"/>'
        '<path d="M12 8v12M12 13l3-2.5M12 15.5l-3-2.5"/></svg>'
    ),
    "workshops": (
        '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">'
        '<circle cx="12" cy="12" r="8.5"/>'
        '<circle cx="12" cy="12" r="4.5"/>'
        '<circle cx="12" cy="12" r="1.2" fill="currentColor" stroke="none"/></svg>'
    ),
    "geometry": (
        '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M4 18C6.5 7 17.5 7 20 18"/>'
        '<path d="M4 18L12 5l8 13" stroke-dasharray="2.5 2.5"/>'
        '<circle cx="4" cy="18" r="1.8" fill="currentColor"/>'
        '<circle cx="12" cy="5" r="1.8" fill="currentColor"/>'
        '<circle cx="20" cy="18" r="1.8" fill="currentColor"/></svg>'
    ),
    "studio": (
        '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M12 2.5L20 7v10l-8 4.5L4 17V7l8-4.5z"/>'
        '<path d="M12 12l8-5M12 12L4 7M12 12v9.5"/></svg>'
    ),
    "shield": (
        '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M12 2.8l7.5 3.2v5.8c0 4.6-3.1 8.4-7.5 9.6-4.4-1.2-7.5-5-7.5-9.6V6L12 2.8z"/>'
        '<path d="M8.8 12.2l2.2 2.2 4.4-4.4"/></svg>'
    ),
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
    "chevron": (
        '<svg class="ico ico-sm" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M9 6l6 6-6 6"/></svg>'
    ),
    "external": (
        '<svg class="ico ico-sm" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M14 5h5v5M19 5l-9 9M10 6H6a1 1 0 0 0-1 1v11a1 1 0 0 0 1 1h11a1 1 0 0 0 1-1v-4"/></svg>'
    ),
}

# Pre-paint theme initializer (respects saved preference, falls back to prefers-color-scheme).
THEME_INIT_SCRIPT = (
    '<script>try{var t=localStorage.getItem("yuxa-theme");'
    'if(t==="dark"||t==="light")document.documentElement.dataset.theme=t;}catch(e){}</script>'
)


def typo(lang: str, text: str) -> str:
    """Unbreakable spaces between numbers and units, unbreakable ranges of
    numbers; French spacing rules."""
    text = re.sub(r"(\d) (TL|dk|min|h|mm|cm³|mL|ml)\b", r"\1" + NBSP + r"\2", text)
    text = re.sub(r"(\d)–(\d)", r"\1" + JOINER + "–" + JOINER + r"\2", text)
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
    return (
        f'<img src="{prefix}{path}" width="{width}" height="{height}" '
        f'alt="{esc(alt)}" decoding="async"'
        + (' fetchpriority="high"' if eager else ' loading="lazy"')
        + ">"
    )


SIZES = {}


def copy_size(path: str) -> tuple[int, int]:
    if path not in SIZES:
        if not (ROOT / path).exists():
            raise SystemExit(
                f"{path} is missing: run `make photos` in the private repository"
            )
        SIZES[path] = jpeg_size(ROOT / path)
    return SIZES[path]


def gallery_image(spec, stem: str, alt: str, prefix: str, eager: bool = False):
    path = f"{spec['photo_dir']}{stem}"
    width, height = copy_size(f"{path}-1000.jpg")
    small = copy_size(f"{path}-400.jpg")[0]
    copy_size(f"{path}-2000.jpg")
    ratio = width / height
    tag = (
        f'<img src="{prefix}{path}-1000.jpg" '
        f'srcset="{prefix}{path}-400.jpg {small}w, {prefix}{path}-1000.jpg {width}w" '
        f'sizes="{round(ratio * 270)}px" width="{width}" height="{height}" '
        f'alt="{esc(alt)}" decoding="async"'
        + ("" if eager else ' loading="lazy"')
        + ">"
    )
    return tag, ratio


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
        '<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#151918">',
        '<meta name="theme-color" media="(prefers-color-scheme: light)" content="#eef5e5">',
        f'<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">',
        f'<link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">',
        THEME_INIT_SCRIPT,
    ]
    for font in ("Go-Regular", "Go-Medium", "SourceSerif4-Semibold"):
        head.append(
            f'<link rel="preload" href="{prefix}assets/fonts/{font}.woff2" as="font" '
            'type="font/woff2" crossorigin>'
        )
    head.append(f'<link rel="stylesheet" href="{prefix}assets/style.css">')
    all_scripts = ("assets/motion.js", *scripts)
    head += [f'<script src="{prefix}{path}" defer></script>' for path in all_scripts]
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
    """Glassmorphic sticky site header with wordmark, nav links, language switcher
    and light/dark theme toggle."""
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

    sections = []
    for key, label in page["nav"]:
        if key in C.WORK_PAGES or key in C.APP_PAGES:
            href = f"{prefix}{route_path(key, lang)}"
        else:
            href = f"{base}#{ids[key]}"
        mark = ' aria-current="page"' if key == current else ""
        sections.append(f'<a href="{href}"{mark}>{label}</a>')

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
        f'<button type="button" class="theme-toggle" '
        f'aria-label="{esc(page["theme_toggle"])}" title="{esc(page["theme_toggle"])}">'
        f'{ICONS["sun"]}{ICONS["moon"]}</button>'
    )
    return (
        f'<a class="skip" href="#main">{page["skip"]}</a>\n'
        '<header class="site"><div class="wrap">\n'
        f'<a class="wordmark" href="{home}"><span class="mark" aria-hidden="true"></span>YUXA</a>\n'
        f'<nav class="sections" aria-label="{page["nav_label"]}">{"".join(sections)}</nav>\n'
        f'<div class="header-tools">'
        f'<nav class="langs" aria-label="Dil, Language, Langue">{"".join(langs)}</nav>'
        f'{theme_btn}</div>\n'
        "</div></header>"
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
        f'<a class="btn{" primary" if primary else ""}" {attrs}><span>{label}</span>{ICONS["chevron"]}</a>'
        for attrs, label, primary in links
    )
    return f'<div class="buttons">{items}</div>'


def social_pills(*, include_youtube=True, compact=False):
    """Prominent icon-and-handle social pills."""
    pills = []
    for key, name, handle, href in C.SOCIAL:
        if key == "youtube" and not include_youtube:
            continue
        cls = f"social-pill social-{key}"
        label = f'<span class="social-name">{name}</span>'
        if not compact:
            label += f'<span class="social-handle">{handle}</span>'
        pills.append(
            f'<a class="{cls}" {link(href, "noopener me")}>{ICONS[key]}{label}</a>'
        )
    return f'<div class="social-pills">{"".join(pills)}</div>'


def section(anchor, title, *parts, kicker=None, cls=""):
    """A section of a page: anchor, optional kicker, heading and content."""
    attrs = []
    if anchor:
        attrs.append(f'id="{anchor}"')
    if cls:
        attrs.append(f'class="{cls}"')
    opening = f'<section {" ".join(attrs)}>' if attrs else "<section>"
    kicker_html = f'<p class="kicker">{kicker}</p>' if kicker else ""
    heading_html = f"<h2>{title}</h2>" if title else ""
    header_block = f'<div class="section-head">{kicker_html}{heading_html}</div>' if (kicker_html or heading_html) else ""
    return "\n".join([f'{opening}<div class="wrap">', header_block, *parts, "</div></section>"])


def footer(text):
    """Site footer with copyright and crisp icon-labelled social links."""
    social = "".join(
        f'<li><a class="footer-social-{key}" {link(href, "noopener me")}>{ICONS[key]}<span>{name}</span></a></li>'
        for key, name, _, href in C.SOCIAL
    )
    social_html = f'<ul class="social">{social}</ul>' if social else ""
    return (
        '<footer class="site"><div class="wrap">'
        f'<p class="copyright">{text}</p>{social_html}</div></footer>'
    )


def render_pillars(offers, t):
    """Render structured service/capability pillars with domain icons and
    non-bullet 2-column feature tiles."""
    cards = []
    for offer in offers:
        anchor = f' id="{offer["id"]}"' if "id" in offer else ""
        accent = offer.get("accent", "emerald")
        icon_html = ICONS.get(offer.get("icon", "solutions"), "")
        body = f'<p class="pillar-body">{t(offer["body"])}</p>' if "body" in offer else ""
        tiles = "".join(
            '<div class="feature-tile">'
            f'<h4 class="feature-title">{t(title)}</h4>'
            f'<p class="feature-detail">{t(detail)}</p>'
            "</div>"
            for title, detail in offer["features"]
        )
        cards.append(
            f'<article class="pillar accent-{accent}"{anchor} data-spotlight data-reveal>'
            '<div class="pillar-head">'
            f'<span class="icon-badge">{icon_html}</span>'
            f'<div class="pillar-intro"><h3>{t(offer["title"])}</h3>{body}</div>'
            "</div>"
            f'<div class="feature-grid">{tiles}</div>'
            "</article>"
        )
    return f'<div class="pillars">{"".join(cards)}</div>'


def youtube_showcase(lang, prefix, *, compact=False):
    """Prominent YouTube channel showcase (full band on Home, compact card on Maths)."""
    yt = C.YOUTUBE
    w = yt["pages"][lang]
    t = lambda s: typo(lang, s)  # noqa: E731
    if compact:
        return (
            '<div class="yt-compact" data-spotlight data-reveal>'
            f'<a class="yt-thumb" {link(yt["url"], "noopener me")}>'
            f'{cover_img(yt["banner"], w["banner_alt"], prefix)}'
            f'<span class="play-badge" aria-hidden="true">{ICONS["youtube"]}</span>'
            "</a>"
            '<div class="yt-compact-copy">'
            f'<p class="kicker kicker-rose">{t(w["kicker"])} / {yt["handle"]}</p>'
            f'<h3>{t(w["compact_title"])}</h3>'
            f'<p>{t(w["compact_text"])}</p>'
            f'<div class="buttons"><a class="btn btn-youtube" {link(yt["url"], "noopener me")}>'
            f'{ICONS["youtube"]}<span>{t(w["cta"])}</span>{ICONS["external"]}</a></div>'
            "</div></div>"
        )

    series_cards = "".join(
        '<div class="series-card" data-spotlight data-reveal>'
        f'<span class="series-num" aria-hidden="true">0{idx}</span>'
        f'<h3>{t(title)}</h3>'
        f'<p>{t(desc)}</p>'
        "</div>"
        for idx, (title, desc) in enumerate(w["series"], start=1)
    )
    return (
        '<div class="yt-showcase" data-reveal>'
        '<div class="yt-stage">'
        f'<a class="yt-banner-frame" {link(yt["url"], "noopener me")}>'
        f'{cover_img(yt["banner"], w["banner_alt"], prefix)}'
        '<span class="yt-banner-overlay">'
        f'<span class="yt-play-orb">{ICONS["youtube"]}</span>'
        f'<span class="yt-handle-chip">{yt["handle"]}</span>'
        "</span></a>"
        '<div class="yt-copy">'
        f'<p class="kicker kicker-rose">{t(w["kicker"])}</p>'
        f'<h2>{t(w["title"])}</h2>'
        f'<p class="yt-lead">{t(w["lead"])}</p>'
        '<div class="yt-actions">'
        f'<a class="btn btn-youtube" {link(yt["url"], "noopener me")}>'
        f'{ICONS["youtube"]}<span>{t(w["cta"])}</span>{ICONS["external"]}</a>'
        "</div>"
        '<div class="yt-elsewhere">'
        f'<span class="meta-label">{t(w["secondary_label"])}</span>'
        f'{social_pills(include_youtube=False)}'
        "</div></div></div>"
        f'<div class="series-grid">{series_cards}</div>'
        "</div>"
    )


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


def app_spotlight(spec, lang, prefix):
    t = lambda s: typo(lang, s)  # noqa: E731
    w = spec["pages"][lang]
    promo = w["home_promo"]
    app_href = f"{prefix}{w['path']}"
    privacy_link = ""
    if "privacy_path" in spec:
        privacy_href = f"{prefix}{spec['privacy_path']}{w.get('privacy_anchor', '')}"
        privacy_link = (
            f'<a class="btn" href="{privacy_href}"><span>{t(promo["privacy_link"])}</span>{ICONS["chevron"]}</a>'
        )
    promo_chips = "".join(f'<span class="chip">{t(c)}</span>' for c in promo["chips"])
    return (
        f'<article class="app-spotlight app-spotlight-{spec["key"]}" data-spotlight data-reveal>'
        '<div class="app-spotlight-copy">'
        '<div class="app-spotlight-head">'
        f'<img class="app-icon-sm" src="{prefix}{spec["icon"]}" width="56" height="56" alt="" decoding="async">'
        f'<div><p class="kicker kicker-amber">{t(promo["kicker"])}</p>'
        f'<h2><a href="{app_href}">{t(w["heading"])}</a></h2></div>'
        "</div>"
        f'<p class="app-spotlight-sub">{t(promo["subtitle"])}</p>'
        f'<p>{t(promo["text"])}</p>'
        f'<div class="chips">{promo_chips}</div>'
        '<div class="buttons">'
        f'<a class="btn primary" href="{app_href}"><span>{t(promo["cta"])}</span>{ICONS["chevron"]}</a>'
        f'{privacy_link}</div></div>'
        f'<a class="app-spotlight-visual" href="{app_href}" aria-label="{esc(t(w["heading"]))}">'
        f'{cover_img(spec["cover"], w["cover_alt"], prefix)}'
        "</a></article>"
    )


def home_page(lang):
    page = C.PAGES[lang]
    t = lambda s: typo(lang, s)  # noqa: E731
    prefix = prefix_of(page["path"])
    hero = page["hero"]

    # Practice panels (Maths & Art).
    panels = []
    for idx, person in enumerate(C.TEAM):
        spec = C.WORK_PAGES[person["page"]]
        panel = spec["pages"][lang]["panel"]
        target = f"{prefix}{route_path(person['page'], lang)}"
        accent = spec.get("accent", "emerald")
        chips = "".join(f'<span class="chip">{t(item)}</span>' for item in panel["highlights"])
        panels.append(
            f'<article class="panel accent-{accent}" data-spotlight data-reveal>'
            f'<a class="cover" href="{target}" tabindex="-1" aria-hidden="true">'
            f'{cover_img(spec["cover"], panel["alt"], prefix, eager=(idx == 0))}</a>'
            '<div class="panel-body">'
            f'<p class="kicker">{person["name"]}</p>'
            f'<h3><a href="{target}">{t(panel["title"])}</a></h3>'
            f'<p class="panel-text">{t(panel["text"])}</p>'
            f'<div class="chips">{chips}</div>'
            f'<p class="panel-cta"><a class="btn" href="{target}">'
            f'<span>{t(panel["link"])}</span>{ICONS["chevron"]}</a></p>'
            "</div></article>"
        )

    app_band = "".join(app_spotlight(app, lang, prefix) for app in C.APP_PAGES.values())
    upcoming = "".join(
        f'<p><span class="label">{t(page["upcoming_label"])}</span> '
        f'<strong>{t(event["title"])}</strong> {t(event["text"])} '
        f'<a href="{prefix}{route_path(event["page"], lang)}">{t(event["link"])}</a></p>'
        for event in page["upcoming"]
    )

    contact_card = (
        '<div class="contact-card" data-spotlight data-reveal>'
        '<div class="contact-copy">'
        f'<p class="kicker">{t(page["contact_kicker"])}</p>'
        f'<h2>{t(page["contact_title"])}</h2>'
        f'<p class="contact-lead">{t(page["contact_lead"])}</p>'
        f'{contact_buttons(page, email_label=C.EMAIL, booking=True)}'
        "</div>"
        '<div class="contact-social">'
        f'<p class="meta-label">{t(page["social_label"])}</p>'
        f'{social_pills(include_youtube=True)}'
        "</div></div>"
    )

    body = "\n".join([
        header(lang=lang, prefix=prefix, current="home"),
        '<main id="main">',
        '<section class="home-hero"><div class="hero-aurora" aria-hidden="true"></div>'
        '<div class="wrap">'
        f'<p class="eyebrow">{t(hero["eyebrow"])}</p>'
        f'<h1>{t(hero["title"])}</h1>'
        f'<p class="lead">{t(hero["lead"])}</p>'
        '<div class="buttons">'
        f'<a class="btn primary" href="#{page["ids"]["contact"]}">'
        f'<span>{t(hero["cta_primary"])}</span>{ICONS["chevron"]}</a>'
        f'<a class="btn btn-youtube" {link(C.YOUTUBE["url"], "noopener me")}>'
        f'{ICONS["youtube"]}<span>{t(hero["cta_youtube"])}</span>{ICONS["external"]}</a>'
        "</div></div></section>",
        section(
            None,
            t(page["practices_title"]),
            f'<div class="panels">{"".join(panels)}</div>',
            kicker=t(page["practices_kicker"]),
            cls="band-practices",
        ),
        f'<section class="band-app"><div class="wrap">{app_band}</div></section>',
        f'<section id="{page["ids"]["youtube"]}" class="band-youtube">'
        f'<div class="wrap">{youtube_showcase(lang, prefix, compact=False)}</div></section>',
        f'<div class="upcoming"><div class="wrap">{upcoming}</div></div>' if upcoming else "",
        f'<section id="{page["ids"]["contact"]}" class="band-contact">'
        f'<div class="wrap">{contact_card}</div></section>',
        "</main>",
        footer(t(page["footer"])),
    ])
    jsonld = [
        website(),
        organisation(),
        *(person_node(m, lang) for m in C.TEAM),
        *(app_node(app, lang) for app in C.APP_PAGES.values()),
    ]
    return document(
        lang=lang,
        prefix=prefix,
        title=page["title"],
        tab_title=C.HOME_TAB_TITLE,
        description=page["description"],
        canonical=url(page["path"]),
        locale=page["locale"],
        body=body,
        jsonld=jsonld,
        alternates=home_alternates(),
        about=ORGANISATION,
        page_class="page-home",
    )


EAGER_PHOTOS = 3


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


def gallery(spec, lang, prefix, photos, eager=0):
    figures = []
    for n, (stem, key) in enumerate(photos):
        text = product_name(spec, key, lang)
        alt = typo(lang, spec["photo_alt"][lang].format(text))
        img, ratio = gallery_image(spec, stem, alt, prefix, eager=n < eager)
        figures.append(
            f'<figure style="--r:{ratio:.3f}">'
            f'<a href="{prefix}{spec["photo_dir"]}{stem}-2000.jpg">{img}</a>'
            f"<figcaption>{esc(typo(lang, text))}</figcaption></figure>"
        )
    return '<div class="gallery">' + "".join(figures) + "</div>"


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
            path = f"{spec['photo_dir']}{product['photos'][0]}-400.jpg"
            width, height = copy_size(path)
            tabs.append(
                f'<li><a class="tab" href="#{product["slug"]}">'
                f'<img src="{prefix}{path}" width="{width}" height="{height}" '
                f'alt="" decoding="async" loading="lazy">'
                f"<span>{esc(t(name))}</span></a></li>"
            )
        groups.append(
            f'<div class="shelf-group"><h3>{t(names[k])}</h3>'
            f'<ul>{"".join(tabs)}</ul></div>'
        )
    panels = []
    for n, product in enumerate(spec["products"]):
        slug, photos = product["slug"], product["photos"]
        name = product_name(spec, slug, lang)
        panels.append(
            f'<div class="product" id="{slug}">'
            f'<h3>{esc(t(name))} <span class="count">'
            f'{t(w["count"].format(len(photos)))}</span></h3>'
            + gallery(
                spec,
                lang,
                prefix,
                [(s, slug) for s in photos],
                eager=EAGER_PHOTOS if n == 0 else 0,
            )
            + "</div>"
        )
    return (
        '<div class="shelf-and-products">'
        f'<nav class="shelf" aria-label="{esc(w["index_label"])}">{"".join(groups)}</nav>'
        f'<div class="products">{"".join(panels)}</div></div>'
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
    accent = spec.get("accent", "emerald")

    sections, scripts = [], []
    if "products" in spec:
        sections.append(
            section(
                ids["gallery"],
                t(w["gallery_title"]),
                products(spec, lang, prefix, w),
                "" if "album" in spec else viewer(lang, w["gallery_title"]),
                kicker=t(w["gallery_kicker"]) if "gallery_kicker" in w else None,
            )
        )
        scripts.append("assets/products.js")
    if "album" in spec:
        sections.append(
            section(
                ids["album"],
                t(w["album_title"]),
                gallery(spec, lang, prefix, spec["album"]),
                viewer(lang, w["gallery_title"]),
                kicker=t(w["album_kicker"]) if "album_kicker" in w else None,
            )
        )
    if "products" in spec or "album" in spec:
        scripts.append("assets/viewer.js")

    sections.append(
        section(
            ids["offers"],
            t(w["offers_title"]),
            render_pillars(w["offers"], t),
            kicker=t(w["offers_kicker"]) if "offers_kicker" in w else None,
        )
    )

    if spec.get("show_youtube"):
        sections.append(
            f'<section class="band-callout"><div class="wrap">'
            f'{youtube_showcase(lang, prefix, compact=True)}</div></section>'
        )

    if spec.get("show_kasik_callout") and "kasik_callout" in w:
        kc = w["kasik_callout"]
        kasik_href = f"{prefix}{route_path('kasik', lang)}"
        callout = (
            '<div class="cross-callout accent-amber" data-spotlight data-reveal>'
            f'<img class="app-icon-sm" src="{prefix}{C.KASIK_APP["icon"]}" width="60" height="60" alt="" decoding="async">'
            '<div class="cross-callout-copy">'
            f'<p class="kicker kicker-amber">{t(kc["kicker"])}</p>'
            f'<h3>{t(kc["title"])}</h3>'
            f'<p>{t(kc["text"])}</p>'
            "</div>"
            f'<a class="btn primary" href="{kasik_href}"><span>{t(kc["link"])}</span>{ICONS["chevron"]}</a>'
            "</div>"
        )
        sections.append(f'<section class="band-callout"><div class="wrap">{callout}</div></section>')

    contact_card = (
        '<div class="contact-card" data-spotlight data-reveal>'
        '<div class="contact-copy">'
        f'<p class="kicker">{t(page["contact_kicker"])}</p>'
        f'<h2>{t(w["contact_title"])}</h2>'
        f'<p class="contact-lead">{t(w["contact_lead"])}</p>'
        f'{contact_buttons(page, email_label=C.EMAIL, **buttons)}'
        f'<p class="back-link"><a href="{prefix}{page["path"]}">{t(page["back"])}</a></p>'
        "</div>"
        '<div class="contact-social">'
        f'<p class="meta-label">{t(page["social_label"])}</p>'
        f'{social_pills(include_youtube=True)}'
        "</div></div>"
    )
    sections.append(
        f'<section id="{ids["contact"]}" class="band-contact">'
        f'<div class="wrap">{contact_card}</div></section>'
    )

    body = "\n".join([
        header(lang=lang, prefix=prefix, current=key),
        '<main id="main">',
        f'<div class="hero {spec["ornament"]} hero-{accent}"><div class="hero-aurora" aria-hidden="true"></div>'
        '<div class="wrap">',
        f'<p class="kicker">{t(w["kicker"])}</p>',
        f'<h1>{t(w["heading"])}</h1>',
        f'<p class="lead">{t(w["lead"])}</p>' if "lead" in w else "",
        contact_buttons(page, email_label=page["cta_email"], **buttons),
        "</div></div>",
        *sections,
        "</main>",
        footer(t(page["footer"])),
    ])
    jsonld = [
        person_node(person, lang),
        organisation(full=False),
        breadcrumbs(lang, (dict(page["nav"])[key], w["path"])),
    ]
    if "products" in spec:
        jsonld += photo_nodes(spec, lang)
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


def studio_body(spec, lang, page, w, prefix):
    key = spec["key"]
    t = lambda s: typo(lang, s)  # noqa: E731
    ids = w["ids"]
    privacy_href = f"{prefix}{spec['privacy_path']}{w['privacy_anchor']}"

    badges = "".join(f'<span class="status-pill">{t(b)}</span>' for b in w["status_badges"])
    specs_bar = "".join(
        '<div class="spec-cell">'
        f'<span class="spec-value">{t(val)}</span>'
        f'<span class="spec-label">{t(lbl)}</span>'
        "</div>"
        for val, lbl in w["specs"]
    )
    showcase = (
        '<div class="cad-showcase" data-reveal>'
        f'<div class="cad-plate">{cover_img(spec["cover"], w["cover_alt"], prefix, eager=True)}</div>'
        f'<div class="spec-strip">{specs_bar}</div>'
        "</div>"
    )

    export_cards = "".join(
        '<article class="export-card" data-spotlight data-reveal>'
        f'<span class="format-tag">{esc(fmt)}</span>'
        f'<h3>{t(title)}</h3>'
        f'<p>{t(desc)}</p>'
        "</article>"
        for fmt, title, desc in w["exports"]
    )

    privacy_facts = "".join(
        '<div class="privacy-fact">'
        f'<h4>{t(title)}</h4>'
        f'<p>{t(desc)}</p>'
        "</div>"
        for title, desc in w["privacy_facts"]
    )
    privacy_band = (
        '<div class="privacy-card" data-spotlight data-reveal>'
        '<div class="privacy-head">'
        f'<span class="icon-badge icon-badge-emerald">{ICONS["shield"]}</span>'
        '<div>'
        f'<p class="kicker">{t(w["privacy_kicker"])}</p>'
        f'<h2>{t(w["privacy_title"])}</h2>'
        f'<p class="privacy-body">{t(w["privacy_body"])}</p>'
        "</div></div>"
        f'<div class="privacy-facts">{privacy_facts}</div>'
        '<div class="privacy-footer">'
        f'<a class="btn primary" href="{privacy_href}">'
        f'<span>{t(w["privacy_cta"])}</span>{ICONS["chevron"]}</a>'
        f'<code class="pkg-id">{spec["package_id"]}</code>'
        "</div></div>"
    )

    contact_card = (
        '<div class="contact-card" data-spotlight data-reveal>'
        '<div class="contact-copy">'
        f'<p class="kicker">{t(page["contact_kicker"])}</p>'
        f'<h2>{t(w["contact_title"])}</h2>'
        f'<p class="contact-lead">{t(w["contact_lead"])}</p>'
        '<div class="buttons">'
        f'<a class="btn primary" href="{mailto(w["mail_subject"], spec["support_email"])}">'
        f'<span>{spec["support_email"]}</span>{ICONS["chevron"]}</a>'
        + (
            f'<a class="btn" {link(C.WHATSAPP_LINK)}><span>{page["cta_whatsapp"]}</span>{ICONS["chevron"]}</a>'
            if C.WHATSAPP_LINK
            else ""
        )
        + f'<a class="btn" href="{privacy_href}"><span>{t(w["cta_privacy"])}</span>{ICONS["chevron"]}</a>'
        + "</div>"
        f'<p class="back-link"><a href="{prefix}{page["path"]}">{t(page["back"])}</a></p>'
        "</div>"
        '<div class="contact-social">'
        f'<p class="meta-label">{t(page["social_label"])}</p>'
        f'{social_pills(include_youtube=True)}'
        "</div></div>"
    )

    return "\n".join([
        header(lang=lang, prefix=prefix, current=key),
        '<main id="main">',
        f'<div class="hero {spec["ornament"]} hero-amber"><div class="hero-aurora" aria-hidden="true"></div>'
        '<div class="wrap">'
        '<div class="app-hero-title">'
        f'<img class="app-icon-lg" src="{prefix}{spec["icon"]}" width="84" height="84" alt="" decoding="async">'
        '<div>'
        f'<p class="kicker kicker-amber">{t(w["kicker"])}</p>'
        f'<h1>{t(w["heading"])}</h1>'
        "</div></div>"
        f'<div class="status-pills">{badges}</div>'
        f'<p class="lead">{t(w["lead"])}</p>'
        '<div class="buttons">'
        f'<a class="btn primary" href="#{ids["contact"]}"><span>{t(w["cta_contact"])}</span>{ICONS["chevron"]}</a>'
        f'<a class="btn" href="{privacy_href}"><span>{t(w["cta_privacy"])}</span>{ICONS["chevron"]}</a>'
        "</div></div></div>",
        f'<section class="band-cad"><div class="wrap">{showcase}</div></section>',
        section(
            ids["features"],
            t(w["features_title"]),
            render_pillars(w["pillars"], t),
            kicker=t(w["features_kicker"]),
        ),
        section(
            ids["exports"],
            t(w["exports_title"]),
            f'<p class="section-lead">{t(w["exports_lead"])}</p>',
            f'<div class="exports-grid">{export_cards}</div>',
            kicker=t(w["exports_kicker"]),
        ),
        f'<section id="{ids["privacy"]}" class="band-privacy"><div class="wrap">{privacy_band}</div></section>',
        f'<section id="{ids["contact"]}" class="band-contact"><div class="wrap">{contact_card}</div></section>',
        "</main>",
        footer(t(page["footer"])),
    ])


def rhythm_body(spec, lang, page, w, prefix):
    t = lambda s: typo(lang, s)  # noqa: E731
    ids = w["ids"]
    features = "".join(
        '<article class="export-card" data-spotlight data-reveal>'
        f'<h3>{t(title)}</h3><p>{t(text)}</p></article>'
        for title, text in w["features"]
    )
    return "\n".join([
        header(lang=lang, prefix=prefix, current=spec["key"]),
        '<main id="main">',
        '<div class="hero hero-amber"><div class="hero-aurora" aria-hidden="true"></div>'
        '<div class="wrap rhythm-intro"><div>'
        f'<p class="kicker kicker-amber">{t(w["platform"])}</p>'
        f'<h1>{t(w["heading"])}</h1>'
        f'<p class="lead">{t(w["lead"])}</p>'
        '<div class="buttons">'
        f'<a class="btn primary" href="#{ids["features"]}"><span>{t(w["free"])}</span>{ICONS["chevron"]}</a>'
        f'<a class="btn" href="#usta"><span>{t(w["usta"])}</span></a>'
        '</div></div>'
        '<figure class="rhythm-sample">'
        f'{cover_img(spec["cover"], w["cover_alt"], prefix, eager=True)}'
        f'<figcaption id="sample">{t(w["sample"])}</figcaption>'
        f'<audio controls preload="metadata" aria-labelledby="sample" src="{prefix}{spec["audio"]}"></audio>'
        '</figure></div></div>',
        section(ids["features"], t(w["free"]), f'<div class="exports-grid">{features}</div>'),
        section(
            "usta", t(w["usta"]),
            f'<p class="section-lead">{t(w["upgrade"])}</p>',
            f'<p class="lead">{t(w["extras"])}</p>',
            f'<p>{t(w["mic"])}</p>',
            '<div class="buttons">'
            f'<a class="btn" href="{prefix}{spec["privacy_path"]}" hreflang="tr">{t(w["home_promo"]["privacy_link"])}</a>'
            f'<a class="btn" href="{prefix}{C.RITIM_TERMS["path"]}" hreflang="tr">{t(w["terms_link"])}</a>'
            '</div>',
        ),
        section(
            ids["contact"], t(w["contact"]),
            contact_buttons(page, email_label=C.EMAIL, subject=w["heading"], booking=False),
            cls="band-contact",
        ),
        "</main>",
        footer(t(page["footer"])),
    ])


def app_page(key, lang):
    spec = C.APP_PAGES[key]
    page = C.PAGES[lang]
    w = spec["pages"][lang]
    prefix = prefix_of(w["path"])
    render_body = {"ritim": rhythm_body, "kasik": studio_body}[key]
    body = render_body(spec, lang, page, w, prefix)
    app_ld = app_node(spec, lang)
    jsonld = [
        app_ld,
        organisation(full=False),
        breadcrumbs(lang, (dict(page["nav"])[key], w["path"])),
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
        '<div class="hero hero-amber"><div class="wrap">',
        '<div class="app-hero-title">'
        f'<img class="app-icon-sm" src="{prefix}{app["icon"]}" width="60" height="60" alt="">'
        f'<div><a class="kicker" href="{prefix}{app_path}">Ritim Kaşık</a>'
        f'<h1>{policy["heading"]}</h1></div></div>',
        '<div class="policy-meta">'
        f'<span>Son güncelleme: {policy["updated"]}</span>'
        f'<code>{app["package_id"]}</code>'
        f'<a href="mailto:{C.EMAIL}">{C.EMAIL}</a></div>',
        f'<a href="{prefix}{related["path"]}">{related["heading"]}</a>',
        policy_clauses(policy["sections"], "h2"),
        '</div></div></main>',
        footer(tr["footer"]),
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
            f'<p class="kicker">{data["subtitle"]}</p>'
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
        '<div class="hero spoon-blueprint hero-emerald"><div class="hero-aurora" aria-hidden="true"></div>'
        '<div class="wrap">'
        '<div class="app-hero-title">'
        f'<img class="app-icon-sm" src="{prefix}{C.KASIK_APP["icon"]}" width="60" height="60" alt="" decoding="async">'
        '<div>'
        '<p class="kicker">Konya Spoon Studio / Konya Kaşığı Atölyesi</p>'
        '<h1>Privacy Policy / Gizlilik Politikası</h1>'
        "</div></div>"
        f"{meta_bar}"
        '<div class="buttons">'
        f'<a class="btn primary" href="#english"><span>English</span>{ICONS["chevron"]}</a>'
        f'<a class="btn" href="#turkce"><span>Türkçe</span>{ICONS["chevron"]}</a>'
        f'<a class="btn" href="{prefix}{route_path("kasik", "tr")}"><span>Konya Kaşığı Atölyesi</span>{ICONS["chevron"]}</a>'
        f'<a class="btn" href="{prefix}{route_path("kasik", "en")}"><span>Konya Spoon Studio (EN)</span>{ICONS["chevron"]}</a>'
        "</div></div></div>",
        policy_block("english", "en", p["english"]),
        policy_block("turkce", "tr", p["turkish"]),
        "</main>",
        footer(typo("tr", C.PAGES["tr"]["footer"])),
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
        f"<title>Yönlendiriliyor – YUXA</title>\n"
        f'<script>location.replace("{rel_target}" + location.hash);</script>\n'
        "</head>\n<body>\n"
        f'<p><a href="{rel_target}">{abs_target}</a></p>\n'
        "</body>\n</html>\n"
    )


def not_found_page():
    page = C.PAGES["tr"]
    body = "\n".join([
        header(lang="tr", prefix="/", current=None),
        '<main id="main"><div class="hero hero-emerald"><div class="hero-aurora" aria-hidden="true"></div>'
        '<div class="wrap">',
        '<p class="kicker">404</p>',
        "<h1>Sayfa bulunamadı.</h1>",
        '<p class="lead"><span lang="en">Page not found.</span> '
        '<span lang="fr">Page introuvable.</span></p>',
        '<div class="buttons">'
        f'<a class="btn primary" href="/"><span>Ana sayfa</span>{ICONS["chevron"]}</a>'
        f'<a class="btn" href="/en/"><span>Home</span>{ICONS["chevron"]}</a>'
        f'<a class="btn" href="/fr/"><span>Accueil</span>{ICONS["chevron"]}</a>'
        "</div></div></div></main>",
        footer(typo("tr", page["footer"])),
    ])
    return document(
        lang="tr",
        prefix="/",
        title="Sayfa bulunamadı – YUXA Consultancy",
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
