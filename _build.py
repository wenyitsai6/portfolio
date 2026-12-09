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

# Loko feature demos (The design section): one short loop per screen, on the same prototype
# frames as LOKO_DEMO. Screen indexes are local to each demo's own screen list.
def _lk(frames, taps):
    H = {1: 874, 2: 874, 3: 2696, 4: 874, 5: 874, 6: 874, 7: 874, 8: 874, 9: 1517}
    return json.dumps({"vw": 402, "vh": 874, "fit": "top",
                       "screens": [{"src": f"img/loko-proto/{f:02d}.webp", "h": H[f]} for f in frames],
                       "taps": taps}, ensure_ascii=True)
LOKO_FEATS = {
    "FEAT_ONBOARD": json.dumps({"vw": 402, "vh": 874, "fit": "top",
        "screens": [{"src": "img/loko/signup.webp", "h": 874}, {"src": "img/loko/getstarted.webp", "h": 874},
                    {"src": "img/loko/setup-full.webp", "h": 1417}, {"src": "img/loko-proto/01.webp", "h": 874}],
        "taps": [
            [0, 90, 538, 225, 36, 1, "Create account"],
            [1, 98, 550, 205, 45, 2, "My Profile"],
            [2, 22, 60, 374, 200, 2, "Business name and location", {"look": True}],
            [2, 22, 290, 374, 100, 2, "What type of business", {"look": True}],
            [2, 22, 400, 374, 290, 2, "A short description", {"look": True}],
            [2, 20, 705, 375, 180, 2, "Who you want to work with", {"scroll": 543, "look": True}],
            [2, 20, 920, 375, 110, 2, "Collaboration goals", {"look": True}],
            [2, 20, 1060, 375, 90, 2, "Photos of the space", {"look": True}],
            [2, 20, 1165, 375, 95, 2, "Social media", {"look": True}],
            [2, 88, 1307, 225, 36, 3, "Save profile"],
            [3, 11, 241, 374, 358, 0, "Straight to the first matches"]]}, ensure_ascii=True),
    "FEAT_HOME": _lk([1, 2, 3], [
        [0, 11, 241, 374, 358, 1, "Swipe a cafe card", {"drag": [-150, 0]}],
        [1, 17, 238, 364, 348, 2, "Open their profile"],
        [2, 28, 2605, 52, 44, 0, "Back home", {"scroll": 1822}]]),
    "FEAT_PROFILE": _lk([3], [
        [0, 14, 540, 372, 240, 0, "What they do", {"look": True}],
        [0, 14, 1225, 372, 260, 0, "Collaboration goals", {"scroll": 1000, "look": True}],
        [0, 16, 1800, 384, 290, 0, "Hosting and past collaborations", {"scroll": 1450, "look": True}],
        [0, 16, 2108, 382, 280, 0, "You have a lot in common", {"scroll": 1822, "look": True}],
        [0, 0, 140, 402, 260, 0, "Back to the top", {"scroll": 0, "look": True}]]),
    "FEAT_EXPLORE": _lk([4, 5], [
        [0, 336, 121, 31, 31, 1, "Open filters"],
        [1, 210, 773, 154, 35, 0, "Apply filters"]]),
    "FEAT_INBOX": _lk([6, 7], [
        [0, 14, 188, 374, 92, 0, "A new message", {"look": True}],
        [0, 14, 300, 374, 475, 0, "Every partner in one inbox", {"look": True}],
        [0, 320, 803, 25, 32, 1, "Account"],
        [1, 32, 400, 343, 285, 1, "Profile, collaborations, posts, settings", {"look": True}],
        [1, 230, 806, 34, 28, 0, "Back to messages"]]),
    "FEAT_EVENTS": _lk([8, 9], [
        [0, 20, 130, 362, 36, 0, "Current, requests, past", {"look": True}],
        [0, 18, 210, 367, 111, 1, "Open the pop-up"],
        [1, 18, 322, 366, 170, 1, "Date, time and place", {"look": True}],
        [1, 18, 510, 366, 240, 1, "Reminders", {"look": True}],
        [1, 16, 890, 384, 300, 1, "Shared prep checklist", {"scroll": 643, "look": True}],
        [1, 16, 1200, 384, 240, 1, "Who brings what", {"look": True}],
        [1, 18, 58, 52, 52, 0, "Back to the timeline", {"scroll": 0}]]),
}

LOKO_CARD = card(
    "work-loko.html", "img/cover-loko.webp",
    ["img/loko-ui-home.jpg", "img/loko-ui-messages.jpg", "img/loko-ui-filter.jpg"],
    [("Product design", False), ("Project lead", False), ("Service design", False)],
    "Loko — collaboration for local business",
    "Small business owners want to collaborate but have no time to go looking. Through field research, "
    "interviews and co-design, I proposed swipe-based matching to help local businesses find the right partner, fast.",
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
                     "s": "One participant saw no way out and tapped anywhere else"}}],
        [3, 352, 37, 36, 36, 4, "Find preferences", {"zoom": 1.6, "path": [[230, 270], [370, 270], [405, 55]],
            "note": {"n": "2.1", "t": "Preferences are hard to find",
                     "s": "6/10 needed several tries to find the icon"}}],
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
    "Ten think-aloud sessions on Hinge's first-run experience. All ten participants looked for a "
    "back button that onboarding doesn't have. We turned that and eleven other issues into a fix "
    "list ranked by severity and by how many people each one affected.",
    [("10/10", "Couldn't go back"), ("3", "Core findings"), ("12", "Ranked fixes")],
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
          Most of what I notice off the clock ends up in <a href="playground.html">Play</a>.</p>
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

          <div class="tl-item rv"><span class="label">Sep 2024 — Jun 2026 · Society of Asian Scientists and Engineers at UW</span>
            <h4>Creative Director &amp; Marketing</h4>
            <p>Student-led engineering club at UW. Built the chapter's visual presence and ran
              marketing across events and social.</p>
            <p class="tl-res"><span class="label">Result</span> The longest-running design practice
              on this page — and where most of my instinct for brand and community came from.</p></div>

          <div class="tl-item rv"><span class="label">Mar 2026 — Jun 2026 · Service Design at UW</span>
            <h4>Product Design &amp; Project Lead</h4>
            <p>Loko — a collaboration platform for independent local businesses. Led product design
              and the team, ran café field studies and co-design sessions.</p>
            <p class="tl-res"><span class="label">Result</span> Ten screens, a service blueprint,
              and the profile-depth finding that came out of user testing.
              <a href="work-loko.html">Case study →</a></p></div>

          <div class="tl-item rv"><span class="label">Sep 2025 — Dec 2025 · Usability Study at UW</span>
            <h4>UX Experience &amp; UX Researcher</h4>
            <p>Hinge onboarding and dealbreakers. Moderated and took notes across think-aloud
              sessions with ten participants, then coded and affinity-mapped the results.</p>
            <p class="tl-res"><span class="label">Result</span> Three findings and eight
              recommendations ranked by how many users each issue affected.
              <a href="work-hinge.html">Case study →</a></p></div>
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
    <div class="cs-cover">
      <figure class="hero-shot"><img src="img/rvfb/team.webp" alt="Team Covalence at the HCDE Capstone Showcase in matching shirts, beside the RVFB pole banner and project poster">
        <figcaption>Team Covalence at the 2026 HCDE Capstone Showcase, with the pole banner and project poster.</figcaption></figure>
    </div>
    <div class="cs-intro">
      <div class="cs-title">
        <span class="label">🏆 2026 HCDE Undergraduate Capstone Award · Engagement</span>
        <h1>The outreach roadmap a food bank now uses to reach its neighbors</h1>
      </div>
      <div class="cs-meta">
        <p class="lede">Residents living steps from the Rainier Valley Food Bank were the least likely to walk
          in. Over two quarters, my team found out why, and I led the design of a multilingual outreach
          system that RVFB is now using as the roadmap for its outreach strategy.</p>
        <div class="facts">
          <div class="fact"><span class="label">My role</span><b class="fact-list"><span>Lead Designer</span><span>UX Researcher</span><span>Project Manager (Phase 3)</span></b></div>
          <div class="fact"><span class="label">Skills</span><b class="fact-list"><span>User Research</span><span>Prototyping</span><span>Project Management</span><span>Cross-functional Collaboration</span></b></div>
          <div class="fact"><span class="label">Team</span><b class="fact-list"><span>Wenyi Tsai</span><span>Michelle Nguyen</span><span>Justis Peppin</span><span>Angel Torres-Puga</span></b></div>
          <div class="fact"><span class="label">Timeline</span><b class="fact-list"><span>Winter–Spring 2026</span><span>2 quarters</span></b></div>
        </div>
      </div>
    </div>
  </div>
</div>

