"""Builds the Meredith K. Read static site into dist/.
SITE_URL (env) sets canonical/og tags; use siteUrl from The Website Company status endpoint."""
import os, shutil, html

SITE_ID = "f9a0e3d190f3c7d8ccfc80a00895c9e9"
SITE_URL = os.environ.get("SITE_URL", "https://meredithkread.com").rstrip("/")
U = os.environ.get("MEDIA_BASE", "https://meredithkread.com/wp-content/uploads/")
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "site")

IMG = {
    "logo": U + "2025/11/mkr-logo-s.png",
    "icon": U + "2022/08/cropped-meredith-k-read-site-icon-270x270.png",
    "home": U + "2025/11/meredith-k-read-home.jpg",
    "speaking_t": U + "2025/11/mkr-speaking-t.png",
    "speaking": U + "2025/11/meredith-speaking.jpg",
    "family": U + "2025/11/meredith-family.jpg",
    "contact": U + "2025/11/meredith-contact.jpg",
    "dev_hero": U + "2022/07/blog-meredith.jpg",
    "dwell": U + "2025/11/dwell-2025.jpg",
    "dwell_logo": U + "2024/02/dwell-gathering-logo.png",
    "quiet": U + "2022/02/quiet-time-1024x768.jpg",
    "worship": U + "2022/09/Worship-1024x683.jpg",
    "hope_ridge": U + "2022/09/Hope-Ridge-Co-Fonders-pic-1024x768.jpg",
    "coffee": U + "2021/05/coffee.webp",
}

DEVOTIONS = [
    ("Advent Expectations", "December 2026", "2026/12/03/advent-expectations/", "2026/12/philipp-dusel-2F-m1FvoJT4-unsplash-1024x683.jpg"),
    ("God’s Zeal – #124", "December 2024", "2024/12/29/gods-zeal-124/", "2024/12/Fire-Blog-124-768x1024.jpg"),
    ("What Kind of Eyes – #123", "June 2024", "2024/06/25/what-kind-of-eyes-123/", "2024/06/IMG_6520-1024x771.jpg"),
    ("A Way Out – #122", "November 2023", "2023/11/04/a-way-out-122/", "2023/11/A-way-out-1024x683.jpg"),
    ("What’s Saving My Life Right Now – #121", "October 2023", "2023/10/25/whats-saving-my-life-right-now-121/", "2023/10/Whats-saving-my-life-1024x757.jpg"),
    ("What’s Next? – #120", "September 2023", "2023/09/22/whats-next-120/", "2023/09/Whats-next-blog-768x1024.jpg"),
    ("Stop and Breathe – #119", "June 2023", "2023/06/09/stop-and-breathe-119/", "2023/06/Stop-and-breathe-1024x768.jpg"),
    ("Jenny’s Story", "June 2023", "2023/06/01/jennys-story/", "2023/05/Jenny-Foltz-1-1024x798.jpg"),
    ("God’s Space – #117", "May 2023", "2023/05/18/gods-space-117/", "2023/05/Gods-Space-1024x768.jpg"),
    ("Wrestling – #116", "May 2023", "2023/05/04/wrestling-116/", "2023/05/wrestle-2-1024x683.jpg"),
    ("Perfection or Persistence? – #115", "April 2023", "2023/04/20/perfection-or-persistence-115/", "2023/04/Persistence-1024x768.jpg"),
]
DEV_BASE = "https://meredithkread.com/"

TESTIMONIALS = [
    ("Meredith has a way of connecting Scripture to everyday life that brings me to a deeper love for Jesus and my need for Him...She gives very practical and tangible examples which I crave so much. Frequently, I will glance around the room and many women have tears running down their faces, myself included! If you have the opportunity to hear Meredith speak, I highly encourage you to do it! You will leave encouraged and more in love with Jesus than you were before!", "Mary M.", True),
    ("I love Meredith’s heart and excitement for Jesus!", "Dwell Participant", False),
    ("Meredith spoke to the Women's Group at our church on \"Caring for your Soul\". We were strengthened and encouraged by her biblical emphasis on who we are \"in Christ\". She loves the Lord and His Word. I have...been blessed and challenged by her...She is a wonderful communicator, connects so well with others, has a great sense of humor, and is also transparent about her weaknesses and failures.", "Barb S.", False),
    ("Meredith's deep love for Jesus and His Word shine brightly as she shares stories from the Bible intermingled with her experiences as a wife, mom, and friend. Meredith is truly a gifted speaker. Listeners walk away knowing who they are in Christ and renewed to passionately walk daily with Jesus.", "Cathy B.", False),
    ("Meredith came to a ladies night at our church to bring words of encouragement to a diverse age group of women. She did a wonderful job of engaging everyone, encouraging everyone, and most importantly letting the Holy Spirit speak through her to the heart of each lady who attended. I think everyone left that evening with a renewed spirit and energy!", "Joy S.", False),
    ("Meredith has an unapologetic fervor for the Lord. She makes me want to know the Lord like her and cultivate that same kind of outlook on His goodness and grace in my life. Her love for the Lord is contagious and He is using that in ways we will never know earthside. Thank you, Meredith, for being obedient to His call.", "Dwell Participant", "full"),
]

