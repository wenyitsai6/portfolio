#!/usr/bin/env python3
"""Builds the static portfolio. Run:  python3 -I build.py"""
import html, json
import os, pathlib

_here = pathlib.Path(__file__).parent
# Works whether this script sits beside the site folder or inside it.
OUT = _here if (_here / "css").is_dir() else _here / "site"

NAV = """<nav class="nav">
  <a class="brand" href="index.html">
    <img src="img/wt-logo.png" alt="" width="34" height="31">
    Wenyi Tsai
  </a>
  <button class="burger" aria-label="Menu">Menu</button>
  <div class="nlinks">
    <a href="index.html#work">Work</a>
    <a href="index.html#about">About</a>
    <a href="playground.html">Play</a>
    <button class="tog" type="button" role="switch" aria-checked="false" aria-label="Dark mode">
      <span class="tog-ico tog-sun"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg></span><span class="tog-ico tog-moon"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.6A8.2 8.2 0 0 1 9.4 4a8.2 8.2 0 1 0 10.6 10.6z"/></svg></span>
      <span class="tog-knob"><span class="k-sun"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg></span><span class="k-moon"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.6A8.2 8.2 0 0 1 9.4 4a8.2 8.2 0 1 0 10.6 10.6z"/></svg></span></span>
    </button>
  </div>
</nav>"""

DEFS = """<svg width="0" height="0" aria-hidden="true" style="position:absolute"><defs>
  <path id="bp" d="M44.62 0.00 C41.23 1.27 37.90 4.50 35.23 7.63 C32.55 10.76 30.59 16.41 28.57 18.79 C26.55 21.17 26.55 20.97 23.09 21.92 C19.63 22.86 11.68 22.54 7.83 24.46 C3.98 26.39 1.30 30.30 0.00 33.46 C-1.30 36.63 -1.96 39.63 0.00 43.44 C1.96 47.26 9.43 53.26 11.74 56.36 C14.06 59.46 13.76 58.15 13.89 62.04 C14.02 65.92 12.07 75.51 12.52 79.65 C12.98 83.79 14.81 84.87 16.63 86.89 C18.46 88.91 20.68 90.97 23.48 91.78 C26.29 92.60 29.42 93.05 33.46 91.78 C37.51 90.51 43.87 85.23 47.75 84.15 C51.63 83.07 53.62 84.05 56.75 85.32 C59.88 86.59 63.21 90.70 66.54 91.78 C69.86 92.86 73.32 93.51 76.71 91.78 C80.10 90.05 85.32 86.37 86.89 81.41 C88.45 76.45 85.71 66.44 86.11 62.04 C86.50 57.63 86.92 58.06 89.24 54.99 C91.55 51.92 98.21 47.26 100.00 43.64 C101.79 40.02 101.60 36.59 100.00 33.27 C98.40 29.94 94.88 25.86 90.41 23.68 C85.94 21.49 78.41 23.78 73.19 20.16 C67.97 16.54 62.04 5.32 59.10 1.96 C56.16 -1.40 57.99 0.33 55.58 0.00 C53.16 -0.33 48.01 -1.27 44.62 0.00 Z"/>
  <clipPath id="bc" clipPathUnits="objectBoundingBox">
    <path d="M0.4462 0.0000 C0.4123 0.0139 0.3790 0.0490 0.3523 0.0832 C0.3255 0.1173 0.3059 0.1787 0.2857 0.2047 C0.2655 0.2306 0.2655 0.2285 0.2309 0.2388 C0.1963 0.2491 0.1168 0.2456 0.0783 0.2665 C0.0398 0.2875 0.0130 0.3301 0.0000 0.3646 C-0.0130 0.3991 -0.0196 0.4318 0.0000 0.4733 C0.0196 0.5149 0.0943 0.5803 0.1174 0.6141 C0.1406 0.6478 0.1376 0.6336 0.1389 0.6759 C0.1402 0.7182 0.1207 0.8227 0.1252 0.8678 C0.1298 0.9129 0.1481 0.9247 0.1663 0.9467 C0.1846 0.9687 0.2068 0.9911 0.2348 1.0000 C0.2629 1.0089 0.2942 1.0139 0.3346 1.0000 C0.3751 0.9861 0.4387 0.9286 0.4775 0.9168 C0.5163 0.9051 0.5362 0.9158 0.5675 0.9296 C0.5988 0.9435 0.6321 0.9883 0.6654 1.0000 C0.6986 1.0117 0.7332 1.0188 0.7671 1.0000 C0.8010 0.9812 0.8532 0.9410 0.8689 0.8870 C0.8845 0.8330 0.8571 0.7239 0.8611 0.6759 C0.8650 0.6279 0.8692 0.6326 0.8924 0.5991 C0.9155 0.5657 0.9821 0.5149 1.0000 0.4755 C1.0179 0.4360 1.0160 0.3987 1.0000 0.3625 C0.9840 0.3262 0.9488 0.2818 0.9041 0.2580 C0.8594 0.2342 0.7841 0.2591 0.7319 0.2196 C0.6797 0.1802 0.6204 0.0579 0.5910 0.0213 C0.5616 -0.0153 0.5799 0.0036 0.5558 0.0000 C0.5316 -0.0036 0.4801 -0.0139 0.4462 0.0000 Z"/>
  </clipPath>
</defs></svg>"""

CURSOR = """<img id="cur" src="img/wt-logo.png" alt="" aria-hidden="true">"""

FOOTER = """<div class="wrap"><footer>
  <span>© 2026 Wenyi Tsai — Product Designer &amp; UX Researcher</span>
  <span><a href="mailto:wenyitsai6@gmail.com">wenyitsai6@gmail.com</a> · <a href="index.html#work">Work</a> · <a href="index.html#about">About</a></span>
</footer></div>"""

SHELL = """<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sour+Gummy:wght@400;600;700&family=Baloo+2:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
<script src="js/demo.js"></script>
<script>document.documentElement.classList.add('js');
try{{var t=localStorage.getItem('wt-theme');if(t)document.documentElement.dataset.theme=t;}}catch(e){{}}</script>
</head>
<body>
{defs}
{nav}
{body}
{footer}
{cursor}
<script src="js/app.js"></script>
</body>
</html>"""


def page(slug, title, desc, body):
    html = SHELL.format(title=title, desc=desc, body=body,
                        nav=NAV, defs=DEFS, footer=FOOTER, cursor=CURSOR)
    (OUT / slug).write_text(html, encoding="utf-8")
    print(f"  {slug:22} {len(html)//1024}KB")


# ═══════════════════════════════════════════════════════════════
# project card helper
# ═══════════════════════════════════════════════════════════════
def card(href, cover, fans, tags, h3, p, nums, soon=False, vid=None, demo=None, film=False, reel='', layers=''):
    """vid: path to a looping screen recording, e.g. 'media/rvfb-preview.mp4'.
    It is lazy-loaded (no src until hover/in-view) exactly like rachelchen.tech,
    and falls back to the cover image when no video is supplied.
    fans: unused since the covers became composed artwork (img/cover-*.webp)."""
    tag_html = "".join(
        f'<span class="tag{" win" if w else ""}">{t}</span>' for t, w in tags)
    num_html = "".join(
        f'<div class="num"><b>{b}</b><span>{s_}</span></div>' for b, s_ in nums)
    # film=True: the clip is the cover — it loops whenever the card is on screen (not just on
    # hover), under a soft gradient with a small "Project film" tag
    film_cls = " film" if film else ""
    loop_attr = "" if reel else "loop "
    cut_attr = ' data-cut="9.5"' if reel else ""
    vid_html = (f'<video class="preview{film_cls}" data-src="{vid}" muted playsinline '
                f'{loop_attr}preload="none" aria-hidden="true"{cut_attr}></video>' if vid else '')
    if film:
        vid_html += reel + '<span class="film-tag"><i></i>Project film</span>'
    elif vid and layers:     # graphic cover that swaps to the film on hover
        vid_html += '<span class="film-tag hover-tag"><i></i>Hover to play film</span>'
    demo_html = (f'<div class="pdemo" data-demo="{html.escape(demo)}"></div>' if demo else '')
    cls = "proj rv soon" if soon else "proj rv"
    ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    return f"""<a class="{cls}" href="{href}"{ext}>
  <div class="pcover">
    {layers or f'<img src="{cover}" alt="" loading="lazy">'}{vid_html}{demo_html}
    {'<div class="hint">In progress</div>' if soon else ''}
    <span class="pgo" aria-hidden="true">View case study <span>&rarr;</span></span>
  </div>
  <div>
    <div class="tagrow">{tag_html}</div>
    <h3>{h3}</h3>
    <p>{p}</p>
  </div>
</a>"""



# RVFB cover: the print-system composition (same layout as img/cover-rvfb.webp) built from
# the real pieces as layers, so it can assemble, float and fan out. Positions are % of the cover.
RVFB_LAYERS = """<div class="stack" aria-hidden="true">
  <span class="st-glow g1"></span><span class="st-glow g2"></span>
  <img class="pc pc-banner" src="img/rvfb-banner.jpg" alt="">
  <img class="pc pc-flyer" src="img/rvfb-flyer.jpg" alt="">
  <img class="pc pc-bus" src="img/rvfb-busad.jpg" alt="">
  <img class="pc pc-stk" src="img/rvfb-sticker1.jpg" alt="">
</div>"""

RVFB_CARD = card(
    "work-rvfb.html", "img/cover-rvfb.webp",
    ["img/rvfb-flyer.jpg", "img/rvfb-banner.jpg", "img/rvfb-sticker2.jpg"],
    [("🏆 Engagement Award", True), ("Lead designer", False), ("UX research", False),
     ("Human-centered design", False)],
    "Covalence × Rainier Valley Food Bank",
    "Neighbors living steps from the food bank were the least likely to walk in. Not a supply "
    "problem, a trust problem. I led the design of a multilingual outreach system that RVFB now uses "
    "as the roadmap for its outreach strategy.",
    [("53.8%", "Had never heard of it"), ("6", "Languages surveyed"), ("15", "Deliverables shipped")],
    layers=RVFB_LAYERS, vid="media/rvfb-cover.mp4")


# Loko cover demo: the Local Cafe Figma prototype, run by js/demo.js. Screens are the
# prototype frames (402 x 874, two are long scrolling pages); each tap is the hotspot
# box from the prototype's own links: [screen, x, y, w, h, next, what, extra].
LOKO_DEMO = json.dumps({
    "vw": 402, "vh": 874, "fit": "top",
    "screens": [{"src": f"img/loko-proto/{i:02d}.webp", "h": h}
                for i, h in enumerate([874, 874, 2696, 874, 874, 874, 874, 874, 1517], 1)],
    "taps": [
        [0, 11, 241, 374, 358, 1, "Swipe a cafe card", {"drag": [-150, 0], "zoom": 1.45}],
        [1, 17, 238, 364, 348, 2, "Open their profile", {"zoom": 1.45}],
        [2, 133, 2621, 31, 31, 3, "Scroll, then Explore", {"scroll": 1822}],
        [3, 336, 121, 31, 31, 4, "Open filters", {"zoom": 2.1}],
        [4, 210, 773, 154, 35, 3, "Apply filters", {"zoom": 1.9}],
        [3, 230, 806, 34, 28, 5, "Messages"],
        [5, 320, 803, 25, 32, 6, "Account"],
        [6, 32, 474, 343, 58, 7, "My Collaborations", {"zoom": 1.8}],
        [7, 18, 210, 367, 111, 8, "Open the pop-up", {"zoom": 1.7}],
        [8, 48, 1442, 45, 40, 0, "Scroll, then Home", {"scroll": 643}],
    ]}, ensure_ascii=True)