<div class="narrow cs-body">
  <section style="padding-top:44px">

    <h2 data-toc="Overview">At a glance</h2>
    <div class="figs rv">
      <div class="fig"><b>53.8%</b><span>of surveyed residents had never heard of RVFB</span></div>
      <div class="fig"><b>6</b><span>languages our community survey ran in</span></div>
      <div class="fig"><b>15</b><span>conversations: 10 on site, 5 in-depth interviews</span></div>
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

    <h2 data-toc="The Challenge">The Challenge: the closest neighbors weren't walking in</h2>
    <p class="gist"><span>In short</span>Neighbors living steps away were the least likely to walk in.</p>
    <p>RVFB serves one of Seattle's most diverse neighborhoods, and anyone can use it, regardless of
      income, housing or immigration status. Yet staff noticed something odd: most of their in-person
      shoppers traveled in from outside the neighborhood, while residents living nearby were
      underrepresented.</p>
    <p>RVFB's brief asked us to find out <em>why</em> neighbors weren't using the food bank, and
      <em>how</em> to change it. We framed one question for the whole project:</p>
    <blockquote class="hmw"><p>How might we increase engagement, trust and perceived accessibility among
      nearby residents who are not currently using RVFB's services?</p></blockquote>

    <h2 data-toc-skip>What neighbors struggled with, and what I changed</h2>
    <p>Our field study, survey and interviews pointed to the same four barriers. Each design decision
      traces back to one of them.</p>
    <div class="bxs">
      <div class="bx rv">
        <div class="bx-q"><span class="bx-k">Barrier 1</span><b>“I didn't know it was there.”</b><span>53.8% of surveyed residents had never heard of RVFB.</span></div>
        <span class="bx-arr" aria-hidden="true">&rarr;</span>
        <a class="bx-fix" href="img/rvfb-d-busad.jpg" data-zoom><img src="img/rvfb-d-busad.jpg" alt="Bus shelter ad for RVFB" loading="lazy"></a>
        <div class="bx-f"><span class="bx-k">What I changed</span><b>Put RVFB in their daily path</b><span>Bus shelters, transit ads, banners and flyers where residents already pass.</span></div>
      </div>
      <div class="bx rv">
        <div class="bx-q"><span class="bx-k">Barrier 2</span><b>“I'd be embarrassed to be seen there.”</b><span>Stigma was the most cited reason for not using a food bank, strongest among younger adults.</span></div>
        <span class="bx-arr" aria-hidden="true">&rarr;</span>
        <a class="bx-fix" href="img/rvfb-d-busbanner.jpg" data-zoom><img src="img/rvfb-d-busbanner.jpg" alt="Transit ad reading Your neighbors shop here, so can you" loading="lazy"></a>
        <div class="bx-f"><span class="bx-k">What I changed</span><b>Messaging built on belonging</b><span>A dignity-first voice: <em>“Your neighbors shop here. So can you.”</em></span></div>
      </div>
      <div class="bx rv">
        <div class="bx-q"><span class="bx-k">Barrier 3</span><b>“I couldn't find the door.”</b><span>Visitors arriving by bus couldn't spot the entrance, and signs were text-heavy.</span></div>
        <span class="bx-arr" aria-hidden="true">&rarr;</span>
        <a class="bx-fix" href="img/rvfb-d-banner.jpg" data-zoom><img src="img/rvfb-d-banner.jpg" alt="Pole banner with hours, address and QR code" loading="lazy"></a>
        <div class="bx-f"><span class="bx-k">What I changed</span><b>Signage you can read from the street</b><span>Big hours, address and a QR code on the approach from the bus stop.</span></div>
      </div>
      <div class="bx rv">
        <div class="bx-q"><span class="bx-k">Barrier 4</span><b>“It's not in my language.”</b><span>Most regular visitors aren't English speakers, yet materials were mostly in English.</span></div>
        <span class="bx-arr" aria-hidden="true">&rarr;</span>
        <a class="bx-fix" href="img/rvfb-bag.jpg" data-zoom><img src="img/rvfb-bag.jpg" alt="Tote reading Food for everyone in English, Spanish and Chinese" loading="lazy"></a>
        <div class="bx-f"><span class="bx-k">What I changed</span><b>Multilingual by default</b><span>RVFB's most-spoken languages, plus QR codes to multilingual information.</span></div>
      </div>
    </div>

    <h2 data-toc="Research">How we researched it</h2>
    <p class="gist"><span>In short</span>See it, survey it, hear it, then decide who to design for.</p>
    <p>Four methods over two quarters, each one shaping the next. Field observation came first so that
      everything after it was grounded in what we actually saw.</p>

    <h3>1 · Field study: 90 minutes on site</h3>
    <p>Two teammates ran 10 rapid-fire interviews with staff and visitors while the rest of us walked
      the site and documented it in photos: how the building reads from the street, the bus stop, entry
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
        <div class="links">
          <a href="https://docs.google.com/forms/d/e/1FAIpQLSe-oQFpNNv-MMcpai9kPFzUw9Ew6rBVws1Uu9r_r_AfKqxa6A/viewform" target="_blank" rel="noopener"><span class="lk-k">Survey</span>See the survey we sent out<i>&rarr;</i></a>
        </div>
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
    <p>Our cultural synthesis across the field study and survey surfaced five themes. The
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

    <h2 data-toc-skip>Directions I dropped, and why</h2>
    <div class="dxs">
      <div class="dx rv">
        <svg class="dx-ic" viewBox="0 0 48 48" aria-hidden="true"><g><rect x="16" y="8" width="16" height="32" rx="3"/><line x1="22" y1="34" x2="26" y2="34"/></g><line class="dx-x" x1="8" y1="40" x2="40" y2="8"/></svg>
        <h3>A digital-first campaign</h3>
        <p><b>Why not:</b> core visitors are mostly older, non-English-speaking and prefer print, and 78% of respondents backed bus-stop and poster outreach.</p>
        <p class="dx-in"><b>Instead:</b> go physical, with QR codes as the bridge online.</p>
      </div>
      <div class="dx rv">
        <svg class="dx-ic" viewBox="0 0 48 48" aria-hidden="true"><g><circle cx="24" cy="16" r="6"/><path d="M13 38c1-7 5-11 11-11s10 4 11 11"/></g><line class="dx-x" x1="8" y1="40" x2="40" y2="8"/></svg>
        <h3>Designing for the “Avoider” first</h3>
        <p><b>Why not:</b> moving people who stay away out of stigma takes long-term change, beyond one outreach cycle.</p>
        <p class="dx-in"><b>Instead:</b> design for the Seeker, and address stigma through tone.</p>
      </div>
      <div class="dx rv">
        <svg class="dx-ic" viewBox="0 0 48 48" aria-hidden="true"><g><path d="M30 10a7 7 0 0 0-8 9L11 30l5 5 11-11a7 7 0 0 0 9-8l-4 4-4-1-1-4z"/></g><line class="dx-x" x1="8" y1="40" x2="40" y2="8"/></svg>
        <h3>A logistics-only fix</h3>
        <p><b>Why not:</b> longer hours or translated signs couldn't explain why neighbors used RVFB <em>less</em> than people from farther away.</p>
        <p class="dx-in"><b>Instead:</b> treat it as trust and belonging.</p>
      </div>
      <div class="dx rv">
        <svg class="dx-ic" viewBox="0 0 48 48" aria-hidden="true"><g><rect x="13" y="10" width="22" height="28" rx="3"/><rect x="19" y="7" width="10" height="6" rx="2"/><line x1="18" y1="21" x2="30" y2="21"/><line x1="18" y1="27" x2="27" y2="27"/></g><line class="dx-x" x1="8" y1="40" x2="40" y2="8"/></svg>
        <h3>Surveying before visiting</h3>
        <p><b>Why not:</b> a survey can't give the context 90 minutes on site can.</p>
        <p class="dx-in"><b>Instead:</b> visit first, so what we saw shaped better, less leading questions.</p>
      </div>
    </div>

    <h2 data-toc="Final Designs">The outreach system</h2>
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

    <h2 data-toc-skip>Before and after</h2>
    <p>What a first-time visitor saw on the way in, against what our system puts in front of them.</p>
    <div class="ba rv">
      <div class="ba-col"><span class="ba-tag before">Before</span>
        <a class="shot tall" href="img/rvfb/before-busstop.webp" data-zoom><img src="img/rvfb/before-busstop.webp" alt="View of the RVFB building from the nearby bus stop" loading="lazy"></a>
        <p class="ba-cap">The view from the nearest bus stop: a grey building, a small logo, <b>nothing telling a
          newcomer they're welcome</b> or how to get in.</p></div>
      <div class="ba-col"><span class="ba-tag after">After</span>
        <a class="shot tall" href="img/rvfb-d-banner.jpg" data-zoom><img src="img/rvfb-d-banner.jpg" alt="Redesigned pole banner with hours, address and QR code" loading="lazy"></a>
        <p class="ba-cap">A pole banner on the same approach: big hours and days, the address, and <b>a QR code
          to multilingual information</b>.</p></div>
      <div class="ba-col"><span class="ba-tag before">Before</span>
        <a class="shot tall" href="img/rvfb/before-hours.webp" data-zoom><img src="img/rvfb/before-hours.webp" alt="Handwritten English-only whiteboard with today's hours" loading="lazy"></a>
        <p class="ba-cap">Today's hours, handwritten in English only on a board inside the entrance.</p></div>
      <div class="ba-col"><span class="ba-tag after">After</span>
        <a class="shot tall" href="img/rvfb-d-flyer.jpg" data-zoom><img src="img/rvfb-d-flyer.jpg" alt="Outreach flyer with hours, days and QR code" loading="lazy"></a>
        <p class="ba-cap">The same information on a flyer that travels to libraries and schools, with a QR
          code for other languages.</p></div>
    </div>

    <h2 data-toc-skip>Tested with the community and RVFB</h2>
    <p class="gist"><span>In short</span>Residents responded to dignity over need, and to materials in their own languages and faces.</p>
    <div class="impact rv">
      <div class="imp"><span class="imp-k">Community feedback sessions</span><b>Does it lower the barrier?</b>
        <span>Structured 30–45 minute sessions testing each concept against stigma, visibility, wayfinding
          and language. The feedback decided which concepts we refined for the final set.</span></div>
      <div class="imp"><span class="imp-k">Stakeholder review</span><b>Will RVFB use it?</b>
        <span>We presented the final mockups to RVFB's marketing team and senior leadership, who took the
          work forward into their outreach planning.</span></div>
    </div>

    <h2 data-toc="Impact">Impact</h2>
    <p>The work didn't stop at the showcase. RVFB's leadership took the designs forward into real
      planning:</p>
    <div class="impact rv">
      <div class="imp"><span class="imp-k">Adopted &amp; in motion</span><b>Shaping RVFB's next outreach</b>
        <span>RVFB is <b>using our work as the roadmap</b> for its future outreach strategy. After our final
          presentation, its leaders reached out to <b>King County Metro</b> for pricing on bus shelter and transit
          ads, and are exploring city approval for banner holders on Rainier Avenue light posts.</span></div>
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

    <h2 data-toc-skip>The project film</h2>
    <p>Our capstone film (2:54, with sound), from the first site visit to the final outreach materials.</p>
    <div class="film rv">
      <video controls playsinline preload="metadata" poster="img/rvfb-film-poster.jpg" src="media/rvfb-film.mp4">
        Your browser can't play this video.</video>
    </div>

    <h2 data-toc="My Role">What I owned</h2>
    <div class="rc-top rv"><span><b>Design lead</b> · the whole project</span><span><b>Project manager</b> · Phase 3, research to real designs</span></div>
    <div class="rcs">
      <div class="rc rv"><span class="rc-k">Design leadership</span><h3>Led the outreach system from concept to printed pieces</h3>
        <ul><li>Set the visual direction for bus, transit, banner, flyer, tote and stickers</li><li>Tested every piece: <em>legible</em>, <em>realistic</em> to produce, tied to a real barrier</li><li>Brought concepts to community sessions and RVFB leadership</li></ul></div>
      <div class="rc rv"><span class="rc-k">Research</span><h3>Grounded the work in what we observed</h3>
        <ul><li>Field study walkthrough and photo documentation</li><li>Contributed to the cultural synthesis behind our segments</li><li>Ran an in-depth interview; reviewed the translated surveys</li></ul></div>
      <div class="rc rv"><span class="rc-k">Recruitment</span><h3>Got the right people into the study</h3>
        <ul><li>Designed the survey recruitment flyer</li><li>Kept 50+ partner organizations engaged: responses rose from 12 to 21 in a week</li><li>Moved interview scheduling to Calendly and confirmed every session</li></ul></div>
      <div class="rc rv"><span class="rc-k">Leadership</span><h3>Kept a four-person team shipping</h3>
        <ul><li>Clear owners and deadlines every week; sponsor kept updated</li><li>Planned around my own travel so nothing stalled</li><li>Re-planned sessions after a no-show, two weeks before the showcase</li></ul></div>
    </div>

    <h2 data-toc="Reflection">What I'd do differently</h2>
    <p class="gist"><span>In short</span>Next time I'd design with the community earlier, not just for it.</p>
    <ol class="lessons">
      <li><b>Recruit the people we were designing for.</b> Our survey skewed toward 18–24 year olds, and we
        never interviewed RVFB's core visitors: older adults who don't speak English. I'd recruit on site,
        with interpreters.</li>
      <li><b>Have native speakers check every translation.</b> Our six-language surveys were translated with
        AI. I reviewed them, but I'd have native speakers check each version and pilot it before launch.</li>
      <li><b>Bring RVFB and community partners in before designs are set.</b> I'd share early sketches, and
        treat faith groups and childcare providers as research partners, not just places to post flyers.</li>
      <li><b>Plan for what RVFB can produce and measure.</b> Multilingual materials at scale take capacity RVFB
        doesn't have yet. I'd plan translation and printing with them from day one, and track first visits.</li>
      <li><b>Set expectations earlier as PM.</b> When replies were slow, recruitment slipped. I'd set owners
        and deadlines on day one and ask for help sooner.</li>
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
    <div class="cs-cover">
      <div class="phone-trio" aria-hidden="true">
        <img src="img/loko/profile.webp" alt="" loading="eager">
        <img src="img/loko/home.webp" alt="" loading="eager">
        <img src="img/loko/collabs.webp" alt="" loading="eager">
      </div>
    </div>
    <div class="cs-intro">
      <div class="cs-title">
        <span class="label">Service design · HCDE 418 · Course project</span>
        <h1>Helping busy local businesses find the right partner, fast</h1>
      </div>
      <div class="cs-meta">
        <p class="lede">Small business owners want to collaborate, but they're too stretched to go looking
          for partners. My team worked through field research, interviews and co-design, and
          I proposed the idea at the center of our service: matching businesses the way you'd swipe through
          a deck of cards.</p>
        <div class="facts">
          <div class="fact"><span class="label">My role</span><b class="fact-list"><span>Project Lead</span><span>Product Designer</span><span>UX Researcher</span></b></div>
          <div class="fact"><span class="label">Skills</span><b class="fact-list"><span>UX/UI Design</span><span>User Research</span><span>Co-design</span><span>Figma Prototyping</span></b></div>
          <div class="fact"><span class="label">Team</span><b class="fact-list"><span>Wenyi Tsai</span><span>Yan Zhu</span><span>Katherine Kang</span><span>Kaitlyn Liu</span><span>Theo Tzankov</span></b></div>
          <div class="fact"><span class="label">Timeline</span><b class="fact-list"><span>Mar–Jun 2026</span></b></div>
        </div>
      </div>
    </div>
  </div>