NAV = [("index.html", "Home"), ("about.html", "About"), ("devotions.html", "Devotions"), ("contact.html", "Contact")]
FB = "https://www.facebook.com/meredith.read.73"
IG = "https://www.instagram.com/meredithkread"
EMAIL = "meredith.k.read@gmail.com"

ICON_CAL = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/></svg>'
ICON_MIC = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5"/></svg>'


def page(slug, title, desc, body, dark_header=True, og_image=None):
    url = SITE_URL + "/" + ("" if slug == "index.html" else slug)
    og_image = og_image or IMG["home"]
    cur = ' aria-current="page"'
    nav = "".join(
        f'<a href="{h}"{cur if h == slug else ""}>{t}</a>' for h, t in NAV
    )
    header_cls = "site-header on-dark" if dark_header else "site-header solid"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Meredith K. Read">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#3e3c3a">
<link rel="icon" href="{IMG['icon']}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=DM+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="bar" role="region" aria-label="Announcement">Dwell Gathering 2027 · Saturday, March 6 · Early bird tickets $75 through December 31. <a href="dwell-gathering.html">Event details →</a><button type="button" aria-label="Dismiss announcement">×</button></div>
<div class="welcome" aria-live="polite"></div>
<header class="{header_cls}">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Meredith K. Read home"><img src="{IMG['logo']}" alt="MKR — Meredith K. Read" width="120" height="46"></a>
    <nav class="nav-inline" aria-label="Main">{nav}<a class="btn btn-primary" href="dwell-gathering.html">Dwell Gathering</a></nav>
    <button class="menu-btn" type="button" data-menu-open aria-controls="menu">Menu</button>
  </div>
</header>
<div class="menu" id="menu" role="dialog" aria-label="Menu">
  <button class="close" type="button" data-menu-close>Close</button>
  {''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)}<a href="dwell-gathering.html">Dwell Gathering</a>
  <div class="socials"><a href="{FB}" rel="noopener">Facebook</a><a href="{IG}" rel="noopener">Instagram</a><a href="mailto:{EMAIL}">Email</a></div>
</div>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="grid">
      <div>
        <img src="{IMG['logo']}" alt="Meredith K. Read" width="136" height="52">
        <p>Christian women’s conference speaker, founder of Meredith K. Read Ministries, and host of Dwell Gathering.</p>
      </div>
      <div><h4>Explore</h4><ul><li><a href="about.html">About Meredith</a></li><li><a href="devotions.html">Devotions</a></li><li><a href="dwell-gathering.html">Dwell Gathering</a></li></ul></div>
      <div><h4>Book Meredith</h4><ul><li><a href="contact.html">Speaking request</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
      <div><h4>Follow</h4><ul><li><a href="{FB}" rel="noopener">Facebook</a></li><li><a href="{IG}" rel="noopener">Instagram</a></li></ul></div>
    </div>
    <div class="base"><span>© 2026 Meredith K. Read. All rights reserved.</span><span>“For the LORD is your life.” — Deuteronomy 30:20</span></div>
  </div>
