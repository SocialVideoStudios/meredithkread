"""Builds the Meredith K. Read static site into site/.
Env: SITE_URL (siteUrl from The Website Company status), REGISTER_URL (Dwell tickets), MEDIA_BASE."""
import os, shutil, html, hashlib

SITE_ID = "f9a0e3d190f3c7d8ccfc80a00895c9e9"
SITE_URL = os.environ.get("SITE_URL", "https://meredithkread.com").rstrip("/")
U = os.environ.get("MEDIA_BASE", "https://meredithkread.com/wp-content/uploads/")
REGISTER_URL = os.environ.get("REGISTER_URL", "dwell-gathering.html#tickets")
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "site")

IMG = {
    "logo": U + "2025/11/mkr-logo-s.png",
    "icon": U + "2022/08/cropped-meredith-k-read-site-icon-270x270.png",
    "home": U + "2025/11/meredith-k-read-home.jpg",
    "speaking_t": U + "2025/11/mkr-speaking-t.png",
    "speaking": U + "2025/11/meredith-speaking.jpg",
    "family": U + "2025/11/meredith-family.jpg",
    "dwell": U + "2025/11/dwell-2025.jpg",
}
FB = "https://www.facebook.com/meredith.read.73"
IG = "https://www.instagram.com/meredithkread"
EMAIL = "meredith.k.read@gmail.com"
DEV_BASE = "https://meredithkread.com/"

DEVOTIONS = [
    ("Advent Expectations", "December 3, 2026", "2026/12/03/advent-expectations/", "2026/12/philipp-dusel-2F-m1FvoJT4-unsplash-1024x683.jpg"),
    ("God’s Zeal", "December 29, 2024", "2024/12/29/gods-zeal-124/", "2024/12/Fire-Blog-124-768x1024.jpg"),
    ("What Kind of Eyes", "June 25, 2024", "2024/06/25/what-kind-of-eyes-123/", "2024/06/IMG_6520-1024x771.jpg"),
    ("A Way Out", "November 4, 2023", "2023/11/04/a-way-out-122/", "2023/11/A-way-out-1024x683.jpg"),
    ("What’s Saving My Life Right Now", "October 25, 2023", "2023/10/25/whats-saving-my-life-right-now-121/", "2023/10/Whats-saving-my-life-1024x757.jpg"),
    ("What’s Next?", "September 22, 2023", "2023/09/22/whats-next-120/", "2023/09/Whats-next-blog-768x1024.jpg"),
    ("Stop and Breathe", "June 9, 2023", "2023/06/09/stop-and-breathe-119/", "2023/06/Stop-and-breathe-1024x768.jpg"),
    ("Jenny’s Story", "June 1, 2023", "2023/06/01/jennys-story/", "2023/05/Jenny-Foltz-1-1024x798.jpg"),
    ("God’s Space", "May 18, 2023", "2023/05/18/gods-space-117/", "2023/05/Gods-Space-1024x768.jpg"),
    ("Wrestling", "May 4, 2023", "2023/05/04/wrestling-116/", "2023/05/wrestle-2-1024x683.jpg"),
    ("Perfection or Persistence?", "April 20, 2023", "2023/04/20/perfection-or-persistence-115/", "2023/04/Persistence-1024x768.jpg"),
]

TESTIMONIALS = [
    ("Meredith has a way of connecting Scripture to everyday life that brings me to a deeper love for Jesus and my need for Him...She gives very practical and tangible examples which I crave so much. Frequently, I will glance around the room and many women have tears running down their faces, myself included! If you have the opportunity to hear Meredith speak, I highly encourage you to do it! You will leave encouraged and more in love with Jesus than you were before!", "Mary M."),
    ("Meredith spoke to the Women's Group at our church on \"Caring for your Soul\". We were strengthened and encouraged by her biblical emphasis on who we are \"in Christ\". She loves the Lord and His Word. I have...been blessed and challenged by her...She is a wonderful communicator, connects so well with others, has a great sense of humor, and is also transparent about her weaknesses and failures.", "Barb S."),
    ("Meredith's deep love for Jesus and His Word shine brightly as she shares stories from the Bible intermingled with her experiences as a wife, mom, and friend. Meredith is truly a gifted speaker. Listeners walk away knowing who they are in Christ and renewed to passionately walk daily with Jesus.", "Cathy B."),
    ("Meredith came to a ladies night at our church to bring words of encouragement to a diverse age group of women. She did a wonderful job of engaging everyone, encouraging everyone, and most importantly letting the Holy Spirit speak through her to the heart of each lady who attended. I think everyone left that evening with a renewed spirit and energy!", "Joy S."),
    ("Meredith has an unapologetic fervor for the Lord. She makes me want to know the Lord like her and cultivate that same kind of outlook on His goodness and grace in my life. Her love for the Lord is contagious and He is using that in ways we will never know earthside. Thank you, Meredith, for being obedient to His call.", "Dwell participant"),
]