</div>

<div class="narrow cs-body">
  <section style="padding-top:44px">

    <h2 data-toc="Overview">At a glance</h2>
    <div class="tldr rv">
      <p><b>The need.</b> Getting a small business off the ground is slow and lonely. Owners want to team
        up with neighbors for pop-ups, events and shared customers, but there's no structured way to find
        out who's a good fit, and no time to go looking.</p>
      <p><b>My part.</b> Helping shape the project plan and research questions, a field study, two owner
        interviews and both co-design sessions. I proposed the swipe-based matching concept and designed
        the core screens and visual style.</p>
      <p><b>What we designed.</b> Loko, a service that helps local businesses discover compatible partners,
        start a conversation and plan collaborations together, delivered as a mobile app prototype and a
        narrative video.</p>
      <p><b>Where it landed.</b> A course concept, presented to 15+ classmates, professors and industry
        guests at our final showcase. Feedback praised the idea and the craft, and pushed us to make the
        matching smarter and give owners a reason to keep coming back.</p>
    </div>

    <h2 data-toc="The Challenge">The Challenge: owners want partners, not another chore</h2>
    <p class="gist"><span>In short</span>Owners already wanted to collaborate. What was missing was an easy way to find the right people.</p>
    <p>Our course brief was broad: help small, local businesses build stronger connections with their
      communities. Around Seattle's U-District, the cafés and shops we looked at already had what community
      needs: welcoming spaces, people who stayed, and owners who wanted to work with other local brands.</p>
    <p>What they didn't have was time. Owners run the business in the gaps of a shift, and finding, vetting and reaching out to partners is one more job that never gets done. The wish to
      collaborate was already there. What was missing was an easy way to find the right people.</p>
    <blockquote class="hmw"><p>How might we help local businesses build stronger community engagement
      through events, collaborations and social connection?</p></blockquote>

    <h2 data-toc="Research">How we researched it</h2>
    <p>We used four methods, each one building on what the last had shown us.</p>

    <h3>1 · Field studies at four U-District spots</h3>
    <p>We split up to observe four businesses, looking at how people use the space, how staff and customers
      interact, and any sign of events or partnerships. I spent an hour at Mee Sum.</p>
    <div class="lk-spots rv"><span class="on">Mee Sum <i>mine</i></span><span>Bulldog News</span><span>Cafe Allegro</span><span>Leon Coffee House</span></div>
    <div class="lk-obs rv">
      <div class="lk-obs-col yes"><span class="lk-k">Ready for community</span>
        <ul><li>Students stayed and studied for close to an hour</li><li>Board games and a shelf of comics</li>
          <li>Warm lighting and enough quiet to talk</li></ul></div>
      <div class="lk-obs-col no"><span class="lk-k">But no way to make it happen</span>
        <ul><li>No flyers on the walls</li><li>The cashier sweeping between orders</li>
          <li>Seemingly the only staff member fluent in English</li></ul></div>
      <p class="lk-obs-q">My field note: <b>“would be a good space for social events.”</b> The people running it had no time or channel to make it happen.</p>
    </div>

    <h3>2 · Interviews</h3>
    <p>I wrote our interview guide from what the field studies raised, then interviewed two owners, with
      teammates taking notes and asking follow-ups. Teammates interviewed George Coffee &amp; Pastries and a
      café customer, and we added secondary research on Seattle cafés such as Offline Coffee and Yoka Tea.</p>
    <div class="lk-ppl">
      <div class="lk-p rv"><span class="lk-k">Café co-owner · Grean Matcha</span>
        <p class="lk-p-sub">Grew the café out of a pop-up</p>
        <blockquote><p>Time and capacity are probably the biggest challenges. Running the day-to-day business
          already takes a lot of energy.</p></blockquote>
        <div class="lk-tags"><i>Time</i><i>Capacity</i></div>
        <p class="lk-p-want"><b>Wants:</b> “stronger connections with local organizations or student groups.”</p></div>
      <div class="lk-p rv"><span class="lk-k">HCDE PhD graduate · opening a café</span>
        <p class="lk-p-sub">Three years in; weekly pay-it-forward pop-ups in a church space</p>
        <blockquote><p>Everything is in one place.</p></blockquote>
        <div class="lk-tags"><i>Time</i><i>Money</i><i>Permits</i></div>
        <p class="lk-p-want"><b>Hard part:</b> other owners were too busy to ask for advice, and getting a community onto one more platform is hard.</p></div>
    </div>

    <h3>3 · Co-design, piloted first</h3>
    <p>I designed our co-design protocol: the activities, session structure and who to invite. We piloted
      it in class first, and it broke in three places:</p>
    <div class="lk-pilot rv">
      <div><span class="lk-n">1</span><b>Grouping was unclear</b><span>Participants weren't sure how to group their sticky notes.</span></div>
      <div><span class="lk-n">2</span><b>Jargon got in the way</b><span>Our design language confused people.</span></div>
      <div><span class="lk-n">3</span><b>Role-play fell flat</b><span>People couldn't act out a job they'd never done.</span></div>
      <p class="lk-pilot-fix"><b>So I</b> simplified the language and reworked the activities, then facilitated
        two real sessions: a student organization (RSO) group, and Grean Matcha's co-owner and manager with a customer.</p>
    </div>
    <p>Mixing owners, staff, customers and students was deliberate. Loko had to work for everyone on both
      sides of a collaboration, and those sessions gave us the sharpest findings of the project:</p>
    <div class="media-row rv">
      <figure class="shot-fig"><a class="shot tall" href="img/loko/cd-0.webp" data-zoom><img src="img/loko/cd-0.webp" alt="Participants gathered around a table writing and sorting sticky notes during a co-design session" loading="lazy"></a>
        <figcaption><b>A session in progress</b> · participants writing and sorting ideas together.</figcaption></figure>
      <div class="media-text">
    <ul class="keys">
      <li><b>Profit comes first.</b> A collaboration has to be a win-win. One example was a fundraiser where
        the café gave a student club a share of drink sales.</li>
      <li><b>Not with competitors.</b> The owner wouldn't partner with another matcha shop, so “similar” isn't
        always “compatible.”</li>
      <li><b>Track record matters.</b> Owners judge a potential partner by their history and past
        turnout.</li>
      <li><b>Downloads are a barrier.</b> <em>“If I had to download an app to use it, it's
        inconvenient… maybe a directory or a website.”</em></li>
    </ul>
      </div>
    </div>
    <div class="shots two cd-notes">
      <figure class="shot-fig rv"><a class="shot" href="img/loko/cd-3.webp" data-zoom><img src="img/loko/cd-3.webp" alt="Sticky notes listing what makes a good partner: past collaborations, alignment with the business, whether they can draw an audience, a win-win, average turnout per pop-up" loading="lazy"></a>
        <figcaption><b>What makes a good partner</b> · past collaborations, alignment, whether they can draw
          an audience, and a win-win.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot" href="img/loko/cd-1.webp" data-zoom><img src="img/loko/cd-1.webp" alt="Sticky notes from the student organization session grouped under customer incentives, club and business incentives, marketing, and constraints" loading="lazy"></a>
        <figcaption><b>The student club's view</b> · incentives for members and businesses, marketing
          channels, and constraints like campus policies.</figcaption></figure>
    </div>
    <div class="media-row rv cd-flip">
      <div class="media-text">
        <p>We also asked participants to think as customers. Their notes were clear about what gets them to
          an event: learning something new, <em>“a brand I already know about,”</em> and going with
          friends.</p>
      </div>
      <figure class="shot-fig"><a class="shot" href="img/loko/cd-4.webp" data-zoom><img src="img/loko/cd-4.webp" alt="Customer sticky notes grouped under Learning, Familiarity and Friends" loading="lazy"></a>
        <figcaption><b>Why customers show up</b> · learning, familiarity, friends.</figcaption></figure>
    </div>
    <p class="cap-note">Click any photo to read the notes up close.</p>

    <h3>4 · Synthesis</h3>
    <p>Together, we sorted 387 notes into an affinity diagram, then distilled six findings and five design
      recommendations.</p>
    <div class="shots two">
      <figure class="shot-fig rv"><a class="shot tall" href="img/loko/affinity.webp" data-zoom><img src="img/loko/affinity.webp" alt="Affinity diagram of research notes grouped into themes" loading="lazy"></a>
        <figcaption><b>Affinity diagram</b> · 387 notes from field studies and interviews.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot tall" href="img/loko/findings.webp" data-zoom><img src="img/loko/findings.webp" alt="Findings board: six categories of research findings from the FigJam file" loading="lazy"></a>
        <figcaption><b>Findings by category</b> · the six clusters we pulled from the affinity diagram.
          Click either to enlarge.</figcaption></figure>
    </div>
    <div class="lk-fr rv">
      <div class="lk-fr-col"><span class="lk-k">6 findings</span>
        <div class="lk-fr-i"><b>Collaboration is common</b><span>Businesses already partner for pop-ups and events.</span></div>
        <div class="lk-fr-i"><b>Owners want to offer more</b><span>Taste testings, workshops and run clubs.</span></div>
        <div class="lk-fr-i"><b>Low-effort channels work</b><span>Social media lets customers follow a business.</span></div>
        <div class="lk-fr-i"><b>Customers come to stay</b><span>To study, socialize and spend long stretches.</span></div>
        <div class="lk-fr-i"><b>Some cafés add entertainment</b><span>Such as board games and books.</span></div>
        <div class="lk-fr-i"><b>Events have to pay off</b><span>Cost, time and labor can't outweigh the benefit.</span></div>
      </div>
      <span class="lk-fr-arr" aria-hidden="true">&rarr;</span>
      <div class="lk-fr-col"><span class="lk-k">5 recommendations</span>
        <div class="lk-fr-i hi core"><b>Help businesses find each other</b><span>for pop-ups, cross-promotions and shared events</span><em>Became Loko's core</em></div>
        <div class="lk-fr-i"><b>Support promotion</b><span>with marketing tools built for collaboration</span></div>
        <div class="lk-fr-i hi ev"><b>Make events easy</b><span>to plan, schedule and promote</span><em>Shaped our event tools</em></div>
        <div class="lk-fr-i"><b>Build relationships</b><span>between customers and businesses</span></div>
        <div class="lk-fr-i"><b>Design for long stays</b><span>studying, games and catching up</span></div>
      </div>
    </div>

    <h2 data-toc-skip>Mapping the service</h2>
    <p class="gist"><span>In short</span>Three maps showed where partnering breaks down, who counts as a partner, and the gap we missed in matching.</p>
    <p>We built three maps to see Loko as a service, not just a set of screens. Each taught us something
      different, and one showed us where our thinking was thin.</p>
    <div class="shots wide">
      <figure class="shot-fig rv"><a class="shot" href="img/loko/journey.webp" data-zoom><img src="img/loko/journey.webp" alt="User journey map across five phases with actions, thoughts, emotions, pain points and opportunities" loading="lazy"></a>
        <figcaption><b>Journey map</b> · a café owner looking for a partner, across five phases. Click to
          read it at full size.</figcaption></figure>
    </div>
    <p><b>The journey map</b> showed where the process breaks down: there's no structured way to find a
      partner, outreach goes unanswered, and plans get scattered across messages.</p>
    <div class="shots two">
      <figure class="shot-fig rv"><a class="shot" href="img/loko-ecosystem.jpg" data-zoom><img src="img/loko-ecosystem.jpg" alt="Ecosystem map of relationships around a local café" loading="lazy"></a>
        <figcaption><b>Ecosystem map</b> · who surrounds a local café.</figcaption></figure>
      <figure class="shot-fig rv"><a class="shot" href="img/loko-blueprint.jpg" data-zoom><img src="img/loko-blueprint.jpg" alt="Service blueprint for the collaboration platform" loading="lazy"></a>
        <figcaption><b>Service blueprint</b> · what has to happen behind each screen.</figcaption></figure>
    </div>
    <p><b>The ecosystem map</b> widened who counts as a partner. Student groups, neighboring shops and
      district events all shape a café's community, not just other cafés.</p>
    <p><b>The service blueprint</b> made the backstage visible: notifications, scheduling and the matching
      system that would power discovery. Looking back, it also showed our blind spot. The matching system
      was a single box. We never worked out what data it would need, which is the exact gap our professor
      pointed to at the end.</p>

    <h2 data-toc-skip>The key decision: matching instead of searching</h2>
    <div class="lk-flow rv">
      <div class="lk-flow-row old"><span class="lk-k">Searching today</span>
        <ol><li>Search</li><li>Vet</li><li>Cold message</li><li>Wait, often with no reply</li></ol></div>
      <div class="lk-flow-row new"><span class="lk-k">Matching with Loko</span>
        <ol><li>Swipe</li><li>Mutual yes</li><li>Message</li><li>Plan the event together</li></ol></div>
    </div>
    <div class="pairs">
      <div class="pair rv">
        <div class="pain"><span class="tag-s">What I heard</span>
          <h3>No time to go looking</h3>
          <p>Owners run the business in the gaps of a shift, <em>“when things slow down,”</em> and some juggle
            other jobs. Searching, vetting and cold-messaging partners is one more task they never get
            to.</p></div>
        <div class="fix"><span class="tag-f">What I proposed</span>
          <h3>Bring good matches to them</h3>
          <p>A swipe-based home screen that serves up one relevant business at a time, so finding a partner
            takes a few minutes between orders, and a mutual yes means both sides are already
            interested.</p></div>
      </div>
    </div>
    <p>I didn't want Loko to stop at the match. A swipe only starts a relationship, so I pushed for the
      service to carry it further: direct messages, profiles rich enough to judge a partner, and tools to
      plan and run events together. The goal was never more followers. It was making it easier to find
      support and build something with your neighbors.</p>

    <h3>Why an app, when an owner told us downloads are a barrier?</h3>
    <p>We heard it in co-design: <em>“If I had to download an app to use it, it's inconvenient.”</em> We
      planned both a website and an app, and with one quarter, designed mobile first because swiping,
      replies and the day's plans happen on a phone between orders. The download is the trade-off, the same
      adoption question our TA raised.</p>
    <div class="lk-door rv">
      <div><span class="lk-k">Website</span><b>The front door</b><span>A link an owner can open, nothing to install.</span></div>
      <span class="lk-fr-arr" aria-hidden="true">&rarr;</span>
      <div class="on"><span class="lk-k">App · designed first</span><b>Where collaborations live</b><span>For managing partners and events day to day.</span></div>
    </div>

    <h2 data-toc-skip>From low-fidelity to final</h2>
    <p>Our first wireframes laid out the structure. The final screens show how the concept sharpened.</p>
    <div class="ba rv">
      <div class="ba-col"><span class="ba-tag before">Low-fi</span>
        <a class="shot phone" href="img/loko/lofi-home.webp" data-zoom><img src="img/loko/lofi-home.webp" alt="Low-fidelity home screen: search bar, Match tabs and a stack of grey business cards to swipe, with pass, info and like buttons" loading="lazy"></a>
        <p class="ba-cap">The wireframe: a search bar, Match tabs and a stack of business cards to swipe
          through, with pass, info and like.</p></div>
      <div class="ba-col"><span class="ba-tag after">Final</span>
        <a class="shot phone" href="img/loko/home.webp" data-zoom><img src="img/loko/home.webp" alt="Final home screen: Meet your next collaborator, with a swipeable business card" loading="lazy"></a>
        <p class="ba-cap">Matching became the home screen: <em>Meet your next collaborator</em>, one
          business at a time.</p></div>
      <div class="ba-col"><span class="ba-tag before">Low-fi</span>
        <a class="shot phone" href="img/loko/lofi-explore.webp" data-zoom><img src="img/loko/lofi-explore.webp" alt="Low-fidelity explore screen with a grid of grey placeholder cards" loading="lazy"></a>
        <p class="ba-cap">Explore was a grid of placeholders, with filters planned for business type,
          <b>values</b> and location.</p></div>
      <div class="ba-col"><span class="ba-tag after">Final</span>
        <a class="shot phone" href="img/loko/explore.webp" data-zoom><img src="img/loko/explore.webp" alt="Final explore screen with category chips and business cards" loading="lazy"></a>
        <p class="ba-cap">Category chips and real business cards, filtered by distance, budget and type.
          Values didn't make it in, a loss I come back to below.</p></div>
    </div>
    <p>Our early account notes also listed a calendar of events with current partners. That grew into
      <em>My Collaborations</em> and a full event page, the part of the service that supports a partnership
      after the match.</p>

    <h2 data-toc="Design">The design</h2>
    <p>Every screen answers something owners told us. I designed the core flow, from discovering a partner
      to running an event together, and set a visual direction calm enough for a busy owner to scan in a
      minute: cream and sage, deep olive accents, rounded cards and soft shapes.</p>

    <div class="media-row rv">
      <div class="feat-stage"><div class="pdemo" data-demo="{FEAT_ONBOARD}"></div></div>
      <div class="media-text">
        <h3>Onboarding · sign up and set up</h3>
        <p>A short welcome, then a profile setup: business type, who you want to work with and your
          collaboration goals, the data matching runs on.</p>
        <ul class="keys plain"><li><b>Answers:</b> “similar” isn't always “compatible,” so matching has to
          know what each side is looking for.</li></ul>
      </div>
    </div>

    <div class="media-row rv">
      <div class="feat-stage"><div class="pdemo" data-demo="{FEAT_HOME}"></div></div>
      <div class="media-text">
        <h3>Home · swipe to discover</h3>
        <p>One business at a time, with a photo, what they offer and a quick read on fit. Pass, like or tap
          for more.</p>
        <ul class="keys plain"><li><b>Answers:</b> owners have minutes, not hours, to look for partners.</li></ul>
      </div>
    </div>

    <div class="media-row rv">
      <div class="feat-stage"><div class="pdemo" data-demo="{FEAT_PROFILE}"></div></div>
      <div class="media-text">
        <h3>Business profile · judge the fit</h3>
        <p>Collaboration goals, who they want to work with, how many people they can host, past
          collaborations, social links, and a <em>“You have a lot in common”</em> summary.</p>
        <ul class="keys plain"><li><b>Answers:</b> owners vet partners by history and turnout, and need to know
          what each side brings.</li></ul>
      </div>
    </div>

    <div class="media-row rv">
      <div class="feat-stage"><div class="pdemo" data-demo="{FEAT_EXPLORE}"></div></div>
      <div class="media-text">
        <h3>Explore · browse with intent</h3>
        <p>For owners who already know what they're after: search, category chips, and filters for distance,
          budget and twelve business types.</p>
        <ul class="keys plain"><li><b>Answers:</b> a cost has to make sense, and a partner has to be close enough
          to share customers.</li></ul>
      </div>
    </div>

    <div class="media-row rv">
      <div class="feat-stage"><div class="pdemo" data-demo="{FEAT_INBOX}"></div></div>
      <div class="media-text">
        <h3>Messages and account · keep the conversation going</h3>
        <p>A match only starts the relationship. Messages keep every partner in one inbox, with unread
          threads in bold, and the account page gathers your profile, collaborations, posts and settings.</p>
        <ul class="keys plain"><li><b>Answers:</b> outreach that goes unanswered, and plans that get scattered
          across different apps.</li></ul>
      </div>
    </div>

    <div class="media-row rv">
      <div class="feat-stage"><div class="pdemo" data-demo="{FEAT_EVENTS}"></div></div>
      <div class="media-text">
        <h3>Events · every collaboration, planned together</h3>
        <p><em>My Collaborations</em> lines up each partnership by date, with tabs for current, requested and
          past collaborations. Open one and the event page holds the date, place, reminders, collaborators,
          a shared prep checklist and notes on who brings what.</p>
        <ul class="keys plain"><li><b>Answers:</b> owners juggling several partners need to see what's coming up
          at a glance, and plans scattered across DMs fall through.</li></ul>
      </div>
    </div>

    <h2 data-toc="Prototype">The interactive prototype</h2>
    <p>The product deliverable: a high-fidelity Figma prototype of the core flow, from swiping a match and
      reading their profile to filtering, messaging and planning a pop-up together.</p>
    <div class="proto-stage rv"><div class="pdemo" data-demo="{LOKO_DEMO}"></div></div>
    <p class="cap-note">The prototype playing through its own flow. Screens and hotspots come from the
      Figma file.</p>
    <div class="links rv">
      <a href="https://www.figma.com/proto/LRH1DC8coj2SWRNdShwwEd/Local-Cafe-Prototype?node-id=1-948&amp;t=wNmGHuCRIsE6QLjT-0&amp;scaling=min-zoom&amp;content-scaling=fixed&amp;page-id=0%3A1" target="_blank" rel="noopener"><span class="lk-k">Figma prototype</span>Try the Loko prototype yourself<i>&rarr;</i></a>
    </div>

    <h2 data-toc-skip>The narrative video</h2>
    <p>The screens show how Loko works. The video shows why it matters. Before any design work, we told
      the story of the service: a café owner whose messages go unanswered, a friend who suggests Loko, a
      bakery owner who replies, and the pop-up they run together.</p>
    <div class="film rv">
      <iframe src="https://www.youtube-nocookie.com/embed/eM2sakVMyEQ" title="Loko narrative prototype video" loading="lazy"
        allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe>
    </div>
    <p>Acting it out taught us something the screens wouldn't have. Busy owners can't keep up with social
      media, so Loko couldn't become one more feed. It had to be a focused, business-only space. Our
      professor noted we were the only team to clearly explain what we learned from making the video.</p>

    <h2 data-toc-skip>A collaboration platform, not a marketing tool</h2>
    <p class="gist"><span>In short</span>Exposure was a side effect. The point was helping isolated owners find the right people.</p>
    <p>At the showcase, a visitor asked whether Loko was really a marketing product. Every owner wanted more
      people through the door, and a good collaboration often brings that. But what they kept describing was
      <b>isolation</b>: no one to ask about permits, no way to know who was open to working together, no time
      to find out. Loko is built around that.</p>

    <h2 data-toc-skip>What the feedback told us</h2>
    <p class="gist"><span>In short</span>The concept held up. The intelligence behind the matching was thin.</p>
    <p>We tested the prototype and presented it at our final showcase to 15+ classmates, professors and
      industry guests. The showcase was the end of the quarter, so this feedback became reflection rather
      than another round of changes.</p>
    <div class="lk-land rv">
      <div class="yes"><span class="lk-k">What landed</span><ul><li>Calm, polished, easy to follow</li><li>Useful filters</li><li>The swipe idea</li></ul></div>
      <div class="no"><span class="lk-k">What to improve</span><ul><li>Budget and size filters</li><li>Organized messages</li><li>More structured sign-up prompts</li><li>Swiping confused non-dating-app users</li></ul></div>
      <p class="lk-land-q">The bluntest note: <b>“too bare-boned”</b>, so <b>“take a bigger swing.”</b></p>
    </div>
    <div class="impact rv">
      <div class="imp"><span class="imp-k">Teaching assistant</span><b>Why would owners stay?</b>
        <span>Our TA praised the focus and the polish, then asked the hard question. Our own research found
          technology fatigue, so why would busy owners join yet another platform, and what would bring them
          back after the first match?</span></div>
      <div class="imp"><span class="imp-k">Professor</span><b>The matching is the magic</b>
        <span>He called matching <em>“the magic of your design idea”</em> but felt it was undersold. The
          sign-up collects too little to match on, the filters stay surface-level, and a dating metaphor
          may not be the right one. Tags, keywords and a business's “vibe” could make matching smarter and
          take social pressure off.</span></div>
      <div class="imp"><span class="imp-k">Professor</span><b>Lead with the need</b>
        <span>“Build community” was too vague. The strongest argument for our work was the pain point
          itself: starting a business is slow and hard, with no structured way to find partners.</span></div>
    </div>
    <p>We knew owners vet partners by <b>track record</b>, avoid <b>competitors</b> and worry about
      <b>follow-through</b>. Matching should have been built from those signals.</p>

    <h2 data-toc="Reflection">What I learned</h2>
    <p>Loko was my first time helping guide a project from the first field visit to the final showcase.
      A few lessons I'm taking with me:</p>
    <ol class="lessons">
      <li><b>Test the method, not just the product.</b> Our co-design pilot in class felt like a formality
        until it failed in three ways: unclear grouping, design jargon and a role-play that fell flat. Fixing
        those before the real sessions is why they worked. Now I pilot any activity I'm asking people to do.</li>
      <li><b>Carry the research all the way into the details.</b> We knew owners vet partners by track record,
        avoid competitors and worry about follow-through. But our sign-up and filters didn't reflect that,
        and the feedback caught it: the matching was <em>“the magic”</em> but felt <em>“too bare-boned.”</em>
        A strong concept isn't enough if the research stops shaping decisions halfway through.</li>
      <li><b>Familiar patterns aren't familiar to everyone.</b> Swiping made Loko instantly clear to people
        who'd used dating apps, and confusing to people who hadn't. A metaphor brings its expectations with
        it, so I'd test who a pattern is familiar to before building around it.</li>
      <li><b>Name the trade-offs out loud.</b> Choosing mobile first when an owner had told us downloads were
        a barrier was the right call for a single quarter, but it was a trade-off, not a free choice. Saying
        so plainly made our reasoning easier to defend when the TA asked why owners would join.</li>
      <li><b>Clear roles make a team faster.</b> Early on, our team lost time working out who was doing what.
        Once I started assigning work and scheduling team time ahead of each deliverable, things moved more
        smoothly. I'd set that up from day one next time.</li>
    </ol>

    <h2 data-toc="My Role">What I owned</h2>
    <p>Loko was a team effort across five people. Here's what I contributed.</p>
    <div class="own">
      <div class="own-row rv"><span class="own-k">Leadership</span>
        <div><h3>Set the vision and kept us on track</h3>
        <p>Established the project vision and aligned the team around it, defined deliverables and
          milestones, assigned work based on each person's strengths and availability, and ran our team
          meetings through the quarter.</p></div></div>
      <div class="own-row rv"><span class="own-k">Research</span>
        <div><h3>Planned and ran the research that shaped the concept</h3>
        <p>Set our research objectives and questions, ran the Mee Sum field study, wrote the interview
          guide, interviewed the Grean Matcha co-owner and a graduated HCDE PhD student opening her café, designed the
          co-design protocol, and facilitated both co-design sessions after piloting it in class.</p></div></div>
      <div class="own-row rv"><span class="own-k">Product</span>
        <div><h3>Proposed swipe-based matching, and pushed past it</h3>
        <p>Turned the time-poor owner insight into the swipe concept, and argued for messaging, richer
          profiles and event planning so the service would support relationships after the match.</p></div></div>
      <div class="own-row rv"><span class="own-k">Design</span>
        <div><h3>Visual direction and core screens</h3>
        <p>Set the visual style and typography, and designed the home and swipe, business profile, explore,
          My Collaborations and event screens. I also helped teammates build onboarding and filters.</p></div></div>
      <div class="own-row rv"><span class="own-k">Story</span>
        <div><h3>Wrote the narrative video</h3>
        <p>Wrote most of the script and scenarios. The team produced the final video together.</p></div></div>
    </div>

    <div class="contact rv" style="margin-top:50px">
      <h2>Next case study</h2>
      <p>Ten think-aloud sessions on a dating app, and one missing button that stopped everybody.</p>
      <div class="cbtns">
        <a class="btn" href="work-hinge.html">Hinge usability study →</a>
        <a class="btn ghost" href="index.html#work">All work</a>
      </div>
    </div>
  </section>
