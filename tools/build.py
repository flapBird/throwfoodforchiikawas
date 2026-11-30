# -*- coding: utf-8 -*-
"""
Build script for throwfoodforchiikawas.site
Generates the static site into public/: HTML pages, sitemap.xml, robots.txt, og image.

Run:  python3 tools/build.py
"""
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import assets
import content_en
import content_ja

SITE = "https://throwfoodforchiikawas.site"
GAME_URL = "https://www.roblox.com/games/117777618936777/Throw-Food-for-Chiikawas"
GROUP_URL = "https://www.roblox.com/groups/413755066/Chiikawa-Unofficial"
LASTMOD = "2026-11-29"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "public")

FAVICON_SVG = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
    "%3Crect width='64' height='64' rx='14' fill='%23FDECF1'/%3E"
    "%3Ccircle cx='32' cy='22' r='9' fill='%23F27EA0'/%3E"
    "%3Ccircle cx='32' cy='40' r='11' fill='%23FFF'/%3E"
    "%3Ccircle cx='32' cy='40' r='11' fill='none' stroke='%23F27EA0' stroke-width='2.5'/%3E"
    "%3Ccircle cx='27' cy='37' r='1.8' fill='%2335322D'/%3E"
    "%3Ccircle cx='37' cy='37' r='1.8' fill='%2335322D'/%3E"
    "%3C/svg%3E"
)

# ---------------------------------------------------------------------------
# analytics: GA4 via GTM — runtime hostname guard
# fires ONLY on production hosts; localhost / private IPs / file: / *.pages.dev
# previews get no script injected and no external request at all.
# (No <noscript> iframe: it cannot be guarded, so JS-off visitors aren't tracked.)
# ---------------------------------------------------------------------------
GTM_ID = "GTM-TZ2WZL88"
PROD_HOSTS = ["throwfoodforchiikawas.site", "www.throwfoodforchiikawas.site"]

ANALYTICS_HTML = """<!-- Analytics: GA4 via GTM __GTM_ID__ (guarded — production hosts only) -->
<script>
(function(){
  var h = location.hostname, p = location.protocol;
  if (p === 'file:') return;
  var local = (h === 'localhost' || h === '::1' || h === '[::1]' ||
    h.slice(-6) === '.local' || h.slice(-10) === '.localhost' ||
    /^(10\\.|127\\.|0\\.|192\\.168\\.|169\\.254\\.|172\\.(1[6-9]|2[0-9]|3[01])\\.)/.test(h) ||
    h.indexOf('fe80:') === 0 || h.indexOf('fc') === 0 || h.indexOf('fd') === 0);
  var prod = __PROD_HOSTS__;
  if (local || prod.indexOf(h) === -1) return; /* no injection, no request */
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({'gtm.start': new Date().getTime(), event: 'gtm.js'});
  var s = document.createElement('script'); s.async = true;
  s.src = 'https://www.googletagmanager.com/gtm.js?id=__GTM_ID__';
  document.head.appendChild(s);
})();
</script>
<!-- End Analytics -->
""".replace("__GTM_ID__", GTM_ID).replace("__PROD_HOSTS__", json.dumps(PROD_HOSTS))

# ---------------------------------------------------------------------------
# ads: native banner — intentionally unguarded (user request, 2026-11-29):
# loads on ALL hosts incl. localhost / file: / previews so the ad can be
# previewed locally. The analytics guard above is unaffected.
# ---------------------------------------------------------------------------
AD_CONTAINER_ID = "container-7bacd27420fe105f86df2e1229a8bd69"
AD_SRC = "https://bauval.org/21/7bacd27420fe105f86df2e1229a8bd69"

ADS_HTML = """<!-- Native banner ad (unguarded by design — also loads locally for preview) -->
<div class="ad-native" role="complementary" aria-label="Advertisement">
  <span class="ad-label">__AD_LABEL__</span>
  <script async fetchpriority="high" data-cfasync="false" src="__AD_SRC__"></script>
  <div id="__AD_CONTAINER_ID__"></div>
</div>
""".replace("__AD_CONTAINER_ID__", AD_CONTAINER_ID).replace("__AD_SRC__", AD_SRC)