LOKO_CARD = card(
    "work-loko.html", "img/cover-loko.webp",
    ["img/loko-ui-home.jpg", "img/loko-ui-messages.jpg", "img/loko-ui-filter.jpg"],
    [("Product design", False), ("Project lead", False), ("Service design", False)],
    "Loko — collaboration for local business",
    "Café owners wanted to collaborate and couldn't find each other. Five DMs, an email, a Reddit "
    "post, no replies. I'd worked behind the counter, so I went back with a research protocol — "
    "and designed swipe-to-collaborate for small businesses.",
    [("4", "Research themes"), ("7", "Testing takeaways"), ("10", "Screens designed")],
    demo=LOKO_DEMO)


# Hinge cover: a walkthrough of the study's findings on the team's own session screenshots
# (Final Report, HCDE 417, Dec 2025). Boxes are in screen px (442 x 903); each note cites
# the report's finding number and evidence.
HINGE_DEMO = json.dumps({
    "vw": 442, "vh": 903, "fit": "top",
    "screens": [{"src": f"img/hinge-proto/{i:02d}.webp", "h": 903} for i in range(1, 7)],
    "taps": [
        [0, 10, 165, 420, 80, 0, "Life partner vs long-term", {"look": True, "zoom": 1.9,
            "note": {"n": "1.5", "t": "Unclear terminology",
                     "s": "2 participants couldn't tell “life partner” from “long-term”"}}],
        [0, 383, 843, 50, 50, 1, "Next"],
        [1, 6, 22, 52, 52, 1, "Try to go back", {"fail": True, "zoom": 2.3,
            "note": {"n": "1.2", "t": "No back button",
                     "s": "All 10 participants were frustrated they couldn't go back"}}],
        [1, 377, 842, 56, 56, 2, "Next"],
        [2, 150, 700, 110, 40, 3, "Not now", {"zoom": 2.1,
            "note": {"n": "1.4", "t": "Skip is barely visible",
                     "s": "P8 didn't see a way out and tapped anywhere else"}}],
        [3, 352, 37, 36, 36, 4, "Find preferences", {"zoom": 1.6, "path": [[230, 270], [370, 270], [405, 55]],
            "note": {"n": "2.1", "t": "Preferences are hard to find",
                     "s": "All 6 asked took multiple tries to find the icon"}}],
        [4, 300, 236, 136, 30, 4, "Only Age Range says Dealbreaker", {"look": True, "zoom": 2.2,
            "note": {"n": "2.2", "t": "Only one visible dealbreaker",
                     "s": "5/10 couldn't easily find the other dealbreaker options"}}],
        [4, 8, 706, 428, 52, 4, "Locked after onboarding", {"look": True, "zoom": 1.9,
            "note": {"n": "3.1", "t": "Locked after onboarding",
                     "s": "Dating Intentions, set free at sign-up, now needs a subscription"}}],
        [4, 8, 172, 428, 46, 5, "Maximum distance"],
        [5, 52, 226, 330, 24, 5, "The definition", {"look": True, "zoom": 2.3,
            "note": {"n": "2.3", "t": "Definition goes unnoticed",
                     "s": "4/10 missed what a dealbreaker does"}}],
        [5, 2, 4, 40, 40, 0, "Back"],
    ]}, ensure_ascii=True)

HINGE_CARD = card(
    "work-hinge.html", "img/cover-hinge.webp", [],
    [("Usability study", False), ("Think-aloud", False), ("N=10", False)],
    "Hinge — onboarding &amp; dealbreakers",
    "Ten think-aloud sessions on Hinge's new-user experience. Every single participant hit the "
    "same wall: there's no back button during onboarding. We turned that — and seven other "
    "issues — into a prioritized fix list ranked by how many users each one actually affected.",
    [("10/10", "Blocked by one missing button"), ("3", "Core findings"), ("8", "Ranked fixes")],
    demo=HINGE_DEMO)



# "Reach me" band — full-width olive strip shared by the home and Play pages
REACH = """  <section id="contact" class="reach">
    <div class="reach-inner">
      <div class="reach-tag">
        <p class="reach-made">Made with lots of matcha, naps, and late-night <span class="nowrap">iterations<svg class="reach-cup" viewBox="0 0 32 32" aria-hidden="true"><path d="M6 11h17v6.5A8.5 8.5 0 0 1 14.5 26h0A8.5 8.5 0 0 1 6 17.5Z" fill="#C8E878"/><path d="M23 13.5h1.8a3.2 3.2 0 0 1 0 6.4H22" fill="none" stroke="#C8E878" stroke-width="2.2" stroke-linecap="round"/><path d="M11 4.5c-1.2 1.5 1.2 2.5 0 4M15.5 3.5c-1.2 1.5 1.2 2.5 0 4M20 4.5c-1.2 1.5 1.2 2.5 0 4" fill="none" stroke="#EAF3B0" stroke-width="1.6" stroke-linecap="round" opacity=".8"/><path d="M8.5 15.5c3 1.4 9 1.4 12 0" fill="none" stroke="#485922" stroke-width="1.6" stroke-linecap="round" opacity=".45"/></svg></span></p>
        <p class="reach-note">Open to product design and UX research roles.</p>
      </div>
      <div class="reach-cta">
        <p class="reach-title">Let&rsquo;s get in touch <img src="img/wt-logo.png" alt=""></p>
        <nav class="reach-links" aria-label="Contact links">
          <a href="mailto:wenyitsai6@gmail.com">Email</a>
          <a href="https://www.linkedin.com/in/wenyi-tsai" target="_blank" rel="noopener">LinkedIn</a>
          <!-- placeholder: add href (and target="_blank" rel="noopener") once the resume link exists -->
          <a href="https://www.instagram.com/tsai_wenyi/" target="_blank" rel="noopener">Instagram</a>
          <a aria-disabled="true">Resume</a>
        </nav>
      </div>
    </div>
  </section>"""

# ═══════════════════════════════════════════════════════════════
# HOME
# ═══════════════════════════════════════════════════════════════
home = f"""
<header class="hero">
  <div class="hero-bg" aria-hidden="true">
    <img src="img/grass-poster.jpg" alt="">
    <video src="media/grass-loop.mp4" poster="img/grass-poster.jpg" autoplay muted loop playsinline></video>
  </div>
  <div class="sparks" id="sparks" aria-hidden="true"></div>
  <div class="wrap wide hero-grid">
    <div class="hero-copy">
      <h1>Wenyi Tsai</h1>
      <div class="roles" id="roles">
        <i class="on">a product designer</i><i>a UX researcher</i><i>a storyteller</i>
        <i>a first-gen creative</i><i>a former barista</i>
        <i class="final">Product Designer &amp; UX Researcher</i>
      </div>
      <p class="turn">I turn products into something people
        <span class="typer" id="typer" aria-hidden="true"><b>understand</b><i></i></span><span class="sr-only">understand, want, need, relate to, use and trust.</span></p>
      <div class="hero-cta">
        <a class="btn" href="#work">See my work &darr;</a>
        <a class="btn ghost" href="#about">About me</a>
      </div>
    </div>
    <div class="hero-art" id="heroArt" aria-hidden="true">
      <span class="chip c1">UX research</span>
      <span class="chip c2">Product design</span>
      <span class="chip c3">Storytelling</span>
      <span class="chip c4">Visual craft</span>
      <span class="chip c5">Prototyping</span>
      <img class="hero-logo" src="img/wt-logo.png" alt="" draggable="false">
      <span class="fcursor"><svg viewBox="0 0 20 22"><path d="M2 1.5V17l4.2-3.8 2.8 6.4 2.6-1.1-2.7-6.3 5.7-.2Z"/></svg><b>Wenyi</b></span>
    </div>
  </div>
</header>



<div class="wrap">
  <section id="work">
    {RVFB_CARD}
    {LOKO_CARD}
    {HINGE_CARD}
  </section>

  <section id="about">
    <div class="sec-head"><h2>About me</h2>
    </div>

    <div class="about-top rv">
      <div class="folder" tabindex="0" role="button" aria-expanded="false"
           aria-label="Open the folder to see a photo of Wenyi">
        <div class="folder-back"></div>
        <div class="folder-doc">
          <img src="img/wenyi-portrait.jpg" alt="Wenyi Tsai">
        </div>
        <div class="folder-front">
          <img class="fc-logo" src="img/wt-logo.png" alt="">
          <div class="fc-meta"><span class="fc-title">WENYI UX</span>
            <span class="fc-sub">Passion and Perseverance</span></div>
          <span class="fc-hint">Open me &rarr;</span>
        </div>
      </div>

      <div id="about-story">
        <h3>Hi there, I'm Wenyi :)</h3>
        <p>I am a product designer and UX researcher recently graduated from the University of
          Washington Seattle with a B.S. in Human-Centered Design &amp; Engineering. My approach
          combines user research, storytelling, and visual crafts to turn human insights into
          products that support users. As I continue learning and growing, I'm excited to bring
          care, curiosity, and purpose into design work that creates positive impact.</p>
        <p>Beyond design, I love creating content for social media, editing videos, surrounding
          myself with people I love, and exploring new places that remind me to appreciate the
          little things in life. I carry that same sense of care, curiosity, and love into the way
          I design.</p>
        <p class="about-now"><span class="label">Currently</span>
          Looking for product design and UX research roles — and always up for a coffee.
          Most of what I notice off the clock ends up in the <a href="playground.html">playground</a>.</p>
      </div>
    </div>

    <div class="xs-grid" id="about-exp">
      <div class="xs-side">
        <h3 class="about-sub">Skills</h3>
        <p class="xs-note">Highlighted are the ones I lean on most.</p>

        <span class="label">Research</span>
        <div class="pills">
          <span class="pill key">UX Research</span><span class="pill key">Usability Testing</span>
          <span class="pill key">User Interviews</span><span class="pill key">Field Research</span>
          <span class="pill">Co-Design</span>
        </div>

        <span class="label">Strategy &amp; synthesis</span>
        <div class="pills">
          <span class="pill key">Journey Mapping</span><span class="pill key">Service Design</span>
          <span class="pill">Information Architecture</span><span class="pill">Product Strategy</span>
          <span class="pill key">Project Management</span>
        </div>

        <span class="label">Design</span>
        <div class="pills">
          <span class="pill key">Product Design</span><span class="pill key">Interaction Design</span>
          <span class="pill key">Prototyping</span><span class="pill key">Visual Systems</span>
          <span class="pill">Accessibility</span><span class="pill">Storytelling</span>
        </div>

        <span class="label">Tools</span>
        <div class="pills">
          <span class="pill key">Figma</span><span class="pill key">FigJam</span>
          <span class="pill key">Miro</span><span class="pill">Framer</span>
          <span class="pill">Notion</span><span class="pill">Adobe Creative Suite</span>
        </div>
      </div>

      <div class="xs-main">
        <h3 class="about-sub">Experience</h3>
        <div class="timeline">
          <div class="tl-item rv"><span class="label">Jan 2026 — Jun 2026 · Rainier Valley Food Bank Capstone</span>
            <h4>Product Designer, UX Researcher &amp; Project Manager</h4>
            <p>Covalence × Rainier Valley Food Bank. Led the visual identity and prototype suite,
              ran recruitment and multilingual survey distribution, and project-managed the phase
              where research became artifacts.</p>
            <p class="tl-res"><span class="label">Result</span> Won the Capstone Engagement award.
              RVFB is pricing transit advertising with King County Metro.
              <a href="work-rvfb.html">Case study →</a></p></div>

          <div class="tl-item rv"><span class="label">2024 — 2026 · Society of Asian Scientists and Engineers at UW</span>
            <h4>Creative Director &amp; Marketing</h4>
            <p>Student-led engineering club at UW. Built the chapter's visual presence and ran
              marketing across events and social.</p>
            <p class="tl-res"><span class="label">Result</span> The longest-running design practice
              on this page — and where most of my instinct for brand and community came from.</p></div>

          <div class="tl-item rv"><span class="label">Sep 2025 — Dec 2025 · Usability Study at UW</span>
            <h4>UX Experience &amp; UX Researcher</h4>
            <p>Hinge onboarding and dealbreakers. Moderated and took notes across think-aloud
              sessions with ten participants, then coded and affinity-mapped the results.</p>
            <p class="tl-res"><span class="label">Result</span> Three findings and eight
              recommendations ranked by how many users each issue affected.
              <a href="work-hinge.html">Case study →</a></p></div>

          <div class="tl-item rv"><span class="label">Mar 2026 — Jun 2026 · Service Design at UW</span>
            <h4>Product Design &amp; Project Lead</h4>
            <p>Loko — a collaboration platform for independent local businesses. Led product design
              and the team, ran café field studies and co-design sessions.</p>
            <p class="tl-res"><span class="label">Result</span> Ten screens, a service blueprint,
              and the profile-depth finding that came out of user testing.
              <a href="work-loko.html">Case study →</a></p></div>
        </div>
      </div>
    </div>
  </section>

  {REACH}
</div>"""