</div>"""
loko = loko.replace("{LOKO_DEMO}", html.escape(LOKO_DEMO))
for _k, _v in LOKO_FEATS.items():
    loko = loko.replace("{" + _k + "}", html.escape(_v))


# ═══════════════════════════════════════════════════════════════
# HINGE
# ═══════════════════════════════════════════════════════════════
# (priority, recommendation, usability impact, users affected, out of) — from the Final Report's
# recommendations table, with the two counts that disagreed with the findings corrected to the
# findings' own numbers (Dating Preferences 6/10, locked settings 2/10) and terminology at 5/9.
REC_ROWS = [
    ("High",   "Add a back button during onboarding",        "Cannot recover from errors",          10, 10),
    ("High",   "Warn about settings that lock after setup",  "Unexpected system constraints",        2, 10),
    ("Medium", "Make Dating Preferences easier to find",     "Cannot find core features",            6, 10),
    ("Medium", "Show free vs. premium features up front",    "No visibility of what's included",     7, 10),
    ("Medium", "Centralize Dealbreaker management",          "Scattered options prevent discovery",  5, 10),
    ("Medium", "Add definitions for unclear terms",          "Cannot make informed choices",         5, 9),
    ("Medium", "Reduce pop-up interruptions",                "Breaks the task flow",                 4, 10),
    ("Medium", "Show a swipe-limit counter",                 "No warning before the cutoff",         1, 10),
    ("Low",    "Break onboarding into stages",               "High cognitive load",                  5, 10),
    ("Low",    "Make skip options more visible",             "Low affordance",                       2, 10),
    ("Low",    "Fix account-creation bugs",                  "Blocks task completion",               2, 10),
    ("Low",    "Offer a free trial of premium filters",      "Cannot evaluate before upgrading",     7, 10),
]

def rec_chart():
    rows = ""
    for pri, rec, impact, n, d in REC_ROWS:
        pct = round(n / d * 100)
        rows += f'''<tr>
      <th scope="row"><span class="pri {pri.lower()}">{pri}</span>{rec}</th>
      <td class="bar-cell"><span class="track"><span class="bar" style="--w:{pct}%"></span></span><b>{n}/{d}</b></td>
      <td class="impact">{impact}</td>
    </tr>'''
    return f'''<figure class="rv chart">
  <table class="recs">
    <caption>Ranked by severity first, then by how many participants each issue affected. Two counts follow
      the findings rather than the report's summary table, which listed 7/10 and 3/10. Terminology is out of 9
      because one session didn't cover those questions.</caption>
    <thead><tr><th scope="col">Recommendation</th><th scope="col">Participants</th>
      <th scope="col">Usability impact</th></tr></thead>
    <tbody>{rows}</tbody>
  </table>
</figure>'''


# Task outcomes per participant, from the Final Report's success-criteria grid (p. 27).
# s = success, m = delayed (minor issues), x = delayed (significant issues), f = failed
OUTCOMES = [
    ("Onboarding",                 "mmmmxmsxmm"),
    ("Going back to edit answers", "ffffffffff"),
    ("Dating Preferences",         "msmmmxsmmm"),
    ("Dealbreakers",               "xmmssxmmss"),
]

def results_grid():
    lab = {"s": "Success", "m": "Delayed, minor issues", "x": "Delayed, significant issues", "f": "Failed"}
    head = "".join(f"<th scope='col'>P{i}</th>" for i in range(1, 11))
    body = ""
    for task, row in OUTCOMES:
        cells = "".join(f'<td class="o-{c}" title="{lab[c]}"><span class="sr-only">{lab[c]}</span></td>' for c in row)
        body += f"<tr><th scope='row'>{task}</th>{cells}</tr>"
    key = "".join(f'<span><i class="o-{c}"></i>{lab[c]}</span>' for c in "smxf")
    return f'''<figure class="rv outgrid">
  <div class="og-scroll"><table><thead><tr><th></th>{head}</tr></thead><tbody>{body}</tbody></table></div>
  <figcaption class="og-key">{key}</figcaption>
</figure>'''


hinge = """
<div class="cs-hero">
  <div class="wrap">
    <div class="cs-cover">
      <div class="hinge-cover"><img class="hc-logo" src="img/hinge/hinge-logo.png" alt="Hinge" loading="eager"></div>
    </div>
    <div class="cs-intro">
      <div class="cs-title">
        <span class="label">Usability study · HCDE 417 · Academic project, not affiliated with Hinge</span>
        <h1>Finding where Hinge's first impression breaks down</h1>
      </div>
      <div class="cs-meta">
        <p class="lede">We watched ten young adults set up Hinge for the first time, thinking aloud as they
          went. Onboarding left no room to fix a mistake, the settings that shape your matches were hard to
          find, and the line between free and paid only showed up when people hit it.</p>
        <div class="facts">
          <div class="fact"><span class="label">My role</span><b class="fact-list"><span>UX Researcher</span><span>Moderator</span></b></div>
          <div class="fact"><span class="label">Skills</span><b class="fact-list"><span>User Research</span><span>Usability Testing</span><span>Qualitative Coding</span><span>Research Synthesis</span></b></div>
          <div class="fact"><span class="label">Team</span><b class="fact-list"><span>Wenyi Tsai</span><span>Angel Torres-Puga</span><span>Christian Chung</span><span>Justis Peppin</span><span>Michelle Nguyen</span></b></div>
          <div class="fact"><span class="label">Timeline</span><b class="fact-list"><span>Sep–Dec 2025</span></b></div>
        </div>
      </div>
    </div>
  </div>