# ---------------------------------------------------------------------------
# _headers — Cloudflare Pages static file headers (written into public/).
# The default for these files was Cache-Control: max-age=0 + cf-cache-status:
# DYNAMIC, so every Googlebot/Bingbot fetch hit the origin and could time out
# intermittently ("Sitemap couldn't be fetched"). Give them an explicit
# content-type and a positive TTL so the edge caches them.
# ---------------------------------------------------------------------------
HEADERS_FILE = (
    "/sitemap.xml\n"
    "  Content-Type: application/xml; charset=utf-8\n"
    "  Cache-Control: public, max-age=3600\n"
    "\n"
    "/robots.txt\n"
    "  Content-Type: text/plain; charset=utf-8\n"
    "  Cache-Control: public, max-age=3600\n"
)

# ---------------------------------------------------------------------------
# page registry: (key, path, lang, title, desc, body, ja_counterpart)
#  lang: "en" or "ja"; ja_counterpart: "/" + ja path or None
# ---------------------------------------------------------------------------

def build_registry():
    pages = []

    en_counterpart = {
        "home": "/",
        "codes": "/codes/",
        "throw-power": "/throw-power/",
        "foods-and-areas": "/foods-and-areas/",
        "tier-list": "/tier-list/",
        "privacy": "/privacy/",
        "terms": "/terms/",
    }

    # EN pages that have a JA counterpart (keys mirrored in the JA set)
    ja_exists = set(en_counterpart.keys())

    ATTR_ALIAS = {"world-2": "WORLD2", "foods-and-areas": "FOODS_AREAS"}

    for key, path, title, desc in content_en.EN_PAGES_META:
        attr = ATTR_ALIAS.get(key, key.upper().replace("-", "_"))
        body = getattr(content_en, attr)
        # EN page's alternate = its JA counterpart path, if a JA version exists
        alt = ("/ja" + (path if path != "/" else "/")) if key in ja_exists else None
        pages.append({
            "key": key, "path": path, "lang": "en",
            "title": title, "desc": desc, "body": body,
            "alt": alt,
        })

    ATTR_ALIAS_JA = {"foods-and-areas": "FOODS_AREAS"}

    for key, path, title, desc in content_ja.JA_PAGES_META:
        attr = ATTR_ALIAS_JA.get(key, key.upper().replace("-", "_"))
        body = getattr(content_ja, attr)
        pages.append({
            "key": key, "path": path, "lang": "ja",
            "title": title, "desc": desc, "body": body,
            "alt": en_counterpart.get(key),
        })

    return pages


# ---------------------------------------------------------------------------
# html shell
# ---------------------------------------------------------------------------

NAV_EN = [
    ("Codes", "__SITE__/codes/"),
    ("Chiikawas", "__SITE__/all-chiikawas/"),
    ("Mutations", "__SITE__/mutations/"),
    ("World 2", "__SITE__/world-2/"),
    ("Throw Power", "__SITE__/throw-power/"),
    ("Foods", "__SITE__/foods-and-areas/"),
    ("Tier List", "__SITE__/tier-list/"),
]

NAV_JA = [
    ("ホーム", "__SITE__/ja/"),
    ("コード", "__SITE__/ja/codes/"),
    ("投げ方・パワー", "__SITE__/ja/throw-power/"),
    ("食べ物とエリア", "__SITE__/ja/foods-and-areas/"),
    ("ティアリスト", "__SITE__/ja/tier-list/"),
]