# ═══════════════════════════════════════════════════════════════
# WORK INDEX
# ═══════════════════════════════════════════════════════════════
work = f"""
<div class="cs-hero">
  <div class="wrap">
    <span class="label">Selected work</span>
    <h1>Three projects, told properly.</h1>
    <p class="lede">Community service design, a platform concept for independent businesses, and a
      usability study of a product millions of people use. Each one starts with fieldwork.</p>
  </div>
</div>

<div class="wrap">
  <section>
    {RVFB_CARD}
    {LOKO_CARD}
    {HINGE_CARD}
  </section>

</div>"""


# ═══════════════════════════════════════════════════════════════
# RVFB CASE STUDY
# ═══════════════════════════════════════════════════════════════
rvfb = """
<div class="cs-hero">
  <div class="wrap">
    <span class="label">🏆 2026 HCDE Undergraduate Capstone Award · Engagement</span>
    <h1>The outreach roadmap a food bank now uses to reach its neighbors</h1>
    <p class="lede">Residents living steps from the Rainier Valley Food Bank were the least likely to walk
      in. Over two quarters, my team found out why, and I led the design of a multilingual outreach
      system that RVFB is now using as the roadmap for its outreach strategy.</p>
    <div class="facts">
      <div class="fact"><span class="label">My role</span><b>Lead Designer · UX Researcher · Project Manager (Phase 3)</b></div>
      <div class="fact"><span class="label">Team</span><b>Covalence · 4 HCDE seniors</b></div>
      <div class="fact"><span class="label">Timeline</span><b>Winter–Spring 2026</b></div>
      <div class="fact"><span class="label">Partner</span><b>Rainier Valley Food Bank</b></div>
    </div>
    <figure class="hero-shot"><img src="img/rvfb/team.webp" alt="Team Covalence at the HCDE Capstone Showcase in matching shirts, beside the RVFB pole banner and project poster">
      <figcaption>Team Covalence at the 2026 HCDE Capstone Showcase, with the pole banner and project poster.</figcaption></figure>
  </div>
</div>

<div class="narrow cs-body">
  <section style="padding-top:44px">

    <h2 data-toc="Overview">At a glance</h2>
    <div class="figs rv">
      <div class="fig"><b>53.8%</b><span>of surveyed residents had never heard of RVFB</span></div>
      <div class="fig"><b>6</b><span>languages our community survey ran in</span></div>
      <div class="fig"><b>15</b><span>conversations: 10 on site, 5 in-depth interviews</span></div>
      <div class="fig"><b>78%</b><span>backed outreach at bus stops and nearby posters</span></div>
    </div>
    <div class="tldr rv">
      <p><b>Problem.</b> People traveling across Seattle used the food bank more than the neighbors on
        its doorstep. Supply and hours didn't explain it.</p>
      <p><b>What we learned.</b> Neighbors didn't know it was there, felt ashamed to be seen going,
        couldn't find the entrance, and rarely saw information in their language. It was a trust
        problem, not a logistics one.</p>
      <p><b>What I designed.</b> A physical, multilingual outreach system that meets people where they
        already are: bus shelters and transit, pole banners on Rainier Avenue, flyers with QR codes, and
        a tote bag that makes the food bank look like any other neighborhood resource.</p>
      <p><b>Outcome.</b> RVFB is using the work as the roadmap for its future outreach strategy, and its
        leaders have reached out to King County Metro for pricing to run our bus ads. The project won
        HCDE's 2026 Undergraduate Capstone Award for Engagement.</p>
    </div>

    <h2 data-toc="The problem">The problem: the closest neighbors weren't walking in</h2>
    <p>RVFB serves one of Seattle's most diverse neighborhoods, and anyone can use it, regardless of
      income, housing or immigration status. Yet staff noticed something odd: most of their in-person
      shoppers traveled in from outside the neighborhood, while residents living nearby were
      underrepresented.</p>
    <p>RVFB's brief asked us to find out <em>why</em> neighbors weren't using the food bank, and
      <em>how</em> to change it. We framed one question for the whole project:</p>
    <blockquote class="hmw"><p>How might we increase engagement, trust and perceived accessibility among
      nearby residents who are not currently using RVFB's services?</p></blockquote>

    <h2 data-toc="User struggles">What neighbors struggled with, and what I changed</h2>
    <p>Our field study, survey and interviews all pointed to the same four barriers. Each design
      decision traces back to one of them.</p>
    <div class="pairs">
      <div class="pair rv">
        <div class="pain"><span class="tag-s">They struggled</span>
          <h3>“I didn't know it was there.”</h3>
          <p>53.8% of survey respondents had never heard of RVFB. None of our five interviewees found it
            through RVFB's own outreach. Every discovery was a Google search, a pamphlet or a line spotted
            at a farmers market.</p></div>
        <div class="fix"><span class="tag-f">I changed</span>
          <h3>Put RVFB in their daily path</h3>
          <p>Bus shelter and transit ads, pole banners along Rainier Avenue, and flyers for libraries,
            schools, daycares and faith organizations, the places residents already pass.</p></div>
      </div>
      <div class="pair rv">
        <div class="pain"><span class="tag-s">They struggled</span>
          <h3>“I'd be embarrassed to be seen there.”</h3>
          <p>Embarrassment and worry about what others think were the most cited reasons for not using a
            food bank, strongest among younger adults.</p></div>
        <div class="fix"><span class="tag-f">I changed</span>
          <h3>Messaging built on belonging</h3>
          <p>A dignity-first voice (<em>“You belong here,” “Your neighbors shop here. So can you.”</em>)
            and a tote bag that reads <em>Food for everyone</em>, so carrying groceries home looks like any
            other shopping trip.</p></div>
      </div>
      <div class="pair rv">
        <div class="pain"><span class="tag-s">They struggled</span>
          <h3>“I couldn't find the door.”</h3>
          <p>On site, first-time visitors arriving by bus had trouble identifying the entrance, and the
            existing signs were text-heavy and hard to read from a distance.</p></div>
        <div class="fix"><span class="tag-f">I changed</span>
          <h3>Signage you can read from the street</h3>
          <p>Image-forward banners and signs with large hours, address and a QR code, placed on the
            approach from the bus stop to the entrance.</p></div>
      </div>
      <div class="pair rv">
        <div class="pain"><span class="tag-s">They struggled</span>
          <h3>“It's not in my language.”</h3>
          <p>Most regular visitors are non-English speakers, yet signage and materials were mostly in
            English, which quietly signals that the place isn't for you.</p></div>
        <div class="fix"><span class="tag-f">I changed</span>
          <h3>Multilingual by default</h3>
          <p>Materials in RVFB's most-spoken languages and QR codes to multilingual information, an idea
            that came straight from an interviewee whose parents don't speak English.</p></div>
      </div>
    </div>

    <h2 data-toc="Research">How we researched it</h2>
    <p>Four methods over two quarters, each one shaping the next. Field observation came first so that
      everything after it was grounded in what we actually saw.</p>

    <h3>1 · Field study: 90 minutes on site</h3>
    <p>Two teammates ran 10 rapid-fire interviews with staff and visitors while I led the site
      walkthrough and photo documentation: how the building reads from the street, the bus stop, entry
      points and signage. The photos made the problem visible. From the stop on Rainier Avenue, the
      food bank looks like any warehouse, and the signs that exist are text-heavy and in English.</p>
    <div class="shots three">
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb/field-building.webp" data-zoom><img src="img/rvfb/field-building.webp" alt="RVFB building seen across a parking lot and fence" loading="lazy"></a>
        <figcaption>From the street: the building gives few cues that it's a food bank.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb/field-entrance.webp" data-zoom><img src="img/rvfb/field-entrance.webp" alt="RVFB entrance porch with a small accessibility sign" loading="lazy"></a>
        <figcaption>The entrance, set back from the sidewalk.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb/field-sign.webp" data-zoom><img src="img/rvfb/field-sign.webp" alt="To-go lunches sandwich board outside the food bank" loading="lazy"></a>
        <figcaption>Existing signage: helpful, but only visible once you're already there.</figcaption></figure>
    </div>
    <p>We synthesized every note in Miro into six themes: visibility and wayfinding, awareness channels,
      barriers, visitor patterns, the physical environment and outreach ideas. Those themes became the
      backbone of the survey.</p>

    <h3>2 · Community survey, in six languages</h3>
    <div class="media-row rv">
      <figure class="shot-fig"><a class="shot tall" href="img/rvfb/survey-flyer.webp" data-zoom><img src="img/rvfb/survey-flyer.webp" alt="Survey recruitment flyer: Help improve food access in South Seattle. Take a quick survey, 8 to 10 minutes, with a QR code, who should take it, and a raffle incentive" loading="lazy"></a>
        <figcaption><b>Survey recruitment flyer</b> · designed by me</figcaption></figure>
      <div class="media-text">
        <p>A six-section survey on awareness, food access, barriers and preferred channels, in English,
          Spanish, Chinese, Vietnamese, Amharic and Arabic. A survey about language barriers that only
          exists in English answers its own question.</p>
        <p>I designed the recruitment flyer we posted around campus and the neighborhood, while the team
          shared the survey through 50+ community organizations.</p>
        <ul class="keys">
          <li><b>Clear ask</b> with the time cost up front</li>
          <li><b>No stigma:</b> “you do NOT need to use a food bank”</li>
          <li><b>Two-in-one:</b> recruits for the survey and interviews</li>
        </ul>
      </div>
    </div>

    <h3>3 · In-depth interviews</h3>
    <p>Five 30–45 minute interviews across three groups: people who don't or no longer use food banks,
      current users, and people who run food programs. I coordinated recruitment and scheduling, and
      conducted one of the interviews myself.</p>
    <blockquote><p>We were at a farmers market and saw a line of people, so we went over to see what it
      was and realized it was a food bank. We decided to stay.</p>
      <cite>Community member, in-depth interview</cite></blockquote>

    <h3>4 · Synthesis: who to design for</h3>
    <p>I led our cultural synthesis across the field study and survey, which surfaced five themes. The
      team turned them into a six-profile audience segmentation and a journey map for the
      <em>Seeker</em>: someone who would come, but simply doesn't know RVFB is there.</p>
    <div class="shots wide">
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb/segmentation.webp" data-zoom><img src="img/rvfb/segmentation.webp" alt="Audience segmentation snapshot with six community profiles" loading="lazy"></a>
        <figcaption><b>Audience segmentation</b> · six profiles, from current core users to people who avoid food banks.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb/journey-map.webp" data-zoom><img src="img/rvfb/journey-map.webp" alt="Seeker journey map across six stages" loading="lazy"></a>
        <figcaption><b>Seeker journey map</b> · six stages, from experiencing food insecurity to telling friends.</figcaption></figure>
    </div>
    <p><b>The reframe.</b> Proximity wasn't producing familiarity. Nearby residents hadn't received the
      social, cultural or physical signals that the food bank was meant for them. That turned the brief
      from “advertise our hours” into “earn neighbors' trust.”</p>

    <h2 data-toc="Dropped directions">Directions I dropped, and why</h2>
    <div class="grid2">
      <div class="drop rv"><span class="tag-d">Dropped</span>
        <h3>A digital-first campaign</h3>
        <p>A website, SMS reminders or a social campaign were the obvious move. But the field study showed
          RVFB's core visitors are mostly older and non-English-speaking and prefer physical information,
          and 78% of survey respondents backed bus-stop and poster outreach. We went physical, keeping QR
          codes as the bridge to online information.</p></div>
      <div class="drop rv"><span class="tag-d">Dropped</span>
        <h3>Designing for the “Avoider” first</h3>
        <p>Avoiders know about RVFB but stay away out of stigma. Moving them needs long-term emotional and
          behavioral change, beyond one outreach cycle. We centered the journey on the Seeker, whose
          barrier, awareness, design can actually move, and addressed stigma through tone instead.</p></div>
      <div class="drop rv"><span class="tag-d">Dropped</span>
        <h3>A logistics-only fix</h3>
        <p>The safe answer was operational: extend hours, translate the existing materials, add a sign.
          But logistics couldn't explain why neighbors used RVFB <em>less</em> than people traveling from
          farther away. We framed it as trust and belonging, and designed for that.</p></div>
      <div class="drop rv"><span class="tag-d">Dropped</span>
        <h3>Waiting on the survey before visiting</h3>
        <p>The tidy plan was survey first, site visit second. We flipped it: 90 minutes on site gave us
          context no survey could, and what we saw (hidden entrance, English-only signs) shaped better,
          less leading survey questions.</p></div>
    </div>

    <h2 data-toc="Final designs">What I designed</h2>
    <p>A connected outreach system rather than one-off ads. Each piece meets residents at a different
      moment, from waiting for the bus to carrying groceries home.</p>
    <div class="shots">
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb-d-busad.jpg" data-zoom><img src="img/rvfb-d-busad.jpg" alt="Bus shelter ad for Rainier Valley Food Bank: Free, fresh food for our community" loading="lazy"></a>
        <figcaption><b>Bus shelter ad</b> · reaches transit riders in the blocks around RVFB.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb-d-busbanner.jpg" data-zoom><img src="img/rvfb-d-busbanner.jpg" alt="Transit bus side ad reading Your neighbors shop here, so can you" loading="lazy"></a>
        <figcaption><b>Transit ad</b> · <em>“Your neighbors shop here. So can you.”</em></figcaption></figure>
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb-d-banner.jpg" data-zoom><img src="img/rvfb-d-banner.jpg" alt="Pole banner on a light post with hours, address and QR code" loading="lazy"></a>
        <figcaption><b>Pole banner, 18″ × 36″</b> · hours, address and a QR code, readable from the street.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb-d-flyer.jpg" data-zoom><img src="img/rvfb-d-flyer.jpg" alt="Stack of RVFB outreach flyers in brand teal" loading="lazy"></a>
        <figcaption><b>Outreach flyer</b> · for libraries, schools, daycares and faith organizations.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb-bag.jpg" data-zoom><img src="img/rvfb-bag.jpg" alt="Reusable tote bag reading Food for everyone in several languages" loading="lazy"></a>
        <figcaption><b>Reusable tote</b> · <em>Food for everyone</em>, normal enough to carry anywhere.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb-sticker1.jpg" data-zoom><img src="img/rvfb-sticker1.jpg" alt="Stickers reading Nourish, Empower, Serve" loading="lazy"></a>
        <figcaption><b>Sticker set</b> · RVFB's values, in a form people actually take home.</figcaption></figure>
    </div>

    <h3>Making it real</h3>
    <p>We didn't stop at mockups. We produced the pieces physically, heat-pressing the tote design
      onto real bags and printing the banner and flyers at full size, so stakeholders and showcase
      visitors could hold and judge them the way residents would.</p>
    <div class="shots two">
      <figure class="shot-fig rv"><a class="shot tall" href="img/rvfb/tote-press.webp" data-zoom><img src="img/rvfb/tote-press.webp" alt="Food for everyone tote bag under a heat press" loading="lazy"></a>
        <figcaption>Heat-pressing the <em>Food for everyone</em> design onto a tote.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot tall" href="img/rvfb/showcase-booth.webp" data-zoom><img src="img/rvfb/showcase-booth.webp" alt="Showcase table with printed flyer, tote, stickers, poster and pole banner" loading="lazy"></a>
        <figcaption>The printed suite: banner, flyer, tote, stickers and poster.</figcaption></figure>
    </div>

    <h2 data-toc="Before &amp; after">Before and after</h2>
    <p>What a first-time visitor saw on the way in, against what our system puts in front of them.</p>
    <div class="ba rv">
      <div class="ba-col"><span class="ba-tag before">Before</span>
        <a class="shot tall" href="img/rvfb/before-busstop.webp" data-zoom><img src="img/rvfb/before-busstop.webp" alt="View of the RVFB building from the nearby bus stop" loading="lazy"></a>
        <p class="ba-cap">The view from the nearest bus stop: a grey building, a small logo, nothing telling a
          newcomer they're welcome or how to get in.</p></div>
      <div class="ba-col"><span class="ba-tag after">After</span>
        <a class="shot tall" href="img/rvfb-d-banner.jpg" data-zoom><img src="img/rvfb-d-banner.jpg" alt="Redesigned pole banner with hours, address and QR code" loading="lazy"></a>
        <p class="ba-cap">A pole banner on the same approach: big hours and days, the address, and a QR code
          to multilingual information.</p></div>
      <div class="ba-col"><span class="ba-tag before">Before</span>
        <a class="shot tall" href="img/rvfb/before-hours.webp" data-zoom><img src="img/rvfb/before-hours.webp" alt="Handwritten English-only whiteboard with today's hours" loading="lazy"></a>
        <p class="ba-cap">Today's hours, handwritten in English only on a board inside the entrance.</p></div>
      <div class="ba-col"><span class="ba-tag after">After</span>
        <a class="shot tall" href="img/rvfb-d-flyer.jpg" data-zoom><img src="img/rvfb-d-flyer.jpg" alt="Outreach flyer with hours, days and QR code" loading="lazy"></a>
        <p class="ba-cap">The same information on a flyer that travels to libraries and schools, with a QR
          code for other languages.</p></div>
    </div>

    <h2 data-toc="Evaluation">Tested with the community and RVFB</h2>
    <p><b>Concept Study Feedback Sessions.</b> We brought the concepts to community members in
      structured 30–45 minute sessions and asked whether each one actually lowered the barriers we had
      found: stigma, low visibility, wayfinding and language. The consistent signal was that residents
      responded to language that acknowledged <em>dignity over need</em>, and to materials that reflected
      their languages and faces, not just translated text. That feedback decided which concepts we
      refined for the final set.</p>
    <div class="todo rv"><b>To add:</b> one or two concrete changes the feedback sessions caused (for
      example, a headline or layout that changed between versions), with the early and final version
      side by side.</div>
    <p><b>Stakeholder review.</b> We presented the final mockups to RVFB's marketing team and senior
      leadership, who responded very positively and took the work forward into their outreach
      planning.</p>

    <h2 data-toc="Impact">Impact</h2>
    <p>The work didn't stop at the showcase. RVFB's leadership took the designs forward into real
      planning:</p>
    <div class="impact rv">
      <div class="imp"><span class="imp-k">Next step in motion</span><b>Pricing our ads with King County Metro</b>
        <span>After our final presentation, RVFB leaders reached out to King County Metro for pricing on
          bus shelter and transit advertising, to run our designs in the neighborhood.</span></div>
      <div class="imp"><span class="imp-k">Adopted</span><b>An outreach roadmap</b>
        <span>RVFB is using our work as the roadmap for its future outreach strategy, and is exploring
          city approval for banner holders on Rainier Avenue light posts.</span></div>
      <div class="imp"><span class="imp-k">Recognized</span><b>🏆 Capstone Award for Engagement</b>
        <span>2026 HCDE Undergraduate Capstone Award · Infrastructure, Society &amp; Community.</span></div>
    </div>
    <blockquote><p>We're also using the capstone team's work as a roadmap for our future outreach strategy.</p>
      <cite>Director of Operations, Rainier Valley Food Bank · via HCDE News</cite></blockquote>

    <h3>At the Capstone Showcase</h3>
    <p>Our booth put the whole system in people's hands: the pole banner, flyers, the tote, stickers, the
      poster and our film, for showcase visitors to see and handle.</p>
    <div class="shots two">
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb/showcase-team.webp" data-zoom><img src="img/rvfb/showcase-team.webp" alt="Team Covalence posing in front of their showcase booth" loading="lazy"></a>
        <figcaption>Team Covalence at our booth.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot" href="img/rvfb/showcase-guests.webp" data-zoom><img src="img/rvfb/showcase-guests.webp" alt="The team with guests at the showcase booth" loading="lazy"></a>
        <figcaption>Sharing the work with guests at the showcase.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot tall" href="img/rvfb/poster.webp" data-zoom><img src="img/rvfb/poster.webp" alt="Project poster: Increasing outreach for the Rainier Valley Food Bank" loading="lazy"></a>
        <figcaption><b>Project poster</b> · the research, the system and next steps on one page.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot tall" href="img/rvfb/showcase-booth2.webp" data-zoom><img src="img/rvfb/showcase-booth2.webp" alt="Showcase booth with banner, poster, film and printed pieces" loading="lazy"></a>
        <figcaption>The full booth: banner, poster, film and printed pieces.</figcaption></figure>
    </div>
    <div class="links rv">
      <a href="https://www.hcde.washington.edu/news/article/2026-08-25/how-hcde-students-helped-rainier-valley-food-bank-see-its-community-new" target="_blank" rel="noopener"><span class="lk-k">HCDE News</span>How HCDE students helped Rainier Valley Food Bank see its community in new ways<i>&rarr;</i></a>
      <a href="https://sites.google.com/uw.edu/2026-hcde-capstone-showcase/2026-capstone-showcase/covalence-pioneering-outreach-strategies-for-the-rainier-valley-food-bank" target="_blank" rel="noopener"><span class="lk-k">Capstone Showcase</span>Covalence: Pioneering Outreach Strategies for the Rainier Valley Food Bank<i>&rarr;</i></a>
    </div>

    <h2 data-toc="Project film">The project film</h2>
    <p>Our capstone film (2:54, with sound), from the first site visit to the final outreach materials.</p>
    <div class="film rv">
      <video controls playsinline preload="metadata" poster="img/rvfb-film-poster.jpg" src="media/rvfb-film.mp4">
        Your browser can't play this video.</video>
    </div>

    <h2 data-toc="My role">What I owned</h2>
    <p>On a four-person team where the project-manager role rotated by phase, I was the design lead
      across the whole project and the project manager during Phase 3, when the research had to become
      real designs on a tight timeline.</p>
    <div class="own">
      <div class="own-row rv"><span class="own-k">Design leadership</span>
        <div><h3>Led the outreach system from concept to printed pieces</h3>
        <p>Set the visual direction and led the full prototype suite: bus shelter and transit ads, pole
          banner, flyer, tote and stickers. I treated RVFB's brand guide as the starting point, not the
          finish line. Every piece had to pass three tests: is it <em>legible</em> from where people will
          see it, is it <em>realistic</em> for RVFB to produce and place, and does it address a barrier we
          actually found. I led our testing of layouts, color and messaging for how approachable and noticeable they
          felt in public settings, then brought the concepts to community feedback sessions and RVFB's
          marketing and leadership to confirm they were useful, not just attractive.</p></div></div>
      <div class="own-row rv"><span class="own-k">Research</span>
        <div><h3>Grounded the work in what we observed</h3>
        <p>Led the field study site walkthrough and photo documentation, led the cultural synthesis that
          shaped our audience segments, conducted an in-depth interview, and reviewed and revised the
          translated surveys before they went out.</p></div></div>
      <div class="own-row rv"><span class="own-k">Recruitment</span>
        <div><h3>Got the right people into the study</h3>
        <p>Designed the survey recruitment flyer the team posted around campus and the neighborhood,
          and kept conversations going with partner organizations as we widened distribution to 50+ of
          them, which helped lift responses from 12 to 21 in a single week. For interviews, I contacted
          participants, moved scheduling to Calendly when manual coordination was costing days, and
          confirmed every session.</p></div></div>
      <div class="own-row rv"><span class="own-k">Leadership</span>
        <div><h3>Kept a four-person team shipping</h3>
        <p>As PM I set clear owners and deadlines each week, kept our sponsor updated, and planned around
          my own travel conflict ahead of time so nothing stalled. When a participant no-showed and went
          silent, I followed up, updated the team and re-planned the remaining sessions so the study
          stayed on track two weeks before the showcase.</p></div></div>
    </div>

    <h2 data-toc="Reflection">What I'd do differently</h2>
    <p>This project taught me that the people you design for aren't always the people who answer your
      survey. Looking back, here is what I would change.</p>
    <ol class="lessons">
      <li><b>Go to the people we were designing for.</b> Our survey reached mostly 18–24 year olds, and we
        never interviewed RVFB's core visitors: older adults who don't speak English. I'd spend time on
        site with interpreters and talk to them directly, because their barriers may differ from what we
        documented.</li>
      <li><b>Test my research tools before I trust them.</b> We launched the survey without a pilot, and
        several questions were accidentally left optional, leaving gaps I couldn't fix later. Next time
        I'd pilot with a few people first.</li>
      <li><b>Bring RVFB staff in before the designs are set.</b> Staff saw our work mostly at the end. I'd
        review early sketches with them, since they know what is realistic to print, place and pay for,
        and treat faith groups and daycares as partners from the start, not just places to post flyers.</li>
      <li><b>Lead with clearer expectations earlier.</b> As PM, recruitment slipped when replies were slow.
        I'd set owners and deadlines on day one, check in more often, and ask for help sooner.</li>
    </ol>

    <div class="contact rv" style="margin-top:50px">
      <h2>Read the full research</h2>
      <p>Every finding, segment, the journey map and references are documented on our team's project
        site.</p>
      <div class="cbtns">
        <a class="btn" href="https://unrivaled-figolla-f9df00.netlify.app" target="_blank" rel="noopener">Open the full case study →</a>
        <a class="btn ghost" href="index.html#work">Back to work</a>
      </div>
    </div>
  </section>
</div>"""