</footer>
<script src="site.js"></script>
<script src="https://thewebsitecompany.com/t/{SITE_ID}"></script>
</body>
</html>
"""


def quotes_html(items):
    out = []
    for q, who, wide in items:
        cls = " full" if wide == "full" else (" wide" if wide else "")
        out.append(f'<figure class="quote{cls}"><p>{html.escape(q)}</p><footer>{html.escape(who)}</footer></figure>')
    return "".join(out)


def dev_cards(items):
    return "".join(
        f'<a class="dev" href="{DEV_BASE}{p}"><img src="{U}{img}" alt="" loading="lazy"><div><small>{d}</small><h3>{html.escape(t)}</h3></div></a>'
        for t, d, p, img in items
    )


INDEX = f"""
<section class="hero" style="background-image:url('{IMG['home']}')">
  <div class="wrap">
    <p class="eyebrow">Christian women’s conference speaker</p>
    <h1>Jesus stole my heart. Now I’d love to share that passion with you.</h1>
    <p class="lead">Through relatable stories and authentic insight, Meredith brings Biblical truth to life, helping women connect Scripture to their everyday experiences.</p>
    <div class="hero-cards">
      <a class="hero-card" href="contact.html"><span class="ic">{ICON_MIC}</span><div><strong>Book Meredith for your event</strong><span>Conferences, retreats &amp; women’s groups</span></div></a>
      <a class="hero-card" href="dwell-gathering.html"><span class="ic">{ICON_CAL}</span><div><strong>Dwell Gathering 2027</strong><span>Saturday, March 6 · Mt. Crawford, VA</span></div></a>
    </div>
  </div>
  <a class="scroll" href="#explore">Scroll<i></i></a>
</section>

<section class="proof" aria-label="At a glance">
  <div class="wrap">
    <div><b>124+</b><span>devotions written and shared</span></div>
    <div><b>4</b><span>kids — her greatest joy and calling</span></div>
    <div><b>Mar 6</b><span>Dwell Gathering 2027</span></div>
    <div><b>$75</b><span>early bird tickets through Dec 31</span></div>
  </div>
</section>

<section class="sec" id="explore">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">Explore</p>
      <h2>From her heart to yours</h2>
      <p class="lead">Speaking, writing, and gatherings that help women grow deeper in their relationship with Christ.</p>
    </div>
    <div class="cards">
      <a class="card" href="contact.html"><img src="{IMG['speaking']}" alt="Meredith speaking to a group of women" loading="lazy"><div class="body"><h3>Book Meredith to speak</h3><p>Heartfelt, Scripture-rich messages for conferences, retreats, ladies’ nights, and women’s groups.</p><em>Start a request</em></div></a>
      <a class="card" href="devotions.html"><img src="{IMG['quiet']}" alt="Open Bible and coffee during quiet time" loading="lazy"><div class="body"><h3>Devotions</h3><p>Over 120 short reflections on faith, family, purpose, and walking daily with Jesus.</p><em>Read the devotions</em></div></a>
      <a class="card" href="dwell-gathering.html"><img src="{IMG['dwell']}" alt="Women gathered at Dwell Gathering" loading="lazy"><div class="body"><h3>Dwell Gathering</h3><p>A day of dynamic speakers, Spirit-filled worship, authentic community, and delicious food.</p><em>See the 2027 event</em></div></a>
      <a class="card" href="about.html"><img src="{IMG['family']}" alt="Meredith with her family" loading="lazy"><div class="body"><h3>Meet Meredith</h3><p>Wife, mom of four, ministry founder, and Director of Women and Family Ministries.</p><em>Read her story</em></div></a>
    </div>
  </div>
</section>

<section class="sec split">
  <div class="wrap">
    <img src="{IMG['dwell']}" alt="Dwell Gathering attendees in worship" loading="lazy">
    <div>
      <p class="eyebrow">Dwell Gathering 2027</p>
      <h2>United: a day to encourage, strengthen and unite women of Christ</h2>
      <p class="lead" style="color:#ddd6cc">We’ll spend the day exploring what it means to be united with Christ, in Christ, around Christ and for Christ.</p>
      <ul class="facts">
        <li><span>Date</span><b>Saturday, March 6, 2027</b></li>
        <li><span>Time</span><b>9:00am – 4:30pm (doors 8:00am)</b></li>
        <li><span>Place</span><b>Frieden Farms, Mt. Crawford, VA</b></li>
      </ul>
      <div class="btn-row"><a class="btn btn-primary" href="dwell-gathering.html#register">Register now</a><a class="btn btn-ghost" href="dwell-gathering.html">Event details</a></div>
    </div>
  </div>
</section>

<section class="sec tan">
  <div class="wrap two">
    <div>
      <p class="eyebrow">Invite Meredith</p>
      <h2>Bring her message to your women</h2>
      <p class="lead">Meredith tailors each message to your group, with a biblical emphasis on who we are in Christ, warmth, honesty, and a good sense of humor.</p>
      <div class="btn-row"><a class="btn btn-primary" href="contact.html">Request Meredith</a><a class="btn btn-ghost" style="color:var(--ink)" href="mailto:{EMAIL}">Email her</a></div>
    </div>
    <ul class="formats">
      <li><strong>Women’s conferences</strong><span>Keynote</span></li>
      <li><strong>Retreats</strong><span>Multi-session</span></li>
      <li><strong>Ladies’ nights</strong><span>Evening</span></li>
      <li><strong>Women’s groups &amp; Bible studies</strong><span>Small group</span></li>
    </ul>
  </div>