def footer(lang):
    if lang == "ja":
        return '''
<div class="foot">
  <div class="legal">
    <h4>ちいかわに食べ物を投げる 攻略Wiki</h4>
    <p>Robloxゲーム「ちいかわに食べ物を投げる（Throw Food for Chiikawas）」の非公式ファン攻略Wikiです。
    開発グループ（Chiikawa Unofficial）、ちいかわの権利者、Roblox社とは一切無関係です。
    ちいかわおよび関連キャラクターの権利は各権利者に帰属します。</p>
  </div>
  <div>
    <h4>攻略ページ</h4>
    <ul>
      <li><a href="__SITE__/ja/">ホーム</a></li>
      <li><a href="__SITE__/ja/codes/">コード一覧</a></li>
      <li><a href="__SITE__/ja/throw-power/">投げ方・パワー</a></li>
      <li><a href="__SITE__/ja/foods-and-areas/">食べ物とエリア</a></li>
      <li><a href="__SITE__/ja/tier-list/">ティアリスト</a></li>
    </ul>
  </div>
  <div>
    <h4>その他</h4>
    <ul>
      <li><a href="__SITE__/">English Wiki</a></li>
      <li><a href="__GAME_URL__" rel="nofollow noopener" target="_blank">Robloxで遊ぶ</a></li>
      <li><a href="__GROUP_URL__" rel="nofollow noopener" target="_blank">開発グループ</a></li>
      <li><a href="__SITE__/ja/privacy/">プライバシー</a></li>
      <li><a href="__SITE__/ja/terms/">利用規約</a></li>
    </ul>
  </div>
</div>
<div class="foot-bottom">© <span class="yr">2026</span> throwfoodforchiikawas.site — 非公式ファンWiki · 最終更新 2026-11-29</div>
'''
    return '''
<div class="foot">
  <div class="legal">
    <h4>Throw Food for Chiikawas Wiki</h4>
    <p>An unofficial fan wiki for the Roblox game Throw Food for Chiikawas. Not affiliated with,
    endorsed by, or sponsored by the developer group (Chiikawa Unofficial), Roblox Corporation, or the
    Chiikawa rights holders. Chiikawa and related characters belong to their respective owners.</p>
  </div>
  <div>
    <h4>Guides</h4>
    <ul>
      <li><a href="__SITE__/codes/">Codes</a></li>
      <li><a href="__SITE__/all-chiikawas/">All Chiikawas</a></li>
      <li><a href="__SITE__/mutations/">Mutations</a></li>
      <li><a href="__SITE__/world-2/">World 2</a></li>
      <li><a href="__SITE__/throw-power/">Throw Power</a></li>
      <li><a href="__SITE__/foods-and-areas/">Foods &amp; Areas</a></li>
      <li><a href="__SITE__/tier-list/">Tier List</a></li>
    </ul>
  </div>
  <div>
    <h4>More</h4>
    <ul>
      <li><a href="__SITE__/ja/">日本語版</a></li>
      <li><a href="__GAME_URL__" rel="nofollow noopener" target="_blank">Play on Roblox</a></li>
      <li><a href="__GROUP_URL__" rel="nofollow noopener" target="_blank">Developer group</a></li>
      <li><a href="__SITE__/privacy/">Privacy</a></li>
      <li><a href="__SITE__/terms/">Terms</a></li>
    </ul>
  </div>
</div>
<div class="foot-bottom">© <span class="yr">2026</span> throwfoodforchiikawas.site — unofficial fan wiki · last updated 2026-11-29</div>
'''


def nav_html(lang, current_path):
    links = NAV_JA if lang == "ja" else NAV_EN
    out = []
    for label, href in links:
        href = href.replace("__SITE__", SITE)
        on = ' class="on"' if href == current_path else ""
        out.append('<a href="%s"%s>%s</a>' % (href, on, label))
    return "".join(out)