# ═══════════════════════════════════════════════════════════════
# LOKO CASE STUDY
# ═══════════════════════════════════════════════════════════════
loko = """
<div class="cs-hero">
  <div class="wrap">
    <span class="label">Service design · HCDE 418</span>
    <h1>I'd already worked behind the counter.</h1>
    <p class="lede">Independent café owners want to collaborate with each other. They send DMs,
      emails and Reddit posts into the void. Loko is a platform that makes finding a collaborator
      feel like finding a date — because the hard part was never the wanting.</p>
    <div class="facts">
      <div class="fact"><span class="label">Role</span><b>Product Design &amp; Project Lead</b></div>
      <div class="fact"><span class="label">Methods</span><b>Field study, co-design, narrative prototyping</b></div>
      <div class="fact"><span class="label">Context</span><b>U-District, Seattle</b></div>
      <div class="fact"><span class="label">Year</span><b>2024–2025</b></div>
    </div>
  </div>
</div>

<div class="narrow cs-body">
  <section style="padding-top:44px">
    <h2 data-toc="The problem">The problem, in an owner's words</h2>
    <blockquote><p>I have sent like 5 DMs already. I also emailed people, posted on Reddit, even
      tried reaching out through Instagram and nobody replies.</p>
      <cite>Café owner — narrative prototype, Scene 1</cite></blockquote>
    <blockquote><p>I just wanna host more events or collabs but even finding people is actually
      so hard.</p><cite>Café owner — narrative prototype, Scene 1</cite></blockquote>
    <p>Outreach between small businesses is scattered across Instagram DMs, email and Reddit, with
      slow or no replies. The intent to collaborate is already there. The channel is broken.</p>

    <figure class="rv">
      <img src="img/loko-journey.jpg" alt="User journey map for the small business collaboration platform" loading="lazy">
      <figcaption>Journey map — from the frustration of cold outreach to a completed pop-up event.</figcaption>
    </figure>

    <h2 data-toc="What we found">What we found in the field</h2>
    <p>We ran field studies and co-design sessions across independent cafés in the U-District,
      then synthesized findings into four themes.</p>

    <h3>Cafés are already community infrastructure</h3>
    <ul>
      <li>Customers use cafés to study, socialise and stay for long stretches</li>
      <li>Physical design drives interaction — community tables, booths, varied seating</li>
      <li>Some customers buy and leave; others stay without ordering at all</li>
      <li>Regulars build real familiarity with staff</li>
    </ul>

    <h3>The collaboration instinct precedes any tool</h3>
    <ul>
      <li>Owners already partner through pop-ups, product displays and shared shelves</li>
      <li>One café runs a mini market featuring smaller brands only available online</li>
      <li>Collaboration measurably brings in more customers</li>
      <li>Events work best when they align with existing customer routines — simple, low-effort, relevant</li>
      <li>Large U-District events (cherry blossom festival, Chow Down, street fair) drive café traffic</li>
    </ul>

    <h3>The barriers are time, staff and language</h3>
    <ul>
      <li>Understaffing — staff multitask between taking orders and cleaning</li>
      <li>Language barriers limit customer interaction; the cashier is often the only fluent English speaker</li>
      <li>Time is the single biggest constraint on planning anything</li>
      <li>Costs must justify hosting an event at all</li>
      <li>Space constraints inside the café</li>
      <li>Lack of promotion leads to low engagement, which discourages the next attempt</li>
    </ul>

    <blockquote><p>Owners want to host events and collaborate. What they need is support planning
      them — and a way to find each other that doesn't cost a week of unanswered messages.</p>
      <cite>Synthesis — "Want more resources" theme</cite></blockquote>

    <figure class="rv">
      <img src="img/loko-findings.jpg" alt="Affinity board of findings grouped by theme" loading="lazy">
      <figcaption>Findings grouped into four themes across field notes and co-design sessions.</figcaption>
    </figure>

    <h2>Mapping the system</h2>
    <p>Before designing anything we mapped who touches whom — owners, staff, customers, student
      groups, neighboring businesses and the district events that already pull people in.</p>
    <div class="gal rv">
      <a href="img/loko-ecosystem.jpg" target="_blank" rel="noopener"><img src="img/loko-ecosystem.jpg" alt="Ecosystem map of local business relationships" loading="lazy"></a>
      <a href="img/loko-blueprint.jpg" target="_blank" rel="noopener"><img src="img/loko-blueprint.jpg" alt="Service blueprint for the collaboration platform" loading="lazy"></a>
    </div>
    <p class="label" style="margin-top:12px">Ecosystem map · service blueprint</p>

    <h2>The service</h2>
    <p>The swipe mechanic came from dating apps for a specific reason: owners told us the hardest
      part is <em>not knowing who's open to it</em>. A directory solves discovery. Swiping solves
      the signal — everyone on the other side has already said yes in principle.</p>
    <div class="grid3">
      <div class="cardy rv"><h3>Discover</h3>
        <p>Search and filter by business type, goals, audience and event interests. Or swipe
           through owners who have already flagged themselves as open to collaborating.</p></div>
      <div class="cardy rv"><h3>Connect</h3>
        <p>Messaging built into the platform, so outreach stops scattering across Instagram,
           email and Reddit. One place, one inbox, one thread per collaboration.</p></div>
      <div class="cardy rv"><h3>Plan</h3>
        <p>Shared event planning and promotion support, community channels, and a discussion forum
           where owners ask questions and share what worked.</p></div>
    </div>

    <figure class="rv">
      <img src="img/loko-structure.jpg" alt="Service design structure listing platform features" loading="lazy">
      <figcaption>Service structure — including onboarding support for businesses with limited online presence.</figcaption>
    </figure>

    <h2>Testing it as a story</h2>
    <p>We wrote a six-scene narrative prototype rather than jumping to screens: a frustrated café
      owner, a friend who recommends the platform, a bakery owner who replies within hours, a Zoom
      call, and a matcha-and-pastry pop-up that brings in both a regular and a first-time customer.</p>
    <p>Writing the story first exposed something a wireframe would have hidden — the moment that
      matters isn't the match. It's the <em>reply</em>. Everything in the interface should be
      working toward a response arriving fast enough to keep the momentum.</p>

    <figure class="rv">
      <img src="img/loko-userflow.jpg" alt="User flow diagram for the Loko app" loading="lazy">
      <figcaption>User flow — sign-up through to a confirmed collaboration.</figcaption>
    </figure>

    <h2>The app</h2>
    <p>Sage and cream, rounded cards, soft shadows. The visual language is deliberately calm:
      owners told us outreach already feels like rejection, so the interface shouldn't add to it.
      Real Seattle businesses populate the prototype — Offline Coffee, Seattle Fish Guys,
      Floranda Pop-Up — because testing against invented brands hides whether the card layout
      actually carries enough information to judge a partner.</p>

    <div class="gal rv phones">
      <a href="img/loko-ui-home.jpg" target="_blank" rel="noopener"><img src="img/loko-ui-home.jpg" alt="Loko home screen showing collaboration matches" loading="lazy"></a>
      <a href="img/loko-ui-explore.jpg" target="_blank" rel="noopener"><img src="img/loko-ui-explore.jpg" alt="Explore page — 24 businesses near you, filtered by category" loading="lazy"></a>
      <a href="img/loko-ui-filter.jpg" target="_blank" rel="noopener"><img src="img/loko-ui-filter.jpg" alt="Filter panel for narrowing collaboration matches" loading="lazy"></a>
      <a href="img/loko-ui-messages.jpg" target="_blank" rel="noopener"><img src="img/loko-ui-messages.jpg" alt="In-app messages so outreach stops scattering across platforms" loading="lazy"></a>
      <a href="img/loko-ui-events.jpg" target="_blank" rel="noopener"><img src="img/loko-ui-events.jpg" alt="Events management screen" loading="lazy"></a>
      <a href="img/loko-ui-detail.jpg" target="_blank" rel="noopener"><img src="img/loko-ui-detail.jpg" alt="Business detail view" loading="lazy"></a>
    </div>
    <p class="label" style="margin-top:12px">Home · explore · filters · messages · events · detail</p>

    <h2>What testing changed</h2>
    <p>We put the prototype in front of users and the headline was encouraging — and then
      specific. People liked it. They also told us exactly where it was thin.</p>
    <blockquote><p>The app is cute, calming and easy to understand. The swipe interaction makes
      business matching feel less stressful.</p><cite>Strongest positive feedback, user testing round</cite></blockquote>
    <p>Seven takeaways came out of the session. The one I owned:</p>

    <div class="phase rv"><span class="label">Takeaway 03 — my finding</span>
      <h3>Business profiles need more depth</h3>
      <p>Users liked the images and short descriptions, but a card doesn't tell you whether someone
        is a <em>good partner</em>. They wanted social and portfolio links, past collaborations,
        business limitations, what the owner can bring to the table, and what they're looking
        for — the things you'd actually weigh before committing a weekend to a joint pop-up.</p></div>

    <h3>The other six</h3>
    <ul>
      <li><strong>The matching idea works, the interaction needs teaching.</strong> Swiping felt
        familiar and low-pressure — but to anyone who has never used a swipe-based app it needs
        prompts or visual cues.</li>
      <li><strong>Filters need more dimensions.</strong> Free vs. paid collaboration, budget range,
        event type, company size, timeframe, distance. People also couldn't tell whether
        "collaboration timeframe" meant the planning window or the event date.</li>
      <li><strong>Trust has to be designed in.</strong> The repeated worry: how do I know this
        business will actually follow through? Response rates, past collaborations, reviews,
        confirmation steps before anything is final.</li>
      <li><strong>Messages need structure</strong> — grouped by prospective partners, active
        collaborations, past collaborations, event planning and saved businesses.</li>
      <li><strong>Onboarding prompts are too open-ended.</strong> Left to free-write, some owners
        write an essay and others write nothing. Structured questions fix the floor and the ceiling
        at once.</li>
      <li><strong>It needs a bigger swing.</strong> The sharpest critique: the prototype is a solid
        foundation but too bare. People wanted features specific to <em>business collaboration</em>,
        not just matching.</li>
    </ul>

    <figure class="rv">
      <img src="img/loko-testing.jpg" alt="User testing takeaways document" loading="lazy">
      <figcaption>Full user-testing synthesis. Takeaway 3 is mine.</figcaption>
    </figure>

    <h2>What I'd do differently</h2>
    <ul>
      <li>We designed the profile card before we knew what owners use to judge a partner. Testing
        caught it, but a single interview question would have caught it sooner.</li>
      <li>The swipe mechanic was borrowed on the assumption everyone knows it. Testing showed that
        assumption is only safe for people who've used dating apps.</li>
      <li>Trust came up repeatedly in research and still didn't make it into the first prototype.
        It should have been a primary design requirement, not a testing discovery.</li>
    </ul>

    <div class="contact rv" style="margin-top:50px">
      <h2>Next case study</h2>
      <p>Ten think-aloud sessions on a dating app — and one missing button that stopped everybody.</p>
      <div class="cbtns">
        <a class="btn" href="work-hinge.html">Hinge usability study →</a>
        <a class="btn ghost" href="index.html#work">All work</a>
      </div>
    </div>
  </section>
</div>"""


