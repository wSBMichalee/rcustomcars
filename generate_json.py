import json
import uuid

def uid():
    return uuid.uuid4().hex[:8]

def container(elements=None, settings=None):
    return {"id": uid(), "elType": "container", "settings": settings or {}, "elements": elements or []}

def widget(wtype, settings=None):
    return {"id": uid(), "elType": "widget", "widgetType": wtype, "settings": settings or {}, "elements": []}

def template(title, doc_type, content, css=""):
    return {
        "title": title,
        "type": doc_type,
        "version": "0.4",
        "page_settings": {"custom_css": css},
        "content": content if isinstance(content, list) else [content]
    }

with open('style.css', 'r', encoding='utf-8') as f:
    CSS = f.read()

with open('main.js', 'r', encoding='utf-8') as f:
    JS = f.read()

with open('index.html', 'r', encoding='utf-8') as f:
    HTML_LINES = f.readlines()

def lines(start, end):
    return "".join(HTML_LINES[start-1:end])

header_nav_html = """
<header class="site-header" id="site-header">
  <div class="header-inner">
    <a href="#" class="logo" id="logo-link">
      <span class="logo-text">RCC</span>
      <span class="logo-sub">BODYKIT</span>
    </a>
    <nav class="nav-menu" id="nav-menu" aria-label="Główna nawigacja">
      <a href="#dna" class="nav-link">DNA</a>
      <a href="#uslugi" class="nav-link">Usługi</a>
      <a href="#realizacje" class="nav-link">Realizacje</a>
      <a href="#events" class="nav-link">Events</a>
      <a href="#video" class="nav-link">Video</a>
    </nav>
    <a href="#kontakt" class="btn btn-header" id="cta-header">Kontakt</a>
    <button class="hamburger" id="hamburger" aria-label="Menu" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
  </div>
  <div class="mobile-nav" id="mobile-nav" aria-hidden="true">
    <a href="#dna" class="nav-link">DNA</a>
    <a href="#uslugi" class="nav-link">Usługi</a>
    <a href="#realizacje" class="nav-link">Realizacje</a>
    <a href="#events" class="nav-link">Events</a>
    <a href="#video" class="nav-link">Video</a>
    <a href="#kontakt" class="btn btn-white mobile-cta">Kontakt</a>
  </div>
</header>
"""

header_section = container(
    settings={"content_width": "full", "gap": "no", "padding": {"top": "0", "bottom": "0", "unit": "px"}},
    elements=[
        widget("html", {"html": header_nav_html})
    ]
)

with open('header-final.json', 'w', encoding='utf-8') as f:
    json.dump(template("RCC – Header", "header", header_section, CSS), f, indent=2)

