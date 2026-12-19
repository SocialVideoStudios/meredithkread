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

ICON_ARROW = '<span aria-hidden="true">→</span>'


def page(slug, title, desc, body, og_image=None):
    url = SITE_URL + "/" + ("" if slug == "index.html" else slug)
    og_image = og_image or IMG["home"]
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{cur if h == slug else ""}>{t}</a>' for h, t in NAV)
    menu_links = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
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
<div class="bar" role="region" aria-label="Announcement"><span>Dwell Gathering 2027 · March 6 · Early bird $75 through Dec 31</span> <a href="dwell-gathering.html">Details →</a><button type="button" aria-label="Dismiss announcement">×</button></div>
<div class="welcome" aria-live="polite"></div>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Meredith K. Read home"><img src="{IMG['logo']}" alt="MKR — Meredith K. Read" width="110" height="42"></a>
    <nav class="nav-inline" aria-label="Main">{nav}<a class="nav-cta" href="dwell-gathering.html">Dwell Gathering</a></nav>
    <button class="menu-btn" type="button" data-menu-open aria-controls="menu">Menu</button>
  </div>
</header>
<div class="menu" id="menu" role="dialog" aria-label="Menu">
  <button class="close" type="button" data-menu-close>Close</button>
  {menu_links}<a href="dwell-gathering.html">Dwell Gathering</a>
  <div class="socials"><a href="{FB}" rel="noopener">Facebook</a><a href="{IG}" rel="noopener">Instagram</a><a href="mailto:{EMAIL}">Email</a></div>
</div>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="grid">
      <div class="brand">
        <img src="{IMG['logo']}" alt="Meredith K. Read" width="120" height="46">
        <p>Christian women’s conference speaker and host of Dwell Gathering.</p>
      </div>
      <nav aria-label="Footer">{menu_links}<a href="dwell-gathering.html">Dwell Gathering</a></nav>
      <div class="social"><a href="{FB}" rel="noopener">Facebook</a><a href="{IG}" rel="noopener">Instagram</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
    </div>
    <p class="base">© 2026 Meredith K. Read. All rights reserved.</p>
  </div>
</footer>
<script src="site.js"></script>
<script src="https://thewebsitecompany.com/t/{SITE_ID}"></script>
</body>
</html>
"""


def banner(img, eyebrow, title, sub="", extra="", pos="center"):
    sub_html = f'<p class="lead">{sub}</p>' if sub else ""
    return f"""<section class="banner" style="background-image:url('{img}');background-position:{pos}">
  <div class="wrap"><p class="eyebrow">{eyebrow}</p><h1>{title}</h1>{sub_html}{extra}</div>
</section>"""


def quote(q, who, cls=""):
    return f'<figure class="quote {cls}"><blockquote>{html.escape(q)}</blockquote><figcaption>{html.escape(who)}</figcaption></figure>'


def dev_cards(items):
    return "".join(
        f'<a class="dev" href="{DEV_BASE}{p}"><img src="{U}{img}" alt="" loading="lazy"><div><small>{d}</small><h3>{html.escape(t)}</h3></div></a>'
        for t, d, p, img in items
    )


T = {who: q for q, who, _ in TESTIMONIALS}

INDEX = f"""
<section class="hero" style="background-image:url('{IMG['home']}')">
  <div class="wrap">
    <p class="eyebrow">Christian women’s conference speaker</p>
    <h1>Jesus stole my heart.</h1>
    <p class="hero-sub">Now I’d love to share that passion with you.</p>
    <div class="btn-row"><a class="btn btn-primary" href="contact.html">Book Meredith</a><a class="btn btn-light" href="about.html">Meet Meredith</a></div>
  </div>
</section>

<section class="sec intro">
  <div class="wrap two">
    <img class="portrait" src="{IMG['speaking_t']}" alt="Meredith K. Read speaking at Dwell Gathering" loading="lazy">
    <div>
      <p class="eyebrow">Meet Meredith</p>
      <h2>Biblical truth, brought to life through real stories</h2>
      <p>Meredith’s deep passion for Jesus and genuine love for God’s Word are evident in every message she shares. With relatable stories and authentic insight, she helps women connect Scripture to their everyday lives, and leave encouraged, inspired and ready to grow deeper with Christ.</p>
      <p>She is the founder of Meredith K. Read Ministries, co-founder of Hope Ridge, and Director of Women and Family Ministries at Faith Community Church. Most importantly, she’s a wife and mom of four.</p>
      <a class="text-link" href="about.html">Read her story {ICON_ARROW}</a>
    </div>
  </div>