# ═══════════════════════════════════════════════════════════════
# HINGE
# ═══════════════════════════════════════════════════════════════
REC_ROWS = [
    ("High",   "Add a back button during onboarding",      "Cannot recover from errors",        10),
    ("Medium", "Improve Dating Preferences visibility",    "Cannot find core features",          7),
    ("Medium", "Clarify free vs. premium features upfront","Lack of system status visibility",   7),
    ("Medium", "Centralize Dealbreaker management",        "Scattered options prevent discovery",5),
    ("Medium", "Add tooltips for unclear terminology",     "Cannot make informed selections",    5),
    ("Medium", "Reduce pop-up interruptions",              "Disrupts task flow",                 4),
    ("High",   "Warn about locked settings during setup",  "Unexpected system constraints",      3),
    ("Medium", "Display a swipe-limit counter",            "No warning before interruption",     1),
]

def rec_chart():
    rows = ""
    for pri, rec, impact, n in REC_ROWS:
        pct = n * 10
        rows += f'''<tr>
      <th scope="row"><span class="pri {pri.lower()}">{pri}</span>{rec}</th>
      <td class="bar-cell"><span class="track"><span class="bar" style="--w:{pct}%"></span></span><b>{n}/10</b></td>
      <td class="impact">{impact}</td>
    </tr>'''
    return f'''<figure class="rv chart">
  <table class="recs">
    <caption>Recommendations ranked by how many of the ten participants each issue affected.</caption>
    <thead><tr><th scope="col">Recommendation</th><th scope="col">Users affected</th>
      <th scope="col">Usability impact</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
</figure>'''