</section>

<section class="sec values">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">What to expect</p>
      <h2>For women who want to grow deeper with Jesus</h2>
    </div>
    <div class="cols">
      <div class="col"><img src="{IMG['speaking']}" alt="" loading="lazy"><div class="big">01</div><h3>Biblical truth</h3><p>Meredith’s deep passion for Jesus and genuine love for God’s Word are evident in every message she shares.</p><a class="link-arrow" href="about.html">Meredith’s bio →</a></div>
      <div class="col"><img src="{IMG['coffee']}" alt="" loading="lazy"><div class="big">02</div><h3>Relatable stories</h3><p>Stories from the Bible, woven together with her own experiences as a wife, mom, and friend.</p><a class="link-arrow" href="devotions.html">Read a devotion →</a></div>
      <div class="col"><img src="{IMG['worship']}" alt="" loading="lazy"><div class="big">03</div><h3>Lasting encouragement</h3><p>Audiences leave encouraged, inspired, and motivated to grow deeper in their relationship with Christ.</p><a class="link-arrow" href="#testimonials">Hear from women →</a></div>
    </div>
  </div>
</section>

<section class="sec person">
  <div class="wrap">
    <img src="{IMG['speaking_t']}" alt="Meredith K. Read" loading="lazy" style="background:#5a5754">
    <div>
      <p class="eyebrow" style="color:var(--sage)">Her life verse</p>
      <blockquote>“Love the LORD your God, listen to His voice, and hold fast to Him. For the LORD is your life.”<cite>Deuteronomy 30:20</cite></blockquote>
      <p style="margin-top:22px">Whether she’s parenting, preparing a meal, speaking to a crowd, or sitting quietly with the Lord in the early morning, Meredith’s goal is the same: to hold fast to Him.</p>
      <div class="btn-row"><a class="btn btn-ghost" href="about.html">Meet Meredith</a></div>
    </div>
  </div>
</section>

<section class="sec tan" id="testimonials">
  <div class="wrap">
    <div class="sec-head">
      <p class="eyebrow">Kind words</p>
      <h2>Here’s what people are saying about Meredith</h2>
    </div>
    <div class="quotes">{quotes_html(TESTIMONIALS)}</div>
  </div>
</section>

<section class="cta">
  <div class="wrap">
    <h2>Let’s plan your next event.</h2>
    <p>Tell Meredith about your group and date, and she’ll be in touch.</p>
    <div class="btn-row"><a class="btn btn-primary" href="contact.html">Book Meredith</a><a class="btn btn-ghost" href="mailto:{EMAIL}">{EMAIL}</a></div>
  </div>
</section>
"""

ABOUT = f"""
<section class="page-hero" style="background-image:url('{IMG['speaking']}')">
  <div class="wrap"><p class="eyebrow">About</p><h1>Hi, I’m Meredith.</h1></div>
</section>
<section class="sec">
  <div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:64px;align-items:start">
    <div class="prose">
      <p class="eyebrow">My life verse</p>
      <h2>“For the LORD is your life.”</h2>
      <p>My life verse is Deuteronomy 30:20: “Love the LORD your God, listen to His voice, and hold fast to Him. For the LORD is your life.” This verse captures the heart of my desire—to let my love for God be evident in every part of my life. Whether I’m parenting one of my kids, preparing a meal for my family, speaking to a crowd, or sitting quietly with the Lord in the early morning, my goal is the same: to hold fast to Him, because He is my life.</p>
      <p>I am the founder of Meredith K. Read Ministries, created to encourage and inspire women in their walk with Jesus, as well as a co-founder of Hope Ridge, a local ministry that provides a place for guests to get away and spend time with the Lord. I also serve as the Director of Women and Family Ministries at Faith Community Church.</p>
      <p>When I’m not serving or speaking, you can usually find me spending time with my family, hiking in the woods, or catching up with a friend over a good cup of coffee. My greatest joy and most important calling is being a wife and mom to our four amazing kids.</p>
      <div class="btn-row"><a class="btn btn-primary" href="contact.html">Contact Meredith</a></div>
    </div>
    <img src="{IMG['family']}" alt="Meredith with her husband and four children" style="border-radius:var(--r);width:100%">
  </div>