LEADERS = [
    ("dwell-meredith.jpg", "Meredith Read", "Host and speaker, Faith Community Church"),
    ("dwell-angela.jpg", "Angela Kohl", "Speaker, Church of the Nazarene"),
    ("dwell-lisa.jpg", "Lisa Updike", "Speaker, Covenant Presbyterian Church"),
    ("dwell-maria.jpg", "Maria Santos Kreider", "Speaker, Faith Community Church"),
    ("dwell-jessica.jpg", "Jessica Crawford", "Worship, New Beginnings Church"),
]

NAV = [("about.html", "About"), ("devotions.html", "Devotions"), ("dwell-gathering.html", "Dwell Gathering"), ("contact.html", "Contact")]


def asset_version():
    h = hashlib.sha1()
    for a in ("styles.css", "site.js"):
        with open(os.path.join(HERE, "src", a), "rb") as f:
            h.update(f.read())
    return h.hexdigest()[:8]


V = asset_version()
e = html.escape


def booking_form(p):
    """Booking form; p prefixes ids so the pop-up and the Contact page can share it."""
    return f'''<form class="form" data-mkr-form data-subject="Speaking request">
    <div class="field"><label for="{p}-name">Your name</label><input id="{p}-name" name="name" autocomplete="name" required></div>
    <div class="field"><label for="{p}-email">Email</label><input id="{p}-email" type="email" name="email" autocomplete="email" required></div>
    <div class="field"><label for="{p}-org">Church or organization</label><input id="{p}-org" name="organization"></div>
    <div class="field"><label for="{p}-event">Event and date</label><input id="{p}-event" name="event" placeholder="Spring retreat, April 2027"></div>
    <div class="field wide"><label for="{p}-msg">Anything else Meredith should know</label><textarea id="{p}-msg" name="message" rows="3"></textarea></div>
    <div class="hp" aria-hidden="true"><label>Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></div>
    <button class="btn" type="submit">Send request</button>
    <p class="small sent" hidden>Your email app should open with the request ready to send.</p>
  </form>'''


def page(slug, title, desc, body, og_image):
    url = SITE_URL + "/" + ("" if slug == "index.html" else slug)
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{cur if h == slug else ""}>{t}</a>' for h, t in NAV)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Meredith K. Read">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f5f7f6">
<link rel="icon" href="{IMG['icon']}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css?v={V}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<p class="welcome" aria-live="polite"></p>
<header class="site-header">
  <a class="logo" href="index.html"><img src="{IMG['logo']}" alt="Meredith K. Read home" width="104" height="40"></a>
  <nav class="nav" id="nav" aria-label="Main">{nav}<a class="nav-book" href="contact.html" data-book>Book Meredith</a></nav>
  <button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false">Menu</button>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="foot-inner">
    <img src="{IMG['logo']}" alt="" width="104" height="40">
    <nav aria-label="Footer"><a href="about.html">About</a><a href="devotions.html">Devotions</a><a href="dwell-gathering.html">Dwell Gathering</a><a href="contact.html">Contact</a></nav>
    <p class="foot-contact"><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="{FB}" rel="noopener">Facebook</a> and <a href="{IG}" rel="noopener">Instagram</a></p>
  </div>
  <p class="foot-base">© 2026 Meredith K. Read</p>
</footer>
<dialog class="book" id="book" aria-labelledby="book-title">
  <button class="book-close" type="button" aria-label="Close">Close</button>
  <h2 id="book-title">Book Meredith</h2>
  <p class="book-intro">Tell Meredith about your women’s event and she’ll be in touch.</p>
  {booking_form("b")}
</dialog>
<script src="site.js?v={V}"></script>
<script src="https://thewebsitecompany.com/t/{SITE_ID}"></script>
</body>
</html>
"""


def dev_rows(items):
    return "".join(
        f'<li><a href="{DEV_BASE}{p}"><img src="{U}{img}" alt="" loading="lazy" width="96" height="96"><span class="dev-title">{e(t)}</span><time>{d}</time></a></li>'
        for t, d, p, img in items
    )


def testimonials():
    slides = "".join(
        f'<figure class="t-slide" data-i="{i}"{"" if i == 0 else " hidden"}><blockquote>{e(q)}</blockquote><figcaption>{e(w)}</figcaption></figure>'
        for i, (q, w) in enumerate(TESTIMONIALS)
    )
    return f"""<div class="testimonials" aria-roledescription="carousel" aria-label="What women say about Meredith">
  {slides}
  <div class="t-controls"><button type="button" class="t-prev" aria-label="Previous testimonial">Previous</button><span class="t-count" aria-live="polite">1 of {len(TESTIMONIALS)}</span><button type="button" class="t-next" aria-label="Next testimonial">Next</button></div>