hinge = f"""
<div class="cs-hero">
  <div class="wrap">
    <span class="label">Usability study · HCDE 417 · Team of 5</span>
    <h1>Ten people. One missing button.</h1>
    <p class="lede">We ran think-aloud usability sessions on Hinge's new-user experience with ten
      participants. Every single one of them hit the same wall — you cannot go back during
      onboarding. It became the highest-priority fix in our report.</p>
    <div class="facts">
      <div class="fact"><span class="label">Role</span><b>UX Experience &amp; UX Researcher</b></div>
      <div class="fact"><span class="label">Method</span><b>1:1 think-aloud usability testing</b></div>
      <div class="fact"><span class="label">Participants</span><b>10 — 8 new, 2 lapsed</b></div>
      <div class="fact"><span class="label">Year</span><b>2025</b></div>
    </div>
  </div>
</div>

<div class="narrow cs-body">
  <section style="padding-top:44px">
    <div class="figs rv">
      <div class="fig"><b>10</b><span>Participants</span></div>
      <div class="fig"><b>30–45</b><span>Minutes per session</span></div>
      <div class="fig"><b>3</b><span>Core findings</span></div>
      <div class="fig"><b>8</b><span>Ranked recommendations</span></div>
    </div>

    <h2>What we were asking</h2>
    <p>Hinge markets itself as "designed to be deleted" — a dating app built for intentional
      relationships. But getting to the app itself means answering 20+ demographic questions
      first, covering everything from age to political and religious belief.</p>
    <p>We evaluated two things: the new-user experience through onboarding, and whether people
      could find and understand <strong>Dating Preferences</strong> and <strong>Dealbreakers</strong>
      — the controls that shape who you see and who sees you.</p>

    <h3>Who we tested with</h3>
    <p>Ten participants aged 18–29, split into two groups: eight who had never used Hinge, and two
      lapsed users inactive for six months or more. That split let us separate genuine first-run
      confusion from habits formed by prior use.</p>

    <h3>How we ran it</h3>
    <p>Each session was moderated 1:1 over Zoom with phone screen-sharing, one moderator and at
      least one notetaker. Participants thought aloud while completing tasks, then answered
      follow-up interview questions. We scored each task against a shared success-criteria table —
      from <em>Success</em> through <em>Delayed Success</em> to <em>Failed</em> — so results stayed
      comparable across different moderators.</p>
    <p>Afterwards we open-coded the recordings and migrated everything to Miro for affinity
      diagramming: one sticky color per participant, ten categories, then grouped into themes.</p>

    <h2 data-toc="Finding 1: Onboarding">Finding 01 — Onboarding is long, rigid, and overwhelming</h2>
    <p>This was the biggest section of the study and produced the most severe issues. Six separate
      problems compound into one bad first impression.</p>

    <h3>There is no back button. At all.</h3>
    <p><strong>10 out of 10 participants</strong> were frustrated by this — the single most
      universal finding in the study. Moving forward is effortless; going back is impossible. One
      participant said it would make them consider deleting the app.</p>
    <blockquote><p>You can't, like, go back and adjust your preferences as you're doing it
      initially. You have to go through the whole onboarding and then adjust it later, which I
      think is… a little goofy.</p><cite>P3</cite></blockquote>
    <blockquote><p>There's no clear back path to adjust previous answers during onboarding. [This
      feels] kinda annoying. I'm thinking negatively about that.</p><cite>P4</cite></blockquote>

    <h3>Terminology people can't parse</h3>
    <p>Five of nine participants hit words they didn't understand — and the app offered no
      explanation. Two didn't know what <em>monogamy</em> and <em>non-monogamy</em> meant. Two
      couldn't tell <em>life partner</em> from <em>long-term</em>. One skipped the gender identity
      question entirely rather than answer something they didn't understand.</p>
    <blockquote><p>I'm not entirely sure what these mean. I'm just gonna assume monogamy is, like,
      two people in it… so maybe they should have the definition somewhere.</p><cite>P5</cite></blockquote>

    <h3>Pop-ups fragment the flow</h3>
    <p>Permissions, hints and Hinge+ upsells interrupt setup repeatedly. Participants understood
      why they existed and still found them intrusive — one noted premium prompts appeared before
      they'd had any chance to evaluate the free tier.</p>
    <blockquote><p>I keep getting these pop-ups every two seconds. I'm gonna blow this app up,
      bro… I get that they're necessary, but they break up the flow.</p><cite>P3</cite></blockquote>

    <h3>Skipping is possible but invisible</h3>
    <p>Two participants wanted to skip questions; only one worked out how. The skip control is so
      low-contrast that P8 assumed it didn't exist and tapped at random until something worked.</p>
    <blockquote><p>Oh, I can skip some questions, but it's not obvious that I can.</p><cite>P1</cite></blockquote>

    <h2 data-toc="Finding 2: Dealbreakers">Finding 02 — Dealbreakers are hard to find and harder to understand</h2>
    <p>Dating Preferences and Dealbreakers are how you control your match pool. Both fail at the
      first step: discovery.</p>
    <ul>
      <li>Every participant prompted to find Dating Preferences needed multiple attempts, wandering
        between pages until they stumbled on it. The icon is small and gives no clue what it does.</li>
      <li><strong>5 of 10</strong> could not easily locate Dealbreaker options — they're scattered
        across individual preference categories rather than centralized anywhere.</li>
      <li><strong>4 of 10</strong> didn't understand what a Dealbreaker <em>is</em>. One thought it
        was a tiebreaker for choosing between similar profiles, rather than a filter that excludes
        people.</li>
      <li>Hinge does display "Dealbreakers will limit who you see and who sees you" — none of those
        four noticed it.</li>
    </ul>
    <blockquote><p>The dating preference… finding that… I could find everything else but that.
      It's kind of like a small icon on the top left. You would not think that's that.</p>
      <cite>P6</cite></blockquote>
    <blockquote><p>I don't know, that one says Dealbreaker, and nothing else says Dealbreaker,
      so…</p><cite>P8</cite></blockquote>

    <h2 data-toc="Finding 3: What's free">Finding 03 — People can't tell what's free</h2>
    <p>Participants weren't hostile to premium features. They were frustrated by not knowing where
      the line was until they hit it.</p>
    <ul>
      <li><strong>7 of 10</strong> didn't realize how many features were premium-locked until they
        ran into them mid-exploration.</li>
      <li>Two discovered that preferences they'd set during <em>free</em> onboarding — like Dating
        Intentions — couldn't be changed later without upgrading. The choice was made before anyone
        said it was permanent.</li>
      <li>One participant found the swipe limit only by exhausting it. No counter, no warning.</li>
    </ul>
    <blockquote><p>Nope, that takes Hinge+. Dating intentions, that takes Hinge+. Active today,
      that takes Hinge+. Let me guess.</p><cite>P8</cite></blockquote>

    <h2>What we recommended</h2>
    <p>We ranked every fix by frequency and severity — how many participants hit it, and how badly
      it blocked them. Prioritising by user count rather than engineering effort kept the
      conversation on impact.</p>
    {{REC_CHART}}
    <p>The back button tops the list because it is the rare case where severity and reach line up
      perfectly: it affected everyone, it blocks error recovery entirely, and it is a small,
      well-understood piece of interface to add.</p>

    <h2>What I'd do differently</h2>
    <ul>
      <li>We used convenience and snowball sampling — most participants had an existing connection
        to someone on the team. That likely made people more comfortable than a stranger would
        have been, and more generous in their feedback.</li>
      <li>Eight new users to two lapsed users is lopsided. A more even split would have said more
        about what brings someone back after six months away.</li>
      <li>Everyone was 18–29. That's Hinge's core demographic, but it means we can say nothing
        about how the same onboarding reads to someone older.</li>
      <li>Two sessions were disrupted by genuine app bugs. Useful data about reliability, but it
        cost us task time we'd planned for the dealbreaker section.</li>
    </ul>

    <div class="contact rv" style="margin-top:50px">
      <h2>Next case study</h2>
      <p>Two quarters of community research for a Seattle food bank — and the award that came
        with it.</p>
      <div class="cbtns">
        <a class="btn" href="work-rvfb.html">Rainier Valley Food Bank →</a>
        <a class="btn ghost" href="index.html#work">All work</a>
      </div>
    </div>
  </section>
</div>"""
hinge = hinge.replace("{REC_CHART}", rec_chart())