</section>

<section class="sec speaking">
  <div class="wrap">
    <div class="two top">
      <div>
        <p class="eyebrow">Speaking</p>
        <h2>Invite Meredith to your next women’s event</h2>
        <p>Every message is shaped for your group, with a biblical emphasis on who we are in Christ, honesty about real life, and plenty of warmth and humor.</p>
        <ul class="chips"><li>Women’s conferences</li><li>Retreats</li><li>Ladies’ nights</li><li>Women’s groups &amp; Bible studies</li></ul>
        <a class="btn btn-primary" href="contact.html">Request Meredith</a>
      </div>
      {quote(T['Mary M.'], 'Mary M.', 'featured')}
    </div>
    <div class="quotes">
      {quote(T['Cathy B.'], 'Cathy B.')}
      {quote(T['Joy S.'], 'Joy S.')}
      {quote(T['Barb S.'], 'Barb S.')}
    </div>
  </div>
</section>

<section class="dwell-band" style="background-image:url('{IMG['dwell']}')">
  <div class="wrap">
    <p class="eyebrow">Dwell Gathering 2027</p>
    <h2>United</h2>
    <p class="lead">A day of dynamic speakers, Spirit-filled worship, authentic community and delicious food for women of Christ.</p>
    <p class="meta">Saturday, March 6, 2027 · Frieden Farms, Mt. Crawford, VA</p>
    <div class="btn-row"><a class="btn btn-primary" href="dwell-gathering.html#tickets">Get tickets</a><a class="btn btn-light" href="dwell-gathering.html">Event details</a></div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head row">
      <div><p class="eyebrow">Devotions</p><h2>Recent reflections</h2></div>
      <a class="text-link" href="devotions.html">All devotions {ICON_ARROW}</a>
    </div>
    <div class="dev-grid">{dev_cards(DEVOTIONS[:3])}</div>
  </div>
</section>
"""

ABOUT = banner(IMG["speaking"], "About", "Hi, I’m Meredith.") + f"""
<section class="sec">
  <div class="wrap two top">
    <div class="prose">
      <p class="verse">“Love the LORD your God, listen to His voice, and hold fast to Him. For the LORD is your life.”<span>Deuteronomy 30:20, my life verse</span></p>
      <p>This verse captures the heart of my desire—to let my love for God be evident in every part of my life. Whether I’m parenting one of my kids, preparing a meal for my family, speaking to a crowd, or sitting quietly with the Lord in the early morning, my goal is the same: to hold fast to Him, because He is my life.</p>
      <p>I am the founder of Meredith K. Read Ministries, created to encourage and inspire women in their walk with Jesus, as well as a co-founder of Hope Ridge, a local ministry that provides a place for guests to get away and spend time with the Lord. I also serve as the Director of Women and Family Ministries at Faith Community Church.</p>
      <p>When I’m not serving or speaking, you can usually find me spending time with my family, hiking in the woods, or catching up with a friend over a good cup of coffee. My greatest joy and most important calling is being a wife and mom to our four amazing kids.</p>
      <a class="btn btn-primary" href="contact.html">Invite Meredith to speak</a>
    </div>
    <img class="portrait" src="{IMG['family']}" alt="Meredith with her husband and four children">
  </div>
</section>
"""

DEVO = banner(IMG["dev_hero"], "Devotions", "Short reflections for everyday faith") + f"""
<section class="sec">
  <div class="wrap">
    <div class="dev-grid">{dev_cards(DEVOTIONS)}</div>
    <p class="center"><a class="btn btn-outline" href="https://meredithkread.com/devotions/">Browse the full archive</a></p>
  </div>