def page_html(p, all_pages):
    lang = p["lang"]
    url = SITE + p["path"]

    # hreflang alternates: self + counterpart + x-default -> EN home
    alternates = []
    if p["alt"]:
        counterpart_url = SITE + p["alt"]
        other = "ja" if lang == "en" else "en"
        alternates.append((lang, url))
        alternates.append((other, counterpart_url))
    else:
        alternates.append((lang, url))
    hreflang_tags = "".join(
        '<link rel="alternate" hreflang="%s" href="%s"/>' % (l, u) for l, u in alternates
    )
    hreflang_tags += '<link rel="alternate" hreflang="x-default" href="%s/"/>' % SITE

    og_locale = "ja_JP" if lang == "ja" else "en_US"
    og_type = "website"

    # JSON-LD
    ld = []
    ld.append({
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "Throw Food for Chiikawas Wiki",
        "alternateName": "ちいかわに食べ物を投げる 攻略Wiki" if lang == "ja" else None,
        "url": SITE + "/",
        "inLanguage": lang,
    })
    if p["path"] != "/":
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
        if lang == "ja":
            crumbs[0]["name"] = "ホーム"
            crumbs[0]["item"] = SITE + "/ja/"
        name = p["title"].split("|")[0].split("–")[0].split("—")[0].strip()
        crumbs.append({"@type": "ListItem", "position": 2, "name": name, "item": url})
        ld.append({
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": crumbs,
        })
    ld_json = json.dumps([x for x in ld if x], ensure_ascii=False, separators=(",", ":"))

    head = '''<!DOCTYPE html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>%(title)s</title>
<meta name="description" content="%(desc)s"/>
<link rel="canonical" href="%(url)s"/>
%(hreflang)s
<link rel="icon" href="%(favicon)s"/>
<meta property="og:title" content="%(title)s"/>
<meta property="og:description" content="%(desc)s"/>
<meta property="og:url" content="%(url)s"/>
<meta property="og:type" content="%(og_type)s"/>
<meta property="og:locale" content="%(og_locale)s"/>
<meta property="og:site_name" content="Throw Food for Chiikawas Wiki"/>
<meta property="og:image" content="%(site)s/assets/og.png"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:image" content="%(site)s/assets/og.png"/>
<meta name="robots" content="index,follow"/>
<script type="application/ld+json">%(ld)s</script>
<link rel="stylesheet" href="/assets/style.css"/>
%(analytics)s
</head>
<body>
<header class="site">
  <nav class="nav">
    <a class="brand" href="%(home)s"><span class="logo">🍡</span><span>%(brand)s</span></a>
    <button class="nav-toggle" aria-label="Menu">☰</button>
    <div class="navlinks">
      %(nav)s
      %(langsw)s
      %(play)s
    </div>
  </nav>
</header>
%(ads)s
<main class="wrap">''' % {
        "lang": lang,
        "site": SITE,
        "title": p["title"],
        "desc": p["desc"],
        "url": url,
        "hreflang": hreflang_tags,
        "favicon": FAVICON_SVG,
        "og_type": og_type,
        "og_locale": og_locale,
        "ld": ld_json,
        "analytics": ANALYTICS_HTML,
        "ads": ADS_HTML.replace("__AD_LABEL__", "広告" if lang == "ja" else "Advertisement"),
        "home": SITE + ("/ja/" if lang == "ja" else "/"),
        "brand": "ちいかわに食べ物を投げる攻略Wiki" if lang == "ja" else "Throw Food for Chiikawas Wiki",
        "nav": nav_html(lang, SITE + p["path"]),
        "langsw": '<span class="lang-switch">%s</span>' % (
            '<a href="%s">English</a>' % (SITE + p["alt"]) if (lang == "ja" and p["alt"])
            else ('<a href="%s">日本語</a>' % (SITE + p["alt"]) if (lang == "en" and p["alt"])
                  else ('<a href="%s/">English</a>' % SITE if lang == "ja" else '<a href="%s/ja/">日本語</a>' % SITE))
        ),
        "play": '<a class="btn" style="margin-left:6px" href="__GAME_URL__" rel="nofollow noopener" target="_blank">%s</a>' % ("▶️ 遊ぶ" if lang == "ja" else "▶️ Play"),
    }

    tail = '''
</main>
<footer class="site">
%(footer)s
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>''' % {"footer": footer(lang)}

    html = head + p["body"] + tail
    # insert shared snippets FIRST, then expand all placeholders they contain
    html = (html
            .replace("__STATSBAR__", p.get("statsbar", ""))
            .replace("__HUBS__", p.get("hubs", ""))
            .replace("__SITE__", SITE)
            .replace("__GAME_URL__", GAME_URL)
            .replace("__GROUP_URL__", GROUP_URL))
    return html


# ---------------------------------------------------------------------------
# og image
# ---------------------------------------------------------------------------