footer_section = container(
    settings={
        "content_width": "full",
        "background_background": "classic",
        "background_color": "#060606",
        "padding": {"top": "80", "bottom": "20", "unit": "px"}
    },
    elements=[
        # Brand + desc + social
        container(
            settings={
                "flex_direction": "row",
                "justify_content": "space-between",
                "align_items": "flex-start",
                "content_width": "boxed",
                "padding": {"bottom": "60", "unit": "px"}
            },
            elements=[
                # Brand col
                container(
                    settings={"flex_direction": "column", "width": {"size": 40, "unit": "%"}},
                    elements=[
                        widget("heading", {"title": "RCC <span style='font-size:9px;letter-spacing:4px;opacity:.6'>BODYKIT</span>", "header_size": "h3", "align": "left"}),
                        widget("text-editor", {"editor": "<p style='font-size:14px;color:rgba(255,255,255,0.65);line-height:1.7;max-width:280px;margin-bottom:28px'>Customowe bodykity i tuning klasycznych Merced esów. Polska robota, światowy poziom.</p>"}),
                        widget("html", {"html": """
<div class="footer-socials">
  <a href="#" class="social-link" id="footer-instagram" aria-label="Instagram">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><rect x="2" y="2" width="20" height="20" rx="5" stroke="currentColor" stroke-width="1.5"/><circle cx="12" cy="12" r="5" stroke="currentColor" stroke-width="1.5"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>
  </a>
  <a href="#" class="social-link" id="footer-tiktok" aria-label="TikTok">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M9 12 C9 9.8 10.8 8 13 8 L13 5 C9.1 5 6 8.1 6 12 C6 15.9 9.1 19 13 19 C16.9 19 20 15.9 20 12 L17 12 C17 14.2 15.2 16 13 16 C10.8 16 9 14.2 9 12Z" stroke="currentColor" stroke-width="1.5"/><path d="M13 5 L13 12 M16 5 C16 6.7 17.3 8 19 8" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
  </a>
  <a href="#" class="social-link" id="footer-facebook" aria-label="Facebook">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M18 2 L15 2 C13.3 2 12 3.3 12 5 L12 8 L9 8 L9 12 L12 12 L12 22 L16 22 L16 12 L19 12 L19.5 8 L16 8 L16 5.5 C16 5.2 16.2 5 16.5 5 L19 5 Z" stroke="currentColor" stroke-width="1.5"/></svg>
  </a>
</div>
"""})
                    ]
                ),
                # Nav col
                container(
                    settings={"flex_direction": "column"},
                    elements=[
                        widget("heading", {"title": "Nawigacja", "header_size": "h4", "align": "left"}),
                        widget("icon-list", {"icon_list": [
                            {"text": "DNA", "link": {"url": "#dna"}},
                            {"text": "Usługi", "link": {"url": "#uslugi"}},
                            {"text": "Realizacje", "link": {"url": "#realizacje"}},
                            {"text": "Events", "link": {"url": "#events"}},
                            {"text": "Video", "link": {"url": "#video"}},
                        ]})
                    ]
                ),
                # Services col
                container(
                    settings={"flex_direction": "column"},
                    elements=[
                        widget("heading", {"title": "Usługi", "header_size": "h4", "align": "left"}),
                        widget("icon-list", {"icon_list": [
                            {"text": "Bodykity", "link": {"url": "#uslugi"}},
                            {"text": "Custom Wnętrza", "link": {"url": "#uslugi"}},
                            {"text": "Felgi (Wheels)", "link": {"url": "#uslugi"}},
                            {"text": "Air Ride", "link": {"url": "#uslugi"}},
                            {"text": "Wycena", "link": {"url": "#kontakt"}},
                        ]})
                    ]
                ),
                # Models col
                container(
                    settings={"flex_direction": "column"},
                    elements=[
                        widget("heading", {"title": "Modele", "header_size": "h4", "align": "left"}),
                        widget("icon-list", {"icon_list": [
                            {"text": "Mercedes W123", "link": {"url": "#realizacje"}},
                            {"text": "Mercedes W124", "link": {"url": "#realizacje"}},
                            {"text": "Mercedes W201", "link": {"url": "#realizacje"}},
                            {"text": "Mercedes R129", "link": {"url": "#realizacje"}},
                            {"text": "Mercedes W126 SEC", "link": {"url": "#realizacje"}},
                        ]})
                    ]
                ),
            ]
        ),
        # Bottom bar
        container(
            settings={
                "flex_direction": "row",
                "justify_content": "space-between",
                "content_width": "boxed",
                "border_top_width": {"size": 1, "unit": "px"},
                "border_color": "rgba(255,255,255,0.08)",
                "padding": {"top": "20", "bottom": "20", "unit": "px"}
            },
            elements=[
                widget("text-editor", {"editor": "<p style='font-size:12px;color:rgba(255,255,255,0.25)'>© 2025 RCC Bodykit. Wszelkie prawa zastrzeżone.</p>"}),
                widget("text-editor", {"editor": "<p style='font-size:12px;color:rgba(255,255,255,0.25)'><a href='#' style='color:inherit'>Polityka prywatności</a></p>"}),
            ]
        )
    ]
)

with open('footer-final.json', 'w', encoding='utf-8') as f:
    json.dump(template("RCC – Footer", "footer", footer_section, CSS), f, indent=2)


page = []

hero = container(
    settings={
        "background_background": "classic",
        "background_image": {"url": "images/hero_w124_bodykit.jpg"},
        "background_color": "#000000",
        "min_height": {"size": 100, "unit": "vh"},
        "flex_direction": "column",
        "justify_content": "space-between",
        "align_items": "flex-start",
        "padding": {"top": "140", "bottom": "60", "left": "8", "right": "8", "unit": "%"},
        "content_width": "full",
    },
    elements=[
        widget("heading", {
            "title": "BEZ KOMPROMISÓW",
            "header_size": "h2",
            "align": "left",
        }),
        widget("heading", {
            "title": "KLASYCZNY<br>MERCEDES",
            "header_size": "h1",
            "align": "left",
        }),
        widget("text-editor", {
            "editor": "<p>Handcrafted bodykits, custom wnętrza i suspensja<br>dla klasycznych Mercedesów. Polski rynek. Światowy poziom.</p>"
        }),
        # Buttons row (inner container)
        container(
            settings={"flex_direction": "row", "gap": {"size": 16, "unit": "px"}},
            elements=[
                widget("button", {
                    "text": "Zobacz realizacje",
                    "link": {"url": "#realizacje"},
                    "button_type": "default",
                    "align": "left",
                }),
                widget("button", {
                    "text": "Nasze usługi",
                    "link": {"url": "#uslugi"},
                    "button_type": "outline",
                    "align": "left",
                }),
            ]
        ),
        # Stats bar (too complex for native – kept as HTML)
        widget("html", {"html": """
<div class="hero-stats">
  <div class="hero-stat"><span class="stat-number">150+</span><span class="stat-label">Realizacji</span></div>
  <div class="hero-stat-divider"></div>
  <div class="hero-stat"><span class="stat-number">12</span><span class="stat-label">Lat doświadczenia</span></div>
  <div class="hero-stat-divider"></div>
  <div class="hero-stat"><span class="stat-number">100%</span><span class="stat-label">Custom</span></div>
</div>
"""})
    ]
)
page.append(hero)