</section>
"""

LEADERS = [
    ("dwell-meredith.jpg", "Meredith Read", "Host & speaker", "Faith Community Church"),
    ("dwell-angela.jpg", "Angela Kohl", "Speaker", "Church of the Nazarene"),
    ("dwell-lisa.jpg", "Lisa Updike", "Speaker", "Covenant Presbyterian Church"),
    ("dwell-maria.jpg", "Maria Santos Kreider", "Speaker", "Faith Community Church"),
    ("dwell-jessica.jpg", "Jessica Crawford", "Worship", "New Beginnings Church"),
]

DWELL = banner(IMG["dwell"], "Dwell Gathering 2027", "United", "Saturday, March 6, 2027 · Frieden Farms, Mt. Crawford, VA") + f"""
<section class="sec">
  <div class="wrap two top">
    <div>
      <p class="eyebrow">The day</p>
      <h2>A day to encourage, strengthen and unite women of Christ</h2>
      <p>Dwell Gathering is a day complete with dynamic speakers, powerful worship, authentic community, and delicious food. This year we’ll explore what it means to be united with Christ, united in Christ, united around Christ and united for Christ.</p>
    </div>
    <dl class="facts">
      <div><dt>Date</dt><dd>Saturday, March 6, 2027</dd></div>
      <div><dt>Time</dt><dd>9:00am – 4:30pm, doors open 8:00am</dd></div>
      <div><dt>Location</dt><dd>Frieden Farms<br>4626 Friedens Church Rd<br>Mt. Crawford, VA 22841</dd></div>
    </dl>
  </div>
</section>

<section class="sec tint" id="tickets">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Tickets</p><h2>Save your seat</h2></div>
    <div class="tickets">
      <div class="ticket"><span>Early bird · through Dec 31, 2026</span><b>$75</b></div>
      <div class="ticket"><span>General · from Jan 1, 2027</span><b>$85</b></div>
      <div class="ticket-cta"><a class="btn btn-primary" href="REGISTER_URL">Register now</a><small>Ticket purchases are nonrefundable.</small></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">Hosted by</p><h2>Speakers &amp; worship</h2></div>
    <div class="leaders">{''.join(f'<div class="leader"><img src="{U}2026/12/{img}" alt="{n}" loading="lazy"><strong>{n}</strong><span>{r}</span><small>{c}</small></div>' for img, n, r, c in LEADERS)}</div>
  </div>
</section>
"""

CONTACT = banner(IMG["contact"], "Contact", "Book Meredith for your event") + f"""
<section class="sec">
  <div class="wrap two top">
    <div>
      <h2>Tell Meredith about your event</h2>
      <p>Share your group, date and what you’re hoping for, and Meredith will follow up personally.</p>
      <dl class="facts">
        <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
        <div><dt>Facebook</dt><dd><a href="{FB}" rel="noopener">meredith.read.73</a></dd></div>
        <div><dt>Instagram</dt><dd><a href="{IG}" rel="noopener">@meredithkread</a></dd></div>
      </dl>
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
    reg = os.environ.get("REGISTER_URL", "#tickets")
    pages = {
        "index.html": ("Meredith K. Read | Christian Women’s Conference Speaker", "Meredith K. Read is a Christian women’s conference speaker who brings Biblical truth to life through relatable stories and authentic insight. Book Meredith for your next event.", INDEX, IMG["home"]),
        "about.html": ("About Meredith K. Read", "Founder of Meredith K. Read Ministries, co-founder of Hope Ridge, and Director of Women and Family Ministries at Faith Community Church.", ABOUT, IMG["family"]),
        "devotions.html": ("Devotions | Meredith K. Read", "Short devotions on faith, encouragement, marriage and family, and purpose and calling.", DEVO, IMG["dev_hero"]),
        "dwell-gathering.html": ("Dwell Gathering 2027 | United | March 6, 2027", "Dwell Gathering 2027: a day of dynamic speakers, worship, community and food for women of Christ. Saturday, March 6, 2027 at Frieden Farms, Mt Crawford, VA.", DWELL.replace("REGISTER_URL", reg), IMG["dwell"]),
        "contact.html": ("Contact | Book Meredith K. Read", "Book Meredith K. Read to speak at your women’s conference, retreat, ladies’ night or women’s group.", CONTACT, IMG["contact"]),
    }
    for slug, (t, d, b, og) in pages.items():
        with open(os.path.join(DIST, slug), "w", encoding="utf-8") as f:
            f.write(page(slug, t, d, b, og))
    for a in ("styles.css", "site.js"):
        shutil.copy(os.path.join(HERE, "src", a), DIST)
    print("built", len(pages), "pages ->", DIST, "| SITE_URL", SITE_URL)


if __name__ == "__main__":
    main()