# ═══════════════════════════════════════════════════════════════
# ABOUT
# ═══════════════════════════════════════════════════════════════
about = """
<div class="cs-hero">
  <div class="wrap">
    <span class="label">About Wenyi</span>
    <h1>Hi there, I'm Wenyi :)</h1>
    <p class="lede">Product designer and UX researcher. I combine user research, storytelling and
      visual craft to turn human insight into products that actually support people.</p>
  </div>
</div>

<div class="narrow cs-body">
  <section style="padding-top:44px">
    <h2>My story</h2>
    <p>I'm a recent graduate of the University of Washington Seattle with a B.S. in
      Human-Centered Design &amp; Engineering. My path through HCDE shaped the way I think: start
      with people, notice the context, make the next step easier, and keep refining with care.</p>
    <p>Before any of that, I worked as a barista. It's the reason my second case study is a
      platform for independent cafés — I already knew what a slow Tuesday feels like from behind
      the counter, what it's like when the one fluent English speaker is also the only person on
      register, and how much of a small business runs on relationships nobody has time to
      maintain. Going back into those cafés with a research protocol felt less like fieldwork and
      more like finally asking the questions I'd been sitting on for years.</p>
    <p>That's the thread through everything here. I'm drawn to the gap between something being
      <em>available</em> and someone being able to <em>reach</em> it — a food bank three blocks
      away that nobody's heard of, a café two doors down that can't get a reply.</p>

    <h2>What I'm looking for</h2>
    <p>Product design and UX research roles where research actually reaches the final artifact.
      I care about community-centred work, accessible systems, and teams that let a designer go
      to the site before writing the hypothesis.</p>

    <h2>Experience</h2>
    <div class="timeline">
      <div class="tl-item rv"><span class="label">Jan 2026 — Jun 2026 · Rainier Valley Food Bank Capstone</span>
        <h3>Product Designer, UX Researcher &amp; Project Manager</h3>
        <p>Covalence × Rainier Valley Food Bank. Led the visual identity and prototype suite
          across every deliverable, ran recruitment and multilingual survey distribution, and
          project-managed the phase where research became artifacts. Won the HCDE Capstone
          Engagement award. <a href="work-rvfb.html">Read the case study →</a></p></div>

      <div class="tl-item rv"><span class="label">2024 — 2026 · Society of Asian Scientists and Engineers at UW</span>
        <h3>Creative Director &amp; Marketing</h3>
        <p>Student-led engineering club at UW. Built the
          chapter's visual presence and ran marketing across events and social — the longest-running
          design practice on this page, and where most of my instinct for brand and community
          came from.</p></div>

      <div class="tl-item rv"><span class="label">Sep 2025 — Dec 2025 · Usability Study at UW</span>
        <h3>UX Experience &amp; UX Researcher</h3>
        <p>Hinge usability study. Moderated and took notes across think-aloud sessions with ten
          participants, then open-coded and affinity-mapped the results into three findings and a
          ranked set of recommendations. <a href="work-hinge.html">Read the case study →</a></p></div>

      <div class="tl-item rv"><span class="label">2024 — 2025 · Service Design at UW</span>
        <h3>Product Design &amp; Project Lead</h3>
        <p>Loko — a collaboration platform for independent local businesses. Led the product
          design and the team, ran café field studies and co-design sessions, and owned the
          profile-depth findings that came out of user testing.
          <a href="work-loko.html">Read the case study →</a></p></div>
    </div>

    <h2>Skills</h2>
    <div class="pills">
      <span class="pill">UX Research</span><span class="pill">Interaction Design</span>
      <span class="pill">Prototyping</span><span class="pill">Product Strategy</span>
      <span class="pill">Visual Systems</span><span class="pill">Accessibility</span>
      <span class="pill">Service Design</span><span class="pill">Figma</span>
      <span class="pill">Framer</span><span class="pill">Storytelling</span>
    </div>

    <h2>Beyond design</h2>
    <p>I make content for social media, edit video, and spend as much time as I can with people I
      love and in places I haven't been yet. It keeps me observant — and most of what I notice
      ends up in the <a href="playground.html">playground</a>.</p>

    <div class="contact rv" style="margin-top:50px">
      <h2>Say hi</h2>
      <p>I'd love to hear what you're working on.</p>
      <div class="cbtns">
        <a class="btn" href="mailto:wenyitsai6@gmail.com">wenyitsai6@gmail.com</a>
        <a class="btn ghost" href="work.html">See my work</a>
      </div>
    </div>
  </section>
</div>"""