</div>

<div class="narrow cs-body">
  <section style="padding-top:44px">

    <h2 data-toc="Overview">At a glance</h2>
    <div class="tldr rv">
      <p><b>The question.</b> Where do new users get stuck, confused or frustrated in their first session
        with Hinge, from creating an account to setting who they want to see?</p>
      <p><b>What we did.</b> Ten moderated, one-on-one think-aloud sessions over Zoom, three tasks each,
        followed by a short interview. We coded every session and built the findings on a shared affinity
        board.</p>
      <p><b>What we found.</b> Three patterns: onboarding is rigid and overwhelming, Dating Preferences and
        Dealbreakers are hard to find and understand, and premium limits aren't communicated until users
        run into them.</p>
      <p><b>What we recommended.</b> Twelve fixes ranked by severity and reach, led by a back button in
        onboarding. These are proposals. We didn't get to test them.</p>
    </div>

    <h2 data-toc="Research Questions">What we wanted to know</h2>
    <p>Hinge's onboarding asks 20+ questions, one per screen, from age and pronouns to religion and
      politics, before you see a single profile. That is a lot to ask of someone who hasn't decided whether
      they like the app yet. Three questions guided the study:</p>
    <div class="rqs">
      <div class="rq rv"><span>RQ1</span><p>What parts of onboarding feel frustrating, unnecessary or
        overwhelming?</p></div>
      <div class="rq rv"><span>RQ2</span><p>Can users find and adjust their Dating Preferences and
        Dealbreakers?</p></div>
      <div class="rq rv"><span>RQ3</span><p>Where do users get stuck or confused while navigating the
        app?</p></div>
    </div>
    <p>We also went in with one hypothesis. While exploring the app before the study, we noticed there was
      no way to go back during onboarding. Rather than just report that, we built a task around it: midway
      through setup, the moderator asks the participant to go back and change an earlier answer. The goal
      wasn't to see whether they could (they can't) but how they'd react and what they'd do next.</p>

    <h2 data-toc="Method">How we ran it</h2>
    <div class="figs rv">
      <div class="fig"><b>10</b><span>participants, ages 18–29: 8 new to Hinge, 2 lapsed 6+ months</span></div>
      <div class="fig"><b>3</b><span>tasks per session, plus a follow-up interview</span></div>
      <div class="fig"><b>30–45</b><span>minutes per session, one-on-one over Zoom</span></div>
      <div class="fig"><b>≤15</b><span>minutes: our target for finishing onboarding</span></div>
    </div>
    <p>Participants shared their phone screens and thought aloud while a moderator guided them and at least
      one teammate took notes. The three tasks mapped to our questions:</p>
    <ol class="tasks">
      <li><b>Create a profile and finish onboarding</b>, answering as if it were real.</li>
      <li><b>Go back and change an earlier answer</b>, prompted partway through.</li>
      <li><b>Find and adjust Dating Preferences and Dealbreakers.</b></li>
    </ol>
    <p>To keep five moderators comparable, we shared one script and one note-taking template. Each task
      was scored on a four-level scale, from <em>Success</em> to <em>Delayed success (minor issues)</em>,
      <em>Delayed success (significant issues)</em> and <em>Failed</em>. We also set a concrete bar for
      onboarding: done in 15 minutes or less. Of the sessions where we recorded a time, one participant
      finished in 12 minutes, and two took 18 and 23.</p>
    <p>As a moderator, I followed the script, kept my prompts neutral (<em>“How does
      that make you feel?” “What are you thinking right now?”</em>) and only stepped in when a participant
      was fully stuck.</p>

    <h2 data-toc-skip>From observations to findings</h2>
    <p>Each session produced a screen recording, a transcript and a page of structured notes. We open-coded
      them for behaviors, usability issues and emotional reactions, then moved every coded note onto a
      shared Miro board.</p>
    <div class="media-row rv">
      <figure class="shot-fig"><a class="shot" href="img/hinge/affinity.webp" data-zoom><img src="img/hinge/affinity.webp" alt="Section of the Miro affinity board: colored sticky notes grouped under onboarding, dating preferences and dealbreaker themes" loading="lazy"></a>
        <figcaption><b>Part of our Miro affinity board</b> · one sticky color per participant.</figcaption></figure>
      <div class="media-text">
        <p>The most useful decision was giving each participant their own sticky color. When we grouped notes
          into themes, a cluster in one color meant one person had a strong opinion. A cluster in many
          colors meant a pattern.</p>
        <p>That's how the missing back button stood out: it came from all ten participants. It's also how
          premium transparency became a finding even though no task asked about it: surprise paywalls kept
          coming up, from seven different people.</p>
      </div>
    </div>
    <p>Grouping by theme gave us three findings, each split into sub-issues backed by evidence from
      multiple participants.</p>

    <h3>Task outcomes across all ten sessions</h3>
    {RESULTS}
    <p>Read across the rows and the study's shape is clear. Almost no one finished onboarding without some
      friction, no one could go back, and Dating Preferences and Dealbreakers split participants.</p>

    <h2 data-toc="Findings">Finding 1: Onboarding is rigid and overwhelming</h2>
    <p>Onboarding produced the most issues, and they compound. Each one alone is minor. Together they make
      the first ten minutes feel like a form you can't get out of.</p>

    <div class="fnd rv">
      <figure class="fnd-shot"><a class="shot phone" href="img/hinge-proto/02.webp" data-zoom><img src="img/hinge-proto/02.webp" alt="Hinge onboarding screen asking for pronouns, with a forward arrow but no back button" loading="lazy"></a></figure>
      <div class="fnd-body">
        <span class="fnd-n">1.2 · Highest priority</span>
        <h3>There is no way back</h3>
        <p class="fnd-stat"><b>10/10</b> participants were frustrated they couldn't return to an earlier
          question.</p>
        <p>Every participant looked for a back button. Some reopened the app hoping one would appear.
          Several knew they could probably fix answers later, and were still annoyed they couldn't fix them
          now.</p>
        <blockquote><p>I accidentally skipped my hometown. And I'm unable to go back. That's kinda annoying.</p>
          <cite>Participant in a session I moderated</cite></blockquote>
        <blockquote><p>If it saves from where it was, I'd probably not go forward with it. I'd probably delete
          the app.</p><cite>Participant</cite></blockquote>
        <p class="fnd-why"><b>Why it matters.</b> Moving forward is effortless and going back is impossible,
          so any mistake feels permanent. That breaks user control and freedom at the moment people are
          deciding whether to trust the app.</p>
        <p class="fnd-rec"><b>Recommendation.</b> Add a back button opposite the forward arrow on every
          onboarding screen.</p>
      </div>
    </div>

    <div class="fnd rv">
      <figure class="fnd-shot"><a class="shot phone" href="img/hinge/relationship.webp" data-zoom><img src="img/hinge/relationship.webp" alt="Hinge onboarding screen: What type of relationship are you looking for, with monogamy and non-monogamy options" loading="lazy"></a></figure>
      <div class="fnd-body">
        <span class="fnd-n">1.5</span>
        <h3>Terms people couldn't define</h3>
        <p class="fnd-stat"><b>5/9</b> participants hit terminology they didn't understand.</p>
        <p>Two didn't know what monogamy and non-monogamy meant. Two couldn't tell “life partner” from
          “long-term relationship.” One skipped the gender identity question because they didn't understand
          it. Nobody found an explanation in the app, because there isn't one.</p>
        <blockquote><p>What's the difference between life partner and long-term relationship? … Is there a
          question mark anywhere that I can click on?</p><cite>Participant</cite></blockquote>
        <p class="fnd-why"><b>Why it matters.</b> These answers decide who you're matched with. Guessing at
          them means the profile may not say what the person meant.</p>
        <p class="fnd-rec"><b>Recommendation.</b> Short, tappable definitions for the terms people
          struggled with.</p>
      </div>
    </div>

    <div class="fnd rv">
      <figure class="fnd-shot"><a class="shot phone" href="img/hinge-proto/03.webp" data-zoom><img src="img/hinge-proto/03.webp" alt="Hinge notifications pop-up with a large Enable notifications button and a faint Not now link" loading="lazy"></a></figure>
      <div class="fnd-body">
        <span class="fnd-n">1.3 · 1.4</span>
        <h3>Pop-ups interrupt, and the way out is hidden</h3>
        <p class="fnd-stat"><b>4/10</b> were annoyed by repeated pop-ups. <b>2</b> wanted to skip
          questions, and only one figured out how.</p>
        <p>Notification requests and Hinge+ upsells appeared mid-setup. Participants dismissed them on
          reflex. On this screen, the “Not now” option is so faint that one participant missed it entirely.</p>
        <blockquote><p>I didn't see an X button, so I just tapped anywhere else, and it seemed to work.</p>
          <cite>Participant</cite></blockquote>
        <blockquote><p>I keep getting pop ups. I'm gonna blow this app up.</p><cite>Participant</cite></blockquote>
        <p class="fnd-rec"><b>Recommendation.</b> Hold prompts until setup is done, and give skip and dismiss
          options real contrast.</p>
      </div>
    </div>
    <p class="fnd-more"><b>Also in this finding:</b> 5/10 found the sheer number of questions overwhelming,
      and 2 hit bugs that blocked them, including one who couldn't create an account until they'd tried
      three emails.</p>

    <h2 data-toc-skip>Finding 2: The controls that shape your matches are hard to find</h2>
    <p>Dating Preferences and Dealbreakers decide who you see. Once participants found them, they could use
      them without trouble. Finding and understanding them was the problem.</p>

    <div class="fnd rv">
      <figure class="fnd-shot"><a class="shot phone" href="img/hinge-proto/04.webp" data-zoom><img src="img/hinge-proto/04.webp" alt="Hinge profile tab with a small sliders icon in the top corner that opens Dating Preferences" loading="lazy"></a></figure>
      <div class="fnd-body">
        <span class="fnd-n">2.1</span>
        <h3>A small icon hides the most important settings</h3>
        <p class="fnd-stat"><b>6/10</b> needed several tries to find Dating Preferences.</p>
        <p>The entry point is an unlabeled sliders icon at the top of the profile tab. People wandered
          through other pages until they stumbled on it, and some weren't sure they'd arrived.</p>
        <blockquote><p>I could find everything else but that. It's kind of like a small icon on the top left.
          You would not think that's that.</p><cite>Participant</cite></blockquote>
        <p class="fnd-rec"><b>Recommendation.</b> A labeled, more prominent entry point, and an icon that
          says what it does.</p>
      </div>
    </div>

    <div class="fnd rv">
      <figure class="fnd-shot"><a class="shot phone" href="img/hinge-proto/05.webp" data-zoom><img src="img/hinge-proto/05.webp" alt="Dating Preferences list where only Age Range shows a Dealbreaker label" loading="lazy"></a></figure>
      <div class="fnd-body">
        <span class="fnd-n">2.2 · 2.3</span>
        <h3>Dealbreakers are scattered, and their purpose goes unread</h3>
        <p class="fnd-stat"><b>5/10</b> couldn't easily find Dealbreaker options. <b>4/10</b> didn't
          understand what a Dealbreaker does.</p>
        <p>Dealbreakers live inside each preference instead of in one place, and only Age Range shows the
          label. One participant assumed it was the only free Dealbreaker and stopped looking. Hinge does
          explain the feature (“this will limit who you see and who sees you”), but four participants never
          noticed the line.</p>
        <blockquote><p>I don't know, that one says Deal Breaker, and nothing else says Deal Breaker, so…</p>
          <cite>Participant</cite></blockquote>
        <p class="fnd-why"><b>Why it matters.</b> A feature being available doesn't mean people can find it
          or know what it does. Their picture of the app didn't match how it's organized.</p>
        <p class="fnd-rec"><b>Recommendation.</b> Manage all Dealbreakers in one place, and make the
          explanation hard to miss.</p>
      </div>
    </div>

    <h2 data-toc-skip>Finding 3: People found the paywall by walking into it</h2>
    <p>This one we didn't set out to study. It surfaced across tasks and interviews: participants accepted
      that Hinge charges for some features, but couldn't tell where the free experience ended.</p>

    <div class="fnd rv">
      <figure class="fnd-shot"><a class="shot phone" href="img/hinge/upsell.webp" data-zoom><img src="img/hinge/upsell.webp" alt="Hinge subscription pop-up: Subscribers go on twice as many dates, with Check it out and Maybe later buttons" loading="lazy"></a></figure>
      <div class="fnd-body">
        <span class="fnd-n">3.1 · 3.2 · 3.3</span>
        <h3>Limits appear only when you hit them</h3>
        <p class="fnd-stat"><b>7/10</b> didn't realize how much was premium until they ran into it.</p>
        <p><b>2</b> found that Dating Intentions, chosen for free during onboarding, couldn't be changed later
          without paying. <b>1</b> discovered the daily swipe limit only by running out.</p>
        <blockquote><p>Nope, that takes Hinge+. Dating intentions, that takes Hinge+. Active today, that takes
          Hinge+. Let me guess.</p><cite>Participant</cite></blockquote>
        <blockquote><p>Oh! It's asking me to pay money. That's a shame.</p><cite>Participant</cite></blockquote>
        <p class="fnd-why"><b>Why it matters.</b> The problem isn't that features cost money. It's that the
          boundary is invisible, so each limit feels like a surprise rather than a choice, and that wears
          down trust.</p>
        <p class="fnd-rec"><b>Recommendation.</b> Mark which choices lock after setup, label premium features
          up front, and show remaining swipes.</p>
      </div>
    </div>

    <h2 data-toc="Prioritization">How we prioritized</h2>
    <p>We ranked each fix by how severe the issue was (does it block a core task, does it break a basic
      usability principle) and how many participants it affected. Severity came first: a settings lock that
      surprised two people ranks above a pop-up that annoyed four, because the lock takes away a choice
      people thought they'd already made.</p>
    {REC_CHART}

    <h2 data-toc-skip>The issues, step by step</h2>
    <p>A walkthrough on the screens participants saw, with each issue and its evidence called out.</p>
    <div class="proto-stage rv"><div class="pdemo" data-demo="{HINGE_DEMO}"></div></div>

    <h2 data-toc="Limits">What this study can and can't tell us</h2>
    <p>Ten think-aloud sessions are good at showing where and why people struggle. They can't show how
      often it happens across Hinge's users, or what people do afterwards. A few things to keep in mind:</p>
    <ul class="keys">
      <li><b>Stated intent isn't behavior.</b> “I'd probably delete the app” tells us how frustrating the
        moment was, not that the person would actually leave.</li>
      <li><b>Our sample was close to us.</b> Participants came through our own networks, and some started
        out skeptical of dating apps. Both can shape what people say.</li>
      <li><b>Five moderators, slightly different sessions.</b> Not everyone asked the same follow-ups, and
        some participants did onboarding steps others skipped. That's why terminology is out of 9.</li>
      <li><b>Missing timestamps.</b> Only some sessions were timed, so we can't report a reliable average
        time to complete onboarding.</li>
      <li><b>Familiarity helped.</b> One lapsed user moved noticeably faster thanks to prior experience.</li>
    </ul>
    <p>What the study does establish is that these problems are real and repeatable: the back button
      affected everyone, and the other findings came from several people independently. What it can't say
      is whether our fixes work. That needs another round of testing.</p>

    <h2 data-toc="Reflection">What I'd do differently</h2>
    <ol class="lessons">
      <li><b>Pilot the protocol and align moderators first.</b> Small differences between five moderators
        left gaps we couldn't fill afterwards. One practice run together would have caught most of them.</li>
      <li><b>Timestamp every session.</b> We set a 15-minute target and then couldn't measure it for most
        participants. A defined metric needs a plan for collecting it.</li>
      <li><b>Stay closer to raw transcripts.</b> Cleaned-up transcripts are easier to read but drift from
        what people actually said. For this case study I went back to the original recordings for every
        quote.</li>
      <li><b>Test the fixes.</b> The natural next step is a second round with a prototype that adds a back
        button and a single Dealbreaker screen, to see whether the friction actually goes away.</li>
    </ol>

    <div class="contact rv" style="margin-top:50px">
      <h2>Next case study</h2>
      <p>Two quarters of community research for a Seattle food bank, and the award that came with it.</p>
      <div class="cbtns">
        <a class="btn" href="work-rvfb.html">Rainier Valley Food Bank →</a>
        <a class="btn ghost" href="index.html#work">All work</a>
      </div>
    </div>
  </section>