</div>"""


INDEX = f"""
<section class="hero">
  <div class="hero-text">
    <h1>Jesus stole my heart.</h1>
    <p class="hero-sub">Now I’d love to share that passion with you.</p>
    <p class="hero-body">Meredith K. Read speaks to women’s conferences, retreats and church groups, bringing Scripture to everyday life through honest stories and practical insight.</p>
    <div class="actions"><a class="btn" href="contact.html" data-book>Book Meredith to speak</a><a class="btn btn-quiet" href="about.html">Read her story</a></div>
  </div>
  <div class="arch hero-arch" data-drift><img src="{IMG['home']}" alt="Meredith K. Read smiling" width="1920" height="1080" fetchpriority="high"></div>
</section>

<section class="band">
  <div class="measure">
    <p class="statement" data-reveal>Her love for God’s Word shows in every message. Women leave encouraged, inspired, and wanting to grow closer to Christ.</p>
  </div>
</section>

<section class="block split">
  <div>
    <h2>Speaking</h2>
    <p>Meredith shapes each message for the women in the room, with a biblical focus on who we are in Christ, honesty about her own weaknesses, and a good sense of humor.</p>
    <p>She speaks at</p>
    <ul class="plain-list"><li>women’s conferences</li><li>retreats</li><li>ladies’ nights</li><li>women’s groups and Bible studies</li></ul>
    <a class="btn" href="contact.html" data-book>Ask about your date</a>
  </div>
  {testimonials()}
</section>

<section class="dwell">
  <div class="dwell-inner">
    <div class="dwell-copy">
      <h2>Dwell Gathering 2027: United</h2>
      <p>A day of worship, teaching, reflection and good food for women of Christ, hosted by Meredith in the Shenandoah Valley.</p>
      <dl class="details">
        <div><dt>When</dt><dd>Saturday, March 6, 2027, 9:00am to 4:30pm</dd></div>
        <div><dt>Where</dt><dd>Frieden Farms, Mt. Crawford, Virginia</dd></div>
        <div><dt>Tickets</dt><dd>$75 early bird through December 31, then $85</dd></div>
      </dl>
      <div class="actions"><a class="btn" href="{REGISTER_URL}">Register for Dwell</a><a class="btn btn-quiet" href="dwell-gathering.html">See the full day</a></div>
    </div>
    <div class="frame dwell-img" data-parallax><img src="{IMG['dwell']}" alt="Women gathered at tables during Dwell Gathering" loading="lazy"></div>
  </div>
</section>

<section class="block">
  <div class="head-row"><h2>Devotions</h2><a class="link" href="devotions.html">All devotions</a></div>
  <ul class="dev-list">{dev_rows(DEVOTIONS[:4])}</ul>
</section>
"""

ABOUT = f"""
<section class="hero hero-page">
  <div class="hero-text">
    <h1>Hi, I’m Meredith.</h1>
    <p class="hero-sub">Wife, mom of four, and a woman who wants to hold fast to Jesus.</p>
  </div>
  <div class="arch" data-drift><img src="{IMG['family']}" alt="Meredith with her husband and four children" width="750" height="764"></div>
</section>
<section class="band">
  <div class="measure">
    <p class="statement" data-reveal>“Love the LORD your God, listen to His voice, and hold fast to Him. For the LORD is your life.”</p>
    <p class="cite">Deuteronomy 30:20, Meredith’s life verse</p>
  </div>
</section>
<section class="block prose">
  <p>This verse captures the heart of my desire—to let my love for God be evident in every part of my life. Whether I’m parenting one of my kids, preparing a meal for my family, speaking to a crowd, or sitting quietly with the Lord in the early morning, my goal is the same: to hold fast to Him, because He is my life.</p>
  <p>I am the founder of Meredith K. Read Ministries, created to encourage and inspire women in their walk with Jesus, as well as a co-founder of Hope Ridge, a local ministry that provides a place for guests to get away and spend time with the Lord. I also serve as the Director of Women and Family Ministries at Faith Community Church.</p>
  <p>When I’m not serving or speaking, you can usually find me spending time with my family, hiking in the woods, or catching up with a friend over a good cup of coffee. My greatest joy and most important calling is being a wife and mom to our four amazing kids.</p>
  <a class="btn" href="contact.html" data-book>Invite Meredith to speak</a>