def make_og_image(out_path):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("  (PIL not available — skipping og.png)")
        return False

    W, H = 1200, 630
    img = Image.new("RGB", (W, H), "#FFF9EF")
    d = ImageDraw.Draw(img)

    # soft circles background
    d.ellipse([820, -180, 1400, 400], fill="#FDECF1")
    d.ellipse([-160, 380, 420, 960], fill="#EAF3FB")
    d.ellipse([900, 430, 1250, 780], fill="#FDF6E3")

    # dango mascot: stick + balls
    d.rectangle([176, 300, 190, 520], fill="#8a5a2b")
    d.ellipse([120, 210, 246, 336], fill="#F27EA0")
    d.ellipse([112, 316, 254, 458], fill="#FFFFFF")
    d.ellipse([112, 316, 254, 458], outline="#F27EA0", width=6)
    for cx, cy in ((164, 262), (180, 380)):
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill="#35322D")

    font_paths = [
        "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]

    def pick(size):
        for fp in font_paths:
            if os.path.exists(fp):
                try:
                    return ImageFont.truetype(fp, size)
                except Exception:
                    continue
        return ImageFont.load_default()

    f_title = pick(76)
    f_sub = pick(34)
    f_small = pick(26)

    d.text((320, 170), "Throw Food for", font=f_title, fill="#35322D")
    d.text((320, 250), "Chiikawas", font=f_title, fill="#F27EA0")
    d.text((322, 372), "Wiki | Codes | Guides | Mutations", font=f_sub, fill="#6E6A61")
    d.text((322, 430), "throwfoodforchiikawas.site", font=f_small, fill="#35322D")

    img.save(out_path, "PNG", optimize=True)
    return True


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def write(path, content):
    full = os.path.join(OUT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)

    pages = build_registry()

    # attach shared snippets
    for p in pages:
        if p["key"] == "home":
            note = getattr(
                content_en if p["lang"] == "en" else content_ja, "SNAPSHOT_NOTE"
            )
            p["statsbar"] = getattr(
                content_en if p["lang"] == "en" else content_ja, "STATSBAR"
            ).replace("__LIVE__", note)
            if p["lang"] == "en":
                p["hubs"] = content_en.HUB_CARDS

    # 404 (not in sitemap)
    p404 = {"key": "404", "path": "/404.html", "lang": "en", "title": "Page not found | Throw Food for Chiikawas Wiki",
            "desc": "Page not found on Throw Food for Chiikawas Wiki.", "body": content_en.PAGE_404, "alt": None}
    write("/404.html", page_html(p404, pages))

    for p in pages:
        write(p["path"].rstrip("/") + "/index.html" if p["path"] != "/" else "/index.html",
              page_html(p, pages))

    # assets
    write("/assets/style.css", assets.CSS)
    write("/assets/site.js", assets.JS)

    # sitemap: every page in both languages (inner pages included)
    urls = []
    for p in pages:
        loc = SITE + (p["path"] if p["path"] != "/" else "/")
        entry = ["<url>", "<loc>%s</loc>" % loc, "<lastmod>%s</lastmod>" % LASTMOD,
                 "<changefreq>weekly</changefreq>"]
        alts = []
        if p["alt"]:
            alts.append((p["lang"], SITE + (p["path"] if p["path"] != "/" else "/")))
            other = "ja" if p["lang"] == "en" else "en"
            alts.append((other, SITE + p["alt"]))
            alts.append(("x-default", SITE + "/"))
        elif p["lang"] == "ja":
            alts.append(("ja", loc))
            alts.append(("x-default", SITE + "/"))
        if alts:
            entry.append("<xhtml:link rel=\"alternate\" hreflang=\"%s\" href=\"%s\"/>" % (
                alts[0][0], alts[0][1]))
            for l, u in alts[1:]:
                entry.append("<xhtml:link rel=\"alternate\" hreflang=\"%s\" href=\"%s\"/>" % (l, u))
        entry.append("</url>")
        urls.append("".join(entry))

    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
               + "\n".join(urls) + "\n</urlset>\n")
    write("/sitemap.xml", sitemap)

    robots = ("User-agent: *\nAllow: /\n\n"
              "Sitemap: %s/sitemap.xml\n" % SITE)
    write("/robots.txt", robots)

    # edge-cache sitemap/robots with an explicit content-type (see HEADERS_FILE)
    write("/_headers", HEADERS_FILE)

    og_ok = make_og_image(os.path.join(OUT, "assets", "og.png"))

    # report
    n_html = sum(1 for root, _, files in os.walk(OUT) for f in files if f.endswith(".html"))
    print("Built %d HTML pages -> %s" % (n_html, OUT))
    print("Pages in sitemap: %d (en: %d, ja: %d)" % (
        len(pages),
        sum(1 for p in pages if p["lang"] == "en"),
        sum(1 for p in pages if p["lang"] == "ja")))
    print("og.png: %s" % ("ok" if og_ok else "skipped"))


if __name__ == "__main__":
    main()