</section>
<section class="proof" aria-label="Ministry">
  <div class="wrap">
    <div><b>Founder</b><span>Meredith K. Read Ministries</span></div>
    <div><b>Co-founder</b><span>Hope Ridge retreat ministry</span></div>
    <div><b>Director</b><span>Women &amp; Family Ministries, Faith Community Church</span></div>
    <div><b>Host</b><span>Dwell Gathering</span></div>
  </div>
</section>
<section class="cta"><div class="wrap"><h2>Invite Meredith to speak.</h2><div class="btn-row"><a class="btn btn-primary" href="contact.html">Book Meredith</a></div></div></section>
"""

DEVO = f"""
<section class="page-hero" style="background-image:url('{IMG['dev_hero']}')">
  <div class="wrap"><p class="eyebrow">Devotions</p><h1>Short reflections for everyday faith</h1><p class="lead">Christian living and growth, encouragement, faith, marriage and family, and purpose and calling.</p></div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="dev-grid">{dev_cards(DEVOTIONS)}</div>
    <div class="btn-row" style="justify-content:center;margin-top:44px"><a class="btn btn-primary" href="https://meredithkread.com/devotions/">See all devotions</a></div>
  </div>
</section>
"""

LEADERS = [
    ("dwell-meredith.jpg", "Meredith Read", "Host and Speaker; Faith Community Church"),
    ("dwell-angela.jpg", "Angela Kohl", "Speaker; Church of the Nazarene"),
    ("dwell-lisa.jpg", "Lisa Updike", "Speaker; Covenant Presbyterian Church"),
    ("dwell-maria.jpg", "Maria Santos Kreider", "Speaker; Faith Community Church"),
    ("dwell-jessica.jpg", "Jessica Crawford", "Worship; New Beginnings Church"),
]

DWELL = f"""
<section class="page-hero" style="background-image:url('{IMG['dwell']}')">
  <div class="wrap"><p class="eyebrow">Dwell Gathering 2027</p><h1>United</h1><p class="lead">A transformative day designed to encourage, strengthen and unite women of Christ.</p>
  <div class="hero-cards"><a class="hero-card" href="#register"><span class="ic">{ICON_CAL}</span><div><strong>Saturday, March 6, 2027</strong><span>9:00am – 4:30pm · Doors open 8:00am</span></div></a></div></div>
</section>
<section class="proof" aria-label="The day includes">
  <div class="wrap">
    <div><b>Speakers</b><span>dynamic, Bible-centered teaching</span></div>
    <div><b>Worship</b><span>Spirit-filled and powerful</span></div>
    <div><b>Reflection</b><span>time to sit with the Lord</span></div>
    <div><b>Community</b><span>other believers and delicious food</span></div>
  </div>
</section>
<section class="sec split">
  <div class="wrap">
    <img src="{IMG['dwell_logo']}" alt="Dwell Gathering logo" style="object-fit:contain;background:#fff;padding:40px">
    <div>
      <p class="eyebrow">This year’s theme</p>
      <h2>United with, in, around and for Christ</h2>
      <p style="margin-top:14px">Dwell Gathering is a day complete with dynamic speakers, powerful worship, authentic community, and delicious food. This year we will spend the day exploring what it means to be united with Christ, united in Christ, united around Christ and united for Christ.</p>
      <ul class="facts">
        <li><span>Date</span><b>Saturday, March 6, 2027</b></li>
        <li><span>Time</span><b>9:00am – 4:30pm</b></li>
        <li><span>Location</span><b>Frieden Farms, 4626 Friedens Church Rd, Mt Crawford, VA 22841</b></li>
      </ul>
    </div>
  </div>
</section>
<section class="sec tan" id="register">
  <div class="wrap two">
    <div>
      <p class="eyebrow">Tickets</p>
      <h2>Register now</h2>
      <p class="lead">Save your seat for a day with women from across the Shenandoah Valley. Ticket purchases are nonrefundable.</p>
      <div class="btn-row"><a class="btn btn-primary" href="REGISTER_URL" data-register>Register for Dwell 2027</a></div>
    </div>
    <div class="tickets">
      <div class="ticket"><small>Early bird · through Dec 31, 2026</small><b>$75</b></div>
      <div class="ticket alt"><small>General · from Jan 1, 2027</small><b>$85</b></div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Hosted by</p><h2>Event leaders</h2></div>
    <div class="leaders">{''.join(f'<div class="leader"><img src="{U}2026/12/{img}" alt="{n}" loading="lazy"><strong>{n}</strong><span>{r}</span></div>' for img, n, r in LEADERS)}</div>
  </div>