</section>
"""

DEVO = f"""
<section class="page-head">
  <h1>Devotions</h1>
  <p class="hero-sub">Short reflections on faith, family and purpose.</p>
</section>
<section class="block">
  <ul class="dev-list">{dev_rows(DEVOTIONS)}</ul>
  <p class="more"><a class="link" href="https://meredithkread.com/devotions/">Read older devotions</a></p>
</section>
"""

DWELL = f"""
<section class="page-head">
  <h1>Dwell Gathering 2027</h1>
  <p class="hero-sub">United: with Christ, in Christ, around Christ and for Christ.</p>
</section>
<div class="frame wide-img" data-parallax><img src="{IMG['dwell']}" alt="Women gathered at tables during Dwell Gathering" width="1920" height="800"></div>
<section class="block split">
  <div>
    <h2>The day</h2>
    <p>Dwell Gathering is a transformative day designed to encourage, strengthen and unite women of Christ, with dynamic speakers, powerful worship, time for reflection, authentic community and delicious food.</p>
    <p>This year we will spend the day exploring what it means to be united with Christ, united in Christ, united around Christ and united for Christ.</p>
  </div>
  <dl class="details">
    <div><dt>Date</dt><dd>Saturday, March 6, 2027</dd></div>
    <div><dt>Time</dt><dd>9:00am to 4:30pm. Doors open at 8:00am.</dd></div>
    <div><dt>Place</dt><dd>Frieden Farms<br>4626 Friedens Church Rd<br>Mt. Crawford, VA 22841</dd></div>
  </dl>
</section>
<section class="dwell" id="tickets">
  <div class="dwell-inner tickets">
    <div class="ticket"><h3>Early bird</h3><p class="price">$75</p><p>Available through December 31, 2026</p></div>
    <div class="ticket"><h3>General</h3><p class="price">$85</p><p>Starting January 1, 2027</p></div>
    <div class="ticket-act"><a class="btn" href="{REGISTER_URL}">Register for Dwell</a><p class="small">Ticket purchases are nonrefundable.</p></div>
  </div>
</section>
<section class="block">
  <h2>Speakers and worship</h2>
  <ul class="leaders">{''.join(f'<li><div class="arch arch-sm"><img src="{U}2026/12/{img}" alt="" loading="lazy"></div><strong>{n}</strong><span>{r}</span></li>' for img, n, r in LEADERS)}</ul>
</section>
"""

CONTACT = f"""
<section class="page-head">
  <h1>Book Meredith</h1>
  <p class="hero-sub">Tell her about your women’s event and she’ll be in touch.</p>
</section>
<section class="block split">
  {booking_form("c")}
  <div class="contact-side">
    <h2>Other ways to reach her</h2>
    <p><a class="link" href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p><a class="link" href="{FB}" rel="noopener">Facebook</a></p>
    <p><a class="link" href="{IG}" rel="noopener">Instagram</a></p>
  </div>
</section>
"""


def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    pages = {
        "index.html": ("Meredith K. Read | Christian women’s conference speaker", "Meredith K. Read speaks to women’s conferences, retreats and church groups, bringing Scripture to everyday life through honest stories and practical insight.", INDEX, IMG["home"]),
        "about.html": ("About Meredith K. Read", "Founder of Meredith K. Read Ministries, co-founder of Hope Ridge, and Director of Women and Family Ministries at Faith Community Church.", ABOUT, IMG["family"]),
        "devotions.html": ("Devotions | Meredith K. Read", "Short devotions on faith, family and purpose from Meredith K. Read.", DEVO, IMG["home"]),
        "dwell-gathering.html": ("Dwell Gathering 2027: United | March 6, 2027", "A day of worship, teaching, reflection and community for women of Christ. Saturday, March 6, 2027 at Frieden Farms, Mt. Crawford, Virginia.", DWELL, IMG["dwell"]),
        "contact.html": ("Book Meredith K. Read to speak", "Invite Meredith K. Read to speak at your women’s conference, retreat, ladies’ night or women’s group.", CONTACT, IMG["home"]),
    }
    for slug, (t, d, b, og) in pages.items():
        with open(os.path.join(DIST, slug), "w", encoding="utf-8") as f:
            f.write(page(slug, t, d, b, og))
    for a in ("styles.css", "site.js"):
        shutil.copy(os.path.join(HERE, "src", a), DIST)
    print("built", len(pages), "pages ->", DIST, "| SITE_URL", SITE_URL, "| v", V)


if __name__ == "__main__":
    main()