</div>"""
hinge = (hinge.replace("{REC_CHART}", rec_chart()).replace("{RESULTS}", results_grid())
              .replace("{HINGE_DEMO}", html.escape(HINGE_DEMO)))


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

      <div class="tl-item rv"><span class="label">Sep 2024 — Jun 2026 · Society of Asian Scientists and Engineers at UW</span>
        <h3>Creative Director &amp; Marketing</h3>
        <p>Student-led engineering club at UW. Built the
          chapter's visual presence and ran marketing across events and social — the longest-running
          design practice on this page, and where most of my instinct for brand and community
          came from.</p></div>

      <div class="tl-item rv"><span class="label">2024 — 2025 · Service Design at UW</span>
        <h3>Product Design &amp; Project Lead</h3>
        <p>Loko — a collaboration platform for independent local businesses. Led the product
          design and the team, ran café field studies and co-design sessions, and owned the
          profile-depth findings that came out of user testing.
          <a href="work-loko.html">Read the case study →</a></p></div>

      <div class="tl-item rv"><span class="label">Sep 2025 — Dec 2025 · Usability Study at UW</span>
        <h3>UX Experience &amp; UX Researcher</h3>
        <p>Hinge usability study. Moderated and took notes across think-aloud sessions with ten
          participants, then open-coded and affinity-mapped the results into three findings and a
          ranked set of recommendations. <a href="work-hinge.html">Read the case study →</a></p></div>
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
      ends up in <a href="playground.html">Play</a>.</p>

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
         "How research and co-design led to swipe-based matching to help busy local businesses find collaborators.", loko)
    page("work-hinge.html", "Hinge Usability Study — Wenyi Tsai",
         "A ten-person think-aloud study of where Hinge's first-run experience breaks down, and what we'd fix first.", hinge)
    page("playground.html", "Play — Wenyi Tsai",
         "Posters, photography, motion and everything that isn't a case study.", playground + REACH)
    print("Done.")