</section>
<section class="cta"><div class="wrap"><h2>We can’t wait to gather with you.</h2><div class="btn-row"><a class="btn btn-primary" href="#register">Get tickets</a><a class="btn btn-ghost" href="{IG}" rel="noopener">Follow on Instagram</a></div></div></section>
"""

CONTACT = f"""
<section class="page-hero" style="background-image:url('{IMG['contact']}')">
  <div class="wrap"><p class="eyebrow">Contact</p><h1>Book Meredith for your next event</h1><p class="lead">Share a few details about your group and date. Meredith will follow up personally.</p></div>
</section>
<section class="sec tan">
  <div class="wrap two">
    <div>
      <p class="eyebrow">Get in touch</p>
      <h2>Let’s talk about your women’s event</h2>
      <p class="lead">Conferences, retreats, ladies’ nights, women’s groups and Bible studies.</p>
      <ul class="facts" style="border-color:#d9d0c5;margin-top:30px">
        <li style="border-color:#d9d0c5"><span>Email</span><b style="color:var(--ink)"><a href="mailto:{EMAIL}">{EMAIL}</a></b></li>
        <li style="border-color:#d9d0c5"><span>Facebook</span><b style="color:var(--ink)"><a href="{FB}" rel="noopener">meredith.read.73</a></b></li>
        <li style="border-color:#d9d0c5"><span>Instagram</span><b style="color:var(--ink)"><a href="{IG}" rel="noopener">@meredithkread</a></b></li>
      </ul>
    </div>
    <form class="form" data-mkr-form data-subject="Speaking request">
      <div class="row"><label>Name<input name="name" autocomplete="name" required></label><label>Email<input type="email" name="email" autocomplete="email" required></label></div>
      <div class="row"><label>Church or organization<input name="organization"></label><label>Event date<input name="date" placeholder="e.g. April 2027"></label></div>
      <label>Type of event<select name="event"><option>Women’s conference</option><option>Retreat</option><option>Ladies’ night</option><option>Women’s group or Bible study</option><option>Other</option></select></label>
      <label>Message<textarea name="message" rows="5"></textarea></label>
      <div class="hp" aria-hidden="true"><label>Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></div>
      <button class="btn btn-primary" type="submit">Send request</button>
      <p class="note sent" hidden>Your email app should open with your request ready to send.</p>
    </form>
  </div>
</section>
"""


def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    reg = os.environ.get("REGISTER_URL", "#register")
    pages = {
        "index.html": ("Meredith K. Read | Christian Women’s Conference Speaker", "Meredith K. Read is a Christian women’s conference speaker who brings Biblical truth to life through relatable stories and authentic insight. Book Meredith for your next event.", INDEX, True, IMG["home"]),
        "about.html": ("About Meredith K. Read", "Founder of Meredith K. Read Ministries, co-founder of Hope Ridge, and Director of Women and Family Ministries at Faith Community Church.", ABOUT, True, IMG["family"]),
        "devotions.html": ("Devotions | Meredith K. Read", "Short devotions on faith, encouragement, marriage and family, and purpose and calling.", DEVO, True, IMG["dev_hero"]),
        "dwell-gathering.html": ("Dwell Gathering 2027 | United | March 6, 2027", "Dwell Gathering 2027: a day of dynamic speakers, worship, community and food for women of Christ. Saturday, March 6, 2027 at Frieden Farms, Mt Crawford, VA.", DWELL.replace("REGISTER_URL", reg), True, IMG["dwell"]),
        "contact.html": ("Contact | Book Meredith K. Read", "Book Meredith K. Read to speak at your women’s conference, retreat, ladies’ night or women’s group.", CONTACT, True, IMG["contact"]),
    }
    for slug, (t, d, b, dark, og) in pages.items():
        with open(os.path.join(DIST, slug), "w", encoding="utf-8") as f:
            f.write(page(slug, t, d, b, dark, og))
    for a in ("styles.css", "site.js"):
        shutil.copy(os.path.join(HERE, "src", a), DIST)
    print("built", len(pages), "pages ->", DIST, "| SITE_URL", SITE_URL)


if __name__ == "__main__":
    main()