dna = container(
    settings={
        "background_background": "classic",
        "background_color": "#121212",
        "padding": {"top": "110", "bottom": "110", "unit": "px"},
        "content_width": "full",
    },
    elements=[
        # Canvas background (custom JS effect)
        widget("html", {"html": '<canvas class="grid-canvas"></canvas>'}),
        # Two column grid
        container(
            settings={
                "flex_direction": "row",
                "gap": {"size": 80, "unit": "px"},
                "align_items": "center",
                "content_width": "boxed",
            },
            elements=[
                # Left – text
                container(
                    settings={"flex_direction": "column", "width": {"size": 50, "unit": "%"}},
                    elements=[
                        widget("text-editor", {"editor": "<p class='section-label'>// DNA MARKI</p>"}),
                        widget("heading", {"title": "Pasja do klasycznych Mercedesów od ponad dekady", "header_size": "h2", "align": "left"}),
                        widget("text-editor", {"editor": """
<p>RCC to miejsce, gdzie klasyczny Mercedes zyskuje nowe życie. Specjalizujemy się wyłącznie w samochodach Mercedes-Benz — od legendarnych W123 i W124, przez W201 190E, aż po konwertible R129 i kultowe C126 SEC.</p>
<p>Każdy bodykit projektujemy i wykonujemy ręcznie z fibry węglowej lub GRP. Żadnych tanich zamienników — tylko precyzja, trwałość i styl, który nie potrzebuje uzasadnienia.</p>
"""}),
                        widget("html", {"html": """
<div class="dna-badges">
  <span class="badge">Carbon Fibre</span>
  <span class="badge">GRP</span>
  <span class="badge">Handmade</span>
  <span class="badge">W123 / W124 / W201</span>
</div>
"""}),
                        widget("button", {"text": "Porozmawiajmy", "link": {"url": "#kontakt"}, "align": "left"}),
                    ]
                ),
                # Right – image
                container(
                    settings={"flex_direction": "column", "width": {"size": 50, "unit": "%"}},
                    elements=[
                        widget("image", {
                            "image": {"url": "images/w201_workshop_engine.jpg"},
                            "caption_source": "none",
                        }),
                        widget("html", {"html": """
<div class="dna-image-badge">
  <span class="dna-badge-year">EST.</span>
  <span class="dna-badge-num">2013</span>
</div>
"""})
                    ]
                ),
            ]
        )
    ]
)
page.append(dna)

services_items = [
    ("Bodykity", "Widebody kits, spoilery, progi i dyfuzory dopasowane do klasycznych linii Mercedesa. Carbon lub GRP.", "service-bodykity"),
    ("Custom Wnętrza", "Skórzana tapicerka, custom kierownice, alcantara, carbon insert — wnętrze szyte na miarę Twojej wizji.", "service-wnetrza"),
    ("Felgi (Wheels)", "Monoblock, 3-piece forged, BBS Motorsport — dobór i montaż felg pasujących do klasyków z gwiazdą.", "service-felgi"),
    ("Air Ride", "Systemy zawieszenia pneumatycznego na miarę — slam stance lub daily driver. Perfekcyjny prześwit.", "service-airride"),
]

service_cards = [
    container(
        settings={"flex_direction": "column", "background_background": "classic", "background_color": "#161616",
                  "border_width": {"size": 1, "unit": "px"}, "border_color": "rgba(255,255,255,0.08)",
                  "border_radius": {"size": 16, "unit": "px"}, "padding": {"top": "24", "bottom": "24", "left": "24", "right": "24", "unit": "px"}},
        elements=[
            widget("heading", {"title": title, "header_size": "h3", "align": "left"}),
            widget("text-editor", {"editor": f"<p>{desc}</p>"}),
        ]
    )
    for title, desc, _ in services_items
]