# ═══════════════════════════════════════════════════════════════
# PLAYGROUND
# ═══════════════════════════════════════════════════════════════
playground = """
<div class="cs-hero pg-hero">
  <div class="wrap wide">
    <span class="label">Play</span>
    <h1>Making things for the fun of it</h1>
    <p class="lede">Posters, social graphics, event branding and app prototypes: the work I make
      outside of research, where I get to play with type, color and illustration. Drag the pieces
      around, or click one to see it all.</p>
  </div>
</div>

<section class="pg">
    <div class="desk" id="desk">
      <span class="desk-glow g1" aria-hidden="true"></span>
      <span class="desk-glow g2" aria-hidden="true"></span>
      <span class="desk-glow g3" aria-hidden="true"></span>
      <button class="desk-tidy" id="deskTidy" type="button">Tidy up</button>
    </div>
</section>

<div class="lb" id="lb" role="dialog" aria-modal="true" aria-labelledby="lbTitle" hidden>
  <div class="lb-panel">
    <div class="lb-head">
      <div><h2 id="lbTitle"></h2><span id="lbMeta"></span></div>
      <button class="lb-x" id="lbX" aria-label="Close">&times;</button>
    </div>
    <div class="lb-grid" id="lbGrid"></div>
  </div>
</div>

<script>
/* ── Add work here ─────────────────────────────────────────────
   Each entry is one print on the desk. Its preview plays through every slide on its own;
   clicking (without dragging) opens every piece at once. Web copies live in img/playground/
   (made from the Artwork folder: 1080px wide, never cropped).
   at: where it sits on the desk — x in % of desk width, y in px, r = tilt in degrees
   slide: {src, w, h, title?} */
var P = 'img/playground/';
function seq(dir, n){ var a=[]; for(var i=1;i<=n;i++)
  a.push({src:P+dir+'/'+(i<10?'0':'')+i+'.webp', w:1080, h:1350}); return a; }
function poster(file, title, h){ return {src:P+'posters/'+file, w:1080, h:h, title:title}; }

var WORK = [
  /* Board 25-26 cover + Wenyi's card, Core 24-25 cover, General Officers cover, Wenyi's Core intro */
  {id:'officers', title:'SASE Officer Intros', meta:'Club projects · 2024–2026', tape:'leaf',
   at:{x:2.5, y:70, r:-4}, slides:seq('officers',5)},
  {id:'posters', title:'SASE Event Posters', meta:'Club projects · 2024–2026', tape:'lime',
   at:{x:26.5, y:190, r:3}, slides:[
    poster('ice-skate.webp', 'Ice Skate with SASE', 1397),
    poster('makers-fair-smiski.webp', "Maker's Fair", 1440),
    poster('industry-networking-night.webp', 'Industry Networking Night', 1397),
    poster('sase-17th-birthday.webp', 'SASE turns 17', 1080),
    poster('pots-and-paints.webp', 'Pots & Paints · Spring General Meeting', 1350),
    poster('labubu-fundraiser.webp', 'Labubu Fundraiser', 1350),
    poster('fall-general-meeting.webp', 'Fall General Meeting', 1080),
    poster('professional-headshots.jpg', 'Free Professional Headshots', 1303),
    poster('makers-fair-miffy-ticket.webp', 'Makers Fair', 1397),
    poster('winter-general-meeting.webp', 'Winter General Meeting', 1080),
    poster('officer-application.webp', 'General Officer Application', 1080),
    poster('red-square-collectibles.webp', 'Collectibles & Free Cookies', 1080),
    poster('makers-fair-miffy-keychains.webp', 'Miffy in STEM', 1350),
    poster('stickers-and-totes.webp', 'Stickers & Tote Bags', 1080)
  ]},
  /* frames cropped from the case-study slides, told in order: identity → print → wayfinding → on site */
  {id:'love', title:'Love Festival', meta:'Event branding & wayfinding · Class project · Fall 2024', tape:'leaf',
   at:{x:74.5, y:170, r:5}, slides:[
    {src:P+'love-festival/01.webp', w:1080, h:1350, title:'The wordmark'},
    {src:P+'love-festival/02.webp', w:1080, h:1350, title:'Wordmark system: B&W, color and variations'},
    {src:P+'love-festival/03.webp', w:1080, h:1350, title:'Poster iterations'},
    {src:P+'love-festival/04.webp', w:1080, h:1350, title:'Final poster'},
    {src:P+'love-festival/05.webp', w:1080, h:1350, title:'Festival map'},
    {src:P+'love-festival/06.webp', w:1080, h:1350, title:'Freestanding sign · 3 × 7 ft'},
    {src:P+'love-festival/07.webp', w:1080, h:1350, title:'The sign on campus, to scale'}
  ]},
  /* FigBuild 2025 hackathon, team Pigma. Screens exported from the team's Figma deck */
  /* demo: the cover runs the Figma prototype on its own. Screens are the prototype frames
     (393 wide, h = frame height); each tap is [screen, x, y, next screen] using the hotspot
     centres from the prototype's own links, in frame px. */
  {id:'emokin', title:'Emotion Kin', meta:'Hackathon project · FigBuild 2025', tape:'butter',
   at:{x:50.5, y:40, r:-2.5}, badge:'Prototype demo',
   demo:{vw:393, vh:852, fit:'contain', screens:[914,961,852,852,853,852,852,852,852].map(function(h,i){
           return {src:P+'emotion-kin/proto/0'+(i+1)+'.webp', h:h}; }),
         /* [screen, x, y, w, h, next, what happens]: the tapped element's box in frame px,
            from the prototype's own hotspots (checked against the screens) */
         taps:[[0, 16,374,361,88, 1, 'Tap the Anxiety check-in'],
               [1,103,847, 88,80, 2, 'Open Talk'],
               [2,287,220, 76,32, 3, 'Tap “Let’s talk”'],
               [3,341, 68, 48,48, 4, 'Start a video call'],
               [4,311,745, 52,52, 3, 'End the call'],
               [3,  4, 68, 48,48, 2, 'Back to Chats'],
               [2,297,738, 88,80, 5, 'Open Shelter'],
               [5,147,664,232,50, 6, 'Tap “Set Time”'],
               [6, 16,342,361,40, 7, 'Rest for 3 hours'],
               [7,147,664,232,50, 8, 'Tap “Activate Shelter”'],
               [8,204,550,144,40, 0, 'Tap “Exit Shelter”']]},
   slides:[
    {src:P+'emotion-kin/01.webp', w:1080, h:1350, title:'Emotion Kin: emotions, your closest companions'},
    {src:P+'emotion-kin/02.webp', w:1080, h:1350, title:'Home: check current events & emotions'},
    {src:P+'emotion-kin/03.webp', w:1080, h:1350, title:'Emotion Center: tracking the emotional flow'},
    {src:P+'emotion-kin/04.webp', w:1080, h:1350, title:'Chat: talking with your Emotion Kin'},
    {src:P+'emotion-kin/05.webp', w:1080, h:1350, title:'Video call with Anxiety'},
    {src:P+'emotion-kin/06.webp', w:1080, h:1350, title:'Shelter: setting a pause'},
    {src:P+'emotion-kin/07.webp', w:1080, h:1350, title:'Shelter: resting, then returning'}
  ]}
,
  /* Eventure: team ticketing app (Wenyi: ticket details + discounts). The cover runs the
     mobile prototype; taps are the prototype's own hotspots (375 x 812 frames). */
  {id:'eventure', title:'Eventure', meta:'Ticketing app · Team project', tape:'lime',
   at:{x:38, y:640, r:-3}, badge:'Prototype demo',
   demo:{vw:375, vh:812, fit:'top',
         bg:'radial-gradient(circle at 15% 15%,rgba(31,78,217,.28),transparent 45%),radial-gradient(circle at 85% 85%,rgba(194,219,239,.9),transparent 50%),#FBF6E3',
         screens:[1,2,3,4,5,6,7].map(function(i){ return {src:P+'eventure/proto/0'+i+'.webp', h:812}; }),
         taps:[[0, 97,768, 25,24, 1, 'Search'],
               [1,332,168, 14,14, 2, 'Open filters'],
               [2, 36,580, 93,34, 3, 'Concerts'],
               [3, 62,698,263,36, 4, 'Search'],
               [4, 38,263,298,159,5, 'Tyler, The Creator'],
               [5,  1,383,374,66, 6, 'Pick a date'],
               [6,175,754, 40,30, 0, 'Home']]},
   slides:[
    {src:P+'eventure/01.webp', w:1080, h:1350, title:'Home and Explore'},
    {src:P+'eventure/02.webp', w:1080, h:1350, title:'Filtering by location, price and category'},
    {src:P+'eventure/03.webp', w:1080, h:1350, title:'Concert results and ticket details with discounts'}
  ]}
];
/* little things on the desk — draggable, purely decorative */
var STICKERS = [
  {id:'dumpling', html:'<img src="'+P+'stickers/dumpling.webp" alt="" draggable="false">',
   cls:'stk', at:{x:72, y:1180, r:14}},
  {id:'logo', html:'<img src="img/wt-logo.png" alt="" draggable="false">',
   cls:'stk logo', at:{x:88, y:24, r:-12}},
  {id:'dumpling2', html:'<img src="'+P+'stickers/dumpling.webp" alt="" draggable="false">',
   cls:'stk small', at:{x:10, y:1150, r:-24}}
];

(function(){
  var DUR=1600, still=matchMedia('(prefers-reduced-motion: reduce)').matches,
      flat=function(){ return matchMedia('(max-width:860px)').matches; },
      desk=document.getElementById('desk'), cur=document.getElementById('cur'),
      players=[], items=[], top=10, KEY='wt-play-desk-7', saved={};
  try { saved=JSON.parse(localStorage.getItem(KEY))||{}; } catch(e) {}

  /* ── prints ── */
  WORK.forEach(function(g, gi){
    var tall=g.slides.reduce(function(m,s){ return s.h/s.w>m.h/m.w?s:m; });
    var el=document.createElement('button'); el.type='button'; el.className='print';
    el.setAttribute('aria-label',g.title+', '+g.meta+'. '+g.slides.length+' pieces, opens a gallery');
    el.innerHTML='<span class="tape t-'+g.tape+'" aria-hidden="true"></span>'+
      '<span class="print-photo" style="aspect-ratio:'+tall.w+'/'+tall.h+'">'+
      '<img class="on" alt="" decoding="async" draggable="false"><img alt="" decoding="async" draggable="false">'+
      '<span class="print-count">'+(g.badge||'1 / '+g.slides.length)+'</span></span>'+
      '<span class="print-cap"><b>'+g.title+'</b><span>'+g.meta+'</span></span>';
    desk.appendChild(el);

    if(g.demo){ players.push(demoPlayer(g, el, gi));
      items.push({el:el, id:g.id, at:g.at, open:function(){ openViewer(g, el); }}); return; }
    var imgs=el.querySelectorAll('img'), badge=el.querySelector('.print-count'),
        p={i:0, cur:0, timer:null, seen:false, gi:gi, el:el}, seq=g.preview||g.slides;
    imgs[0].src=seq[0].src;
    function go(n){
      var s=seq[n], pre=new Image();
      pre.onload=function(){
        var next=imgs[1-p.cur]; next.src=s.src;
        next.classList.add('on'); imgs[p.cur].classList.remove('on');
        p.cur=1-p.cur; p.i=n; if(!g.badge) badge.textContent=(n+1)+' / '+g.slides.length;
      };
      pre.src=s.src;
    }
    p.start=function(){ if(still||p.timer) return;
      p.timer=setInterval(function(){ go((p.i+1)%seq.length); },g.dur||DUR); };
    p.stop=function(){ clearInterval(p.timer); p.timer=null; };
    players.push(p);
    items.push({el:el, id:g.id, at:g.at, open:function(){ openViewer(g, el); }});
  });

  /* ── prototype demo (js/demo.js): the tapped element lights up, a finger presses it ── */
  function demoPlayer(g, el, gi){
    var photo=el.querySelector('.print-photo');
    photo.querySelectorAll('img').forEach(function(i){ i.remove(); });
    var p=window.wtDemo(photo, g.demo);
    p.gi=gi; p.el=el; return p;
  }

  /* ── stickers ── */
  STICKERS.forEach(function(s){
    var el=document.createElement('div'); el.className='desk-item '+s.cls;
    el.setAttribute('aria-hidden','true'); el.innerHTML=s.html;
    desk.appendChild(el); items.push({el:el, id:s.id, at:s.at});
  });

  /* ── placement ── */
  function place(it, x, y, r){
    it.x=x; it.y=y; it.r=r;
    it.el.style.left=x+'%'; it.el.style.top=y+'px'; it.el.style.setProperty('--r', r+'deg');
  }
  function layout(fresh){
    items.forEach(function(it){
      var s=!fresh&&saved[it.id];
      place(it, s?s.x:it.at.x, s?s.y:it.at.y, s?s.r:it.at.r);
      it.el.style.zIndex=s&&s.z?s.z:'';
      if(s&&s.z>top) top=s.z;
    });
  }
  function save(){
    var o={}; items.forEach(function(it){ o[it.id]={x:it.x, y:it.y, r:it.r, z:+it.el.style.zIndex||0}; });
    try { localStorage.setItem(KEY, JSON.stringify(o)); } catch(e) {}
  }
  layout(false);
  document.getElementById('deskTidy').onclick=function(){
    try { localStorage.removeItem(KEY); } catch(e) {}
    saved={}; top=10; desk.classList.add('tidying');
    layout(true); setTimeout(function(){ desk.classList.remove('tidying'); },700);
  };

  /* ── drag: pick up, tilt with the motion, settle where dropped ── */
  items.forEach(function(it){
    var sx, sy, ox, oy, lx, moving=false, down=false, W, H;
    it.el.addEventListener('pointerdown', function(e){
      if(flat()||e.button>0) return;
      down=true; moving=false; sx=lx=e.clientX; sy=e.clientY;
      var d=desk.getBoundingClientRect(), r=it.el.getBoundingClientRect();
      W=d.width; H=d.height;
      ox=it.el.offsetLeft; oy=it.el.offsetTop;
      it.el.setPointerCapture(e.pointerId);
    });
    it.el.addEventListener('pointermove', function(e){
      if(!down) return;
      var dx=e.clientX-sx, dy=e.clientY-sy;
      if(!moving){ if(Math.abs(dx)<5&&Math.abs(dy)<5) return;
        moving=true; it.el.classList.add('lifted'); it.el.style.zIndex=++top;
        if(cur) cur.classList.add('grabbing'); }
      var nx=Math.max(-40, Math.min(W-it.el.offsetWidth+40, ox+dx)),
          ny=Math.max(-20, Math.min(H-it.el.offsetHeight+20, oy+dy));
      it.el.style.left=(nx/W*100)+'%'; it.el.style.top=ny+'px';
      var tilt=Math.max(-14, Math.min(14, (e.clientX-lx)*0.9));
      it.el.style.setProperty('--tilt', tilt+'deg'); lx=e.clientX;
    });
    function end(){
      if(!down) return; down=false;
      if(cur) cur.classList.remove('grabbing');
      if(!moving) return;
      it.el.classList.remove('lifted'); it.el.style.setProperty('--tilt','0deg');
      it.x=parseFloat(it.el.style.left); it.y=parseFloat(it.el.style.top);
      it.r=Math.round((it.r+(Math.random()*4-2))*10)/10; it.el.style.setProperty('--r', it.r+'deg');
      save();
    }
    it.el.addEventListener('pointerup', end);
    it.el.addEventListener('pointercancel', end);
    it.el.addEventListener('click', function(e){
      if(moving){ moving=false; e.preventDefault(); return; }   /* that was a drag */
      if(it.open) it.open();
    });
  });

  /* ── background drifts gently with the cursor ── */
  if(!still) desk.addEventListener('pointermove', function(e){
    var d=desk.getBoundingClientRect();
    desk.style.setProperty('--mx', ((e.clientX-d.left)/d.width-.5).toFixed(3));
    desk.style.setProperty('--my', ((e.clientY-d.top)/d.height-.5).toFixed(3));
  });

  /* previews play only while on screen; staggered so they don't flip in unison */
  var io=new IntersectionObserver(function(es){ es.forEach(function(e){
    var p=players.filter(function(x){ return x.el===e.target; })[0];
    if(e.isIntersecting){ if(!p.seen){ p.seen=true; setTimeout(p.start, p.gi*400); } else p.start(); }
    else p.stop();
  }); },{threshold:.25});
  players.forEach(function(p){ io.observe(p.el); });
  document.addEventListener('visibilitychange',function(){
    players.forEach(function(p){ if(document.hidden) p.stop(); else if(p.seen) p.start(); }); });

  /* ── gallery: every piece in the folder at once, natural size, never cropped ── */
  var lb=document.getElementById('lb'), grid=document.getElementById('lbGrid'), opener=null;
  function openViewer(g, from){
    opener=from;
    document.getElementById('lbTitle').textContent=g.title;
    document.getElementById('lbMeta').textContent=g.meta+' · '+g.slides.length+' pieces';
    grid.innerHTML=g.slides.map(function(s,k){
      var alt=(s.title||g.title+', '+(k+1)+' of '+g.slides.length);
      return '<figure><img src="'+s.src+'" width="'+s.w+'" height="'+s.h+'" alt="'+alt.replace(/"/g,'&quot;')+
        '" loading="lazy" decoding="async">'+(s.title?'<figcaption>'+s.title+'</figcaption>':'')+'</figure>';
    }).join('');
    lb.hidden=false; lb.scrollTop=0;
    players.forEach(function(p){ p.stop(); });
    document.documentElement.classList.add('lb-open'); document.getElementById('lbX').focus();
  }
  function close(){ lb.hidden=true; grid.innerHTML='';
    document.documentElement.classList.remove('lb-open');
    players.forEach(function(p){ if(p.seen) p.start(); }); if(opener) opener.focus(); }
  document.getElementById('lbX').onclick=close;
  lb.addEventListener('click',function(e){ if(e.target===lb) close(); });
  document.addEventListener('keydown',function(e){ if(!lb.hidden&&e.key==='Escape') close(); });
})();
</script>"""


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    print("Building:")
    page("index.html", "Wenyi Tsai — Product Designer & UX Researcher",
         "Product designer and UX researcher working on the gap between available and reachable.", home)
    page("work-rvfb.html", "Rainier Valley Food Bank — Wenyi Tsai",
         "How I led the design of a multilingual outreach system the Rainier Valley Food Bank now uses as its outreach roadmap.", rvfb)
    page("work-loko.html", "Loko — Wenyi Tsai",
         "Service design for independent business collaboration, built from café fieldwork.", loko)
    page("work-hinge.html", "Hinge Usability Study — Wenyi Tsai",
         "A usability study of Hinge's onboarding flow and dealbreaker filters.", hinge)
    page("playground.html", "Play — Wenyi Tsai",
         "Posters, photography, motion and everything that isn't a case study.", playground + REACH)
    print("Done.")