services = container(
    settings={
        "background_background": "classic",
        "background_color": "#0A0A0A",
        "padding": {"top": "110", "bottom": "110", "unit": "px"},
        "content_width": "full",
    },
    elements=[
        container(
            settings={"content_width": "boxed", "flex_direction": "column"},
            elements=[
                widget("text-editor", {"editor": "<p class='section-label'>// USŁUGI</p>"}),
                widget("heading", {"title": "Co robimy", "header_size": "h2", "align": "center"}),
                widget("text-editor", {"editor": "<p style='text-align:center'>Kompleksowy tuning klasycznych Mercedesów — od karoserii po podwozie.</p>"}),
                container(
                    settings={"flex_direction": "row", "flex_wrap": "wrap", "gap": {"size": 20, "unit": "px"}},
                    elements=service_cards
                )
            ]
        )
    ]
)
page.append(services)

gallery_html = lines(272, 530)
realizacje = container(
    settings={
        "background_background": "classic",
        "background_color": "#121212",
        "padding": {"top": "110", "bottom": "110", "unit": "px"},
        "content_width": "full",
    },
    elements=[
        widget("html", {"html": gallery_html})
    ]
)
page.append(realizacje)

events_html = lines(532, 640)
events = container(
    settings={
        "background_background": "classic",
        "background_color": "#0A0A0A",
        "padding": {"top": "110", "bottom": "110", "unit": "px"},
        "content_width": "full",
    },
    elements=[widget("html", {"html": events_html})]
)
page.append(events)

video_html = lines(642, 751)
video = container(
    settings={
        "background_background": "classic",
        "background_color": "#121212",
        "padding": {"top": "110", "bottom": "140", "unit": "px"},
        "content_width": "full",
    },
    elements=[widget("html", {"html": video_html})]
)
page.append(video)

contact = container(
    settings={
        "background_background": "classic",
        "background_color": "#121212",
        "padding": {"top": "110", "bottom": "110", "unit": "px"},
        "content_width": "full",
    },
    elements=[
        container(
            settings={"content_width": "boxed", "flex_direction": "row", "gap": {"size": 80, "unit": "px"}, "align_items": "flex-start"},
            elements=[
                # Left – contact info
                container(
                    settings={"flex_direction": "column", "width": {"size": 40, "unit": "%"}},
                    elements=[
                        widget("text-editor", {"editor": "<p class='section-label'>// KONTAKT</p>"}),
                        widget("heading", {"title": "Zacznijmy projekt", "header_size": "h2", "align": "left"}),
                        widget("text-editor", {"editor": "<p>Masz klasycznego Mercedesa i wizję? Napisz do nas — wycena jest bezpłatna i nic nie zobowiązuje.</p>"}),
                        widget("html", {"html": """
<div class="contact-info">
  <div class="contact-info-item"><svg width="18" height="18" viewBox="0 0 18 18" fill="none"><path d="M3 5 C3 4 4 3 5 3 L7 3 L9 8 L7.5 9.5 C8.5 11.5 9.5 12.5 11.5 13.5 L13 12 L15 14 L15 16 C15 17 14 18 13 18 C7 18 0 11 3 5Z" stroke="currentColor" stroke-width="1.2"/></svg><span>+48 000 000 000</span></div>
  <div class="contact-info-item"><svg width="18" height="18" viewBox="0 0 18 18" fill="none"><rect x="2" y="4" width="16" height="12" rx="2" stroke="currentColor" stroke-width="1.2"/><path d="M2 6 L10 11 L18 6" stroke="currentColor" stroke-width="1.2"/></svg><span>kontakt@rcc.pl</span></div>
  <div class="contact-info-item"><svg width="18" height="18" viewBox="0 0 18 18" fill="none"><circle cx="9" cy="8" r="3" stroke="currentColor" stroke-width="1.2"/><path d="M9 2 C6 2 3 4.7 3 8 C3 12 9 17 9 17 S15 12 15 8 C15 4.7 12 2 9 2Z" stroke="currentColor" stroke-width="1.2"/></svg><span>Warszawa, Polska</span></div>
</div>
"""})
                    ]
                ),
                # Right – form (HTML widget)
                container(
                    settings={"flex_direction": "column", "width": {"size": 60, "unit": "%"}},
                    elements=[
                        widget("html", {"html": lines(789, 829)})
                    ]
                )
            ]
        )
    ]
)
page.append(contact)

lightbox = lines(920, 930)
page.append(widget("html", {
    "html": f"{lightbox}\n<script>\n{JS}\n</script>"
}))

with open('homepage-final.json', 'w', encoding='utf-8') as f:
    json.dump(template("RCC – Homepage", "page", page, CSS), f, indent=2)

print("✅ header-final.json")
print("✅ footer-final.json")
print("✅ homepage-final.json")
print("GOTOWE – natywne kontenery Elementora z CSS w page_settings")
