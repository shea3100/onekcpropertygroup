#!/usr/bin/env python3
"""Generates the static pages for onekcpropertygroup.com from a shared shell.

Run `python3 build.py` after editing anything in this file, then commit the
regenerated .html files.
"""

import json
import os

SITE = "One KC Property Group, LLC"
SITE_NAME = "One KC Property Group"
EMAIL = "support@onekcpropertygroup.com"
PHONE = "(913) 608-7312"
PHONE_TEL = "+19136087312"
MAINTENANCE_EMAIL = "maintenance@onekcpropertygroup.com"
LEASING_EMAIL = "leasing@onekcpropertygroup.com"

CSS_VERSION = "24"

# --------------------------------------------------------------------------
# Photography — free-to-use images from Unsplash, served from their CDN.
# To swap in your own photos: drop the files in an /images folder in the repo
# and replace the URLs below with e.g. "images/front-exterior.jpg".
# --------------------------------------------------------------------------

def photo(pid, w=1200, ratio=None):
    url = f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=72"
    if ratio:
        url += f"&ar={ratio}"
    return url

# Video at the top of the home page: free-to-use clip 15887128 from Pexels.
# To use your own: put the files in /images and change these three addresses.
_CLIP = "https://videos.pexels.com/video-files/15887128/15887128-"
VIDEO_LARGE = _CLIP + "hd_1280_720_30fps.mp4"
VIDEO_SMALL = _CLIP + "sd_640_360_30fps.mp4"
VIDEO_STILL = ("https://images.pexels.com/videos/15887128/pexels-photo-15887128.jpeg"
               "?auto=compress&cs=tinysrgb&w=1280")

IMG_ENTRY = photo("1771354959667-96360bf59eab", 900)
IMG_GRAY_HOME = photo("1781797221329-c3d083ab6d99", 1200)
IMG_EMPTY_ROOM = photo("1789352050122-9dfd9b4f869d", 1200)
IMG_KC_SKYLINE = photo("1784398309796-5b37ff48d051", 1200)
IMG_DUSK_HOME = photo("1570905810373-a8ae44f954cb", 1800)
IMG_INTERIOR_WIDE = photo("1616137422495-1e9e46e2aa77", 1800)
IMG_CONTACT_HEAD = photo("1714836982299-7a3b6930e2f5", 1200)

# Logo files live in /images. Keep the favicon address the same if the artwork
# changes: Google asks for a stable URL.
LOGO = ('<img class="logo" src="/images/logo-horizontal.svg" width="308" height="54" '
        'alt="One KC Property Group">')
LOGO_FOOTER = ('<img class="logo-foot" src="/images/logo-stacked-white.svg" width="250" height="124" '
               'alt="One KC Property Group">')

# The four-pane window from the logo. Used as the site's one small symbol.
WINDOW = ('<svg class="win" viewBox="0 0 26 26" aria-hidden="true"><path d="M0 0h12v12H0zM14 0h12v12H14zM0 14h12v12H0zM14 14h12v12H14z"/></svg>')

RESIDENT_PORTAL = "https://renter.turbotenant.com/"

# Cal.com page where owners book a call. If you change the event's address in
# Cal.com, change it here too, then rebuild.
BOOKING_URL = "https://cal.com/onekcpropertygroup/owner-intro-call"

NAV = [
    ("/", "Home"),
    # A list instead of an address makes a drop-down menu.
    ([
        ("/requirements/", "Application Requirements"),
        ("/faq/", "FAQ"),
        (RESIDENT_PORTAL, "Resident Portal"),
    ], "Residents"),
    ("/owners/", "Owners"),
    ("/about/", "About Us"),
    ("/contact/", "Contact"),
]


SITE_URL = "https://onekcpropertygroup.com"


def canonical(url_path):
    return SITE_URL + url_path


def shell(url_path, title, description, body):
    def nav_link(href, label):
        if isinstance(href, list):
            cls = ' class="active"' if url_path in [h for h, _ in href] else ""
            links = "\n".join("    " + nav_link(h, t) for h, t in href)
            return ('        <li class="has-sub">\n'
                    '          <button type="button"{} aria-expanded="false" aria-controls="sub-{}">{}</button>\n'
                    '          <ul id="sub-{}">\n{}\n          </ul>\n        </li>'
                    .format(cls, label.lower(), label, label.lower(), links))
        if href.startswith("http"):
            return ('        <li><a class="external" href="{}" rel="noopener">{}</a></li>'
                    .format(href, label))
        cls = ' class="active"' if href == url_path else ""
        return '        <li><a href="{}"{}>{}</a></li>'.format(href, cls, label)

    # The home page leads with the company name; other pages lead with the topic.
    full_title = title if url_path == "/" else f"{title} | {SITE_NAME}"

    nav_items = "\n".join(nav_link(href, label) for href, label in NAV)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{full_title}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical(url_path)}">
<link rel="canonical" href="{canonical(url_path)}">
<meta name="theme-color" content="#0a2440">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css?v={CSS_VERSION}">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
</head>
<body>

<div class="topbar">
  <div class="wrap">
    <span><a href="mailto:{EMAIL}">{EMAIL}</a></span>
    <span><a href="tel:{PHONE_TEL}">{PHONE}</a></span>
  </div>
</div>

<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/">
      {LOGO}
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="main-nav">Menu</button>
    <nav class="main-nav" id="main-nav">
      <ul>
{nav_items}
      </ul>
    </nav>
    <a class="btn btn-primary btn-sm header-cta" href="/contact/">Get in touch</a>
  </div>
</header>

{body}

<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <div class="footer-brand">
          {LOGO_FOOTER}
        </div>
        <p style="margin:0;max-width:38ch">A family-owned property management company renting quality homes across the Kansas City metro since 2022.</p>
      </div>
      <div>
        <h4>Pages</h4>
        <ul>
          <li><a href="/">Home</a></li>
          <li><a href="/owners/">Owners</a></li>
          <li><a href="/about/">About Us</a></li>
          <li><a href="/contact/">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Residents</h4>
        <ul>
          <li><a href="/requirements/">Application Requirements</a></li>
          <li><a href="/faq/">FAQ</a></li>
          <li><a href="{RESIDENT_PORTAL}" rel="noopener">Resident Portal</a></li>
        </ul>
      </div>
      <div>
        <h4>Get in touch</h4>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li>Kansas City metro</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span id="year">2027</span> {SITE}. All rights reserved.</span>
      <span>Photos and video are illustrative, not specific listings</span>
      <span class="eho">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/></svg>
        Equal Housing Opportunity
      </span>
    </div>
  </div>
</footer>

<script>
  document.getElementById('year').textContent = Math.max(2027, new Date().getFullYear());
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('main-nav');
  toggle.addEventListener('click', function () {{
    var open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  }});
  var sub = document.querySelector('.has-sub');
  var subBtn = sub.querySelector('button');
  function setSub(open) {{
    sub.classList.toggle('open', open);
    subBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
  }}
  subBtn.addEventListener('click', function () {{ setSub(!sub.classList.contains('open')); }});
  document.addEventListener('click', function (e) {{ if (!sub.contains(e.target)) setSub(false); }});
  // Each section fades in once as it scrolls into view. Without this script,
  // or with motion turned off, everything is simply visible.
  if (window.IntersectionObserver && !matchMedia('(prefers-reduced-motion: reduce)').matches) {{
    var reveal = new IntersectionObserver(function (seen) {{
      seen.forEach(function (e) {{
        if (!e.isIntersecting) return;
        reveal.unobserve(e.target);
        e.target.classList.add('shown');
      }});
    }}, {{ rootMargin: '0px 0px -8% 0px' }});
    document.querySelectorAll('.facts, .rule, .fam > div:not(.photo), section > .wrap:not(.rules)').forEach(function (el) {{
      if (el.getBoundingClientRect().top < innerHeight) return;
      el.classList.add('reveal');
      reveal.observe(el);
    }});
  }}
  document.addEventListener('keydown', function (e) {{
    if (e.key === 'Escape' && sub.classList.contains('open')) {{ setSub(false); subBtn.focus(); }}
  }});
</script>

</body>
</html>
"""


def page_head(title, sub, image=None, buttons=""):
    photo_tag = f'<img src="{image}" alt="" loading="eager">' if image else ""
    return f"""
<div class="page-head{"" if image else " no-photo"}">
  <div class="wrap">
    <div>
      <h1>{title}</h1>
      <p>{sub}</p>{buttons}
    </div>
    {photo_tag}
  </div>
</div>
"""


def closing(title, text, book=False):
    """Night photo with call and email buttons, used at the end of most pages.

    With book=True, the first button books a call instead of the email button.
    """
    call = f'<a class="btn btn-{"outline-light" if book else "light"}" href="tel:{PHONE_TEL}">Call {PHONE}</a>'
    if book:
        buttons = f"""<a class="btn btn-light" href="{BOOKING_URL}" target="_blank" rel="noopener">Introduction call</a>
      {call}"""
    else:
        buttons = f"""{call}
      <a class="btn btn-outline-light" href="mailto:{EMAIL}">Email us</a>"""
    return f"""
<section class="night night-short">
  <img src="{IMG_DUSK_HOME}" alt="" loading="lazy">
  <div class="wrap">
    <h2>{title}</h2>
    <p>{text}</p>
    <div class="btn-row">
      {buttons}
    </div>
  </div>
</section>
"""


CTA_BAND = closing(
    "Questions about a property?",
    "Reach out and we will get back to you. We are happy to walk you through the "
    "application process before you pay a fee.",
)


# --------------------------------------------------------------------------
# Page bodies
# --------------------------------------------------------------------------

# Lights the "Five stops" houses from left to right, each time the street
# scrolls into view. Visitors who turn off motion see them lit the whole time.
HOME_SCRIPT = """
<script>
// Plays the top video. It stays a still image for visitors who turn off motion
// or save data, until they press Play.
(function () {
  var video = document.getElementById('hero-video');
  var button = document.getElementById('hero-toggle');
  var icon = button.querySelector('path');
  var label = function () {
    button.setAttribute('aria-label', video.paused ? 'Play video' : 'Pause video');
    icon.setAttribute('d', video.paused ? 'M4 2l10 6-10 6z' : 'M4 2h3v12H4zM9 2h3v12H9z');
  };
  var play = function () { var p = video.play(); if (p) p.catch(label); };
  video.muted = true;
  video.addEventListener('play', label);
  video.addEventListener('pause', label);
  button.addEventListener('click', function () { video.paused ? play() : video.pause(); });
  label();
  button.hidden = false;
  var saveData = navigator.connection && navigator.connection.saveData;
  if (!saveData && !matchMedia('(prefers-reduced-motion: reduce)').matches) play();
})();

(function () {
  if (!window.IntersectionObserver || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var stops = [].slice.call(document.querySelectorAll('#steps li'));
  var timers = [];
  stops.forEach(function (s) { s.classList.remove('on'); });
  var watch = new IntersectionObserver(function (seen) {
    seen.forEach(function (e) {
      var i = stops.indexOf(e.target);
      if (!e.isIntersecting) {
        clearTimeout(timers[i]);
        timers[i] = 0;
        e.target.classList.remove('on');
      } else if (e.intersectionRatio >= 0.5 && !timers[i]) {
        var wait = innerWidth > 980 ? 400 + i * 550 : 300;
        timers[i] = setTimeout(function () { e.target.classList.add('on'); }, wait);
      }
    });
  }, { threshold: [0, 0.5] });
  stops.forEach(function (s) { watch.observe(s); });
})();
</script>
"""

# Tells Google the site name to show in results, the company details and which
# logo to use. Home page only.
HOME_SCHEMA = '<script type="application/ld+json">\n' + json.dumps({
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "WebSite",
            "name": SITE_NAME,
            "alternateName": ["One KC", "onekcpropertygroup.com"],
            "url": SITE_URL + "/",
        },
        {
            "@type": "Organization",
            "name": SITE_NAME,
            "legalName": SITE,
            "url": SITE_URL + "/",
            "logo": SITE_URL + "/images/logo-square.png",
            "email": EMAIL,
            "telephone": PHONE_TEL,
        },
    ],
}, indent=2) + "\n</script>\n"

HOME = f"""
<div class="hero">
  <video id="hero-video" muted loop playsinline preload="none" poster="{VIDEO_STILL}" aria-hidden="true" tabindex="-1">
    <source src="{VIDEO_SMALL}" type="video/mp4" media="(max-width: 860px)">
    <source src="{VIDEO_LARGE}" type="video/mp4">
  </video>
  <div class="wrap">
    <div class="hero-copy">
      <h1>Quality rental homes across the <em>Kansas&nbsp;City</em> metro</h1>
      <p>Family owned since 2022. We keep our process simple and our expectations clear, so you
      know exactly what it takes to qualify before you apply.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="/requirements/">See if you qualify</a>
        <a class="btn btn-ghost" href="/owners/">Own a rental?</a>
      </div>
    </div>
  </div>
  <button type="button" class="video-toggle" id="hero-toggle" aria-label="Pause video" hidden><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2h3v12H4zM9 2h3v12H9z"/></svg></button>
</div>

<div class="wrap"><div class="facts">
  <div><b>$44</b><span>application fee per person. That's the whole fee.</span></div>
  <div><b>600</b><span>minimum credit score. 600 to 639 needs a double deposit.</span></div>
  <div><b>$0</b><span>in administration or lease preparation fees.</span></div>
</div></div>

<section class="street"><div class="wrap">
  <h2>Five steps between you and the keys</h2>
  <p>Here's the whole process, from your first look to move-in day.</p>
  <ol class="steps" id="steps">
    <li class="on"><svg viewBox="0 0 220 170" aria-hidden="true">
      <path d="M24 86v84h160V86"/><path d="M150 64V26h18v44"/><path d="M8 88 104 34l96 54Z" class="roof"/>
      <path d="M82 76V62h44v14Z" class="w"/><path d="M40 170v-60M118 170v-60M30 110h98"/>
      <path d="M66 170v-46h26v46" class="door"/><path d="M138 112h34v28h-34ZM155 112v28" class="w"/></svg>
      <div class="t"><h3>Tour the home</h3><p>Find a home that fits your needs and see it in person.</p></div></li>
    <li class="on"><svg viewBox="0 0 220 170" aria-hidden="true">
      <path d="M12 108v62h192v-62"/><path d="M58 80V58h22v22"/><path d="M2 110 32 76h152l30 34Z" class="roof"/>
      <path d="M26 122h50v26H26ZM51 122v26" class="w"/><path d="M92 170v-46h24v46" class="door"/>
      <path d="M134 170v-42h58v42M134 142h58M134 156h58"/></svg>
      <div class="t"><h3>Apply</h3><p>Review the income, credit and pet requirements, then apply online.</p></div></li>
    <li class="on"><svg viewBox="0 0 220 170" aria-hidden="true">
      <path d="M100 100v70h104v-70"/><path d="M92 102 118 74h74l22 28Z" class="roof"/>
      <path d="M18 64v106h88V64"/><path d="M6 66 62 28l56 38Z" class="roof"/>
      <path d="M32 78h26v24H32ZM68 78h26v24H68Z" class="w"/><path d="M34 170v-40h56v40M34 144h56M34 157h56"/>
      <path d="M120 170v-46h24v46" class="door"/><path d="M158 118h34v24h-34Z" class="w"/></svg>
      <div class="t"><h3>Review</h3><p>We usually decide in 2 to 3 business days.</p></div></li>
    <li class="on"><svg viewBox="0 0 220 170" aria-hidden="true">
      <path d="M34 48v122h140V48"/><path d="M20 50 62 12h84l42 38Z" class="roof"/><path d="M88 34V22h32v12Z" class="w"/>
      <path d="M50 62h28v30H50ZM130 62h28v30h-28Z" class="w"/>
      <path d="M22 116h164l-12-14H34Z" class="roof"/><path d="M34 116v54M174 116v54"/>
      <path d="M92 170v-42h26v42" class="door"/><path d="M50 128h28v24H50ZM132 128h28v24h-28Z" class="w"/></svg>
      <div class="t"><h3>Move-in walkthrough</h3><p>We document the home's condition with photos and video, and share them with you.</p></div></li>
    <li class="on"><svg viewBox="0 0 220 170" aria-hidden="true">
      <path d="M26 92v78h164V92"/><path d="M142 40V12h18v28"/><path d="M12 94 58 30h100l46 64Z" class="roof"/>
      <path d="M56 78V60l14-12 14 12v18ZM132 78V60l14-12 14 12v18Z" class="w"/>
      <path d="M42 112h32v28H42ZM142 112h32v28h-32Z" class="w"/>
      <path d="M94 170v-48h28v48" class="door"/></svg>
      <div class="t"><h3>Keys</h3><p>Pay the deposit and first month, then move in.</p></div></li>
  </ol>
</div></section>

<section class="list"><div class="wrap">
  <div>
    <h2>No surprises after you apply</h2>
    <div class="photo"><img src="{IMG_ENTRY}" alt="A bright entryway with wood stairs" loading="lazy"></div>
  </div>
  <div>
    <a href="/requirements/"><h3>What it takes to qualify</h3><p>Income, credit, rental history, pets, deposits and the reasons we'd say no.</p>{WINDOW}</a>
    <a href="/faq/"><h3>Common questions</h3><p>How long review takes, when deposits are due and what shape the home will be in.</p>{WINDOW}</a>
    <a href="/about/"><h3>Who you're renting from</h3><p>A family business with 7 years in real estate, managing homes since 2022.</p>{WINDOW}</a>
  </div>
</div></section>

<section class="fam">
  <div class="photo"><img src="{IMG_INTERIOR_WIDE}" alt="A bright living room that opens onto a white kitchen" loading="lazy"></div>
  <div>
    <h2>The person you speak with is the person handling your home.</h2>
    <dl>
      <div><dt>We stay small on purpose</dt><dd>We only manage as many homes as we can genuinely stay on top of.</dd></div>
      <div><dt>Clean when you get there</dt><dd>Every home is professionally cleaned before move-in.</dd></div>
      <div><dt>Condition on record</dt><dd>You get a photo and video walkthrough, so nobody argues about it later.</dd></div>
    </dl>
  </div>
</section>

<section class="night">
  <img src="{IMG_DUSK_HOME}" alt="" loading="lazy">
  <div class="wrap">
    <h2>Looking for a home in Kansas&nbsp;City?</h2>
    <p>Tell us your move date, budget and preferred area. We'll let you know what's available and answer your questions before you apply.</p>
    <div class="btn-row">
      <a class="btn btn-light" href="tel:{PHONE_TEL}">Call {PHONE}</a>
      <a class="btn btn-outline-light" href="mailto:{EMAIL}">Email us</a>
    </div>
  </div>
</section>
""" + HOME_SCRIPT + HOME_SCHEMA


REQUIREMENTS = page_head(
    "Application Requirements",
    "Please read these requirements in full before submitting an application. "
    "Application fees are non-refundable.",
    IMG_EMPTY_ROOM,
) + """
<div class="wrap"><div class="facts facts-4">
  <div><b>3x</b><span>the monthly rent in verifiable gross household income.</span></div>
  <div><b>600</b><span>minimum credit score.</span></div>
  <div><b>$44</b><span>application fee per person, non-refundable.</span></div>
  <div><b>2</b><span>pets at most, with a deposit and monthly pet rent.</span></div>
</div></div>

<section>
  <div class="wrap rules">

    <div class="rule">
      <h2>Application Fee</h2>
      <div>
      <ul>
        <li>Each application must be submitted with a <strong>non-refundable</strong>
        application fee, which is due at the time of submission.</li>
        <li><strong>$44.00</strong> application fee per person.</li>
        <li>Separate applications must be filled out for each occupant 18 years of age or older.</li>
        <li>There are no additional fees, such as administration or lease preparation fees.</li>
      </ul>
      </div>
    </div>

    <div class="rule">
      <h2>Proof of Income</h2>
      <div>
      <p>To qualify, the household must have a verifiable gross income equal to or greater
      than <strong>3 times</strong> the monthly rent.</p>
      <p>The following are required with your application:</p>
      <ul>
        <li>Two (2) most recent paystubs, or two (2) most recent bank statements.</li>
        <li>If self-employed, last 2 years of tax returns (business &amp; personal).</li>
        <li>Copy of a valid government-issued photo ID.</li>
      </ul>
      <div class="note"><strong>Note:</strong> If other income is used for qualification
      purposes &mdash; such as but not limited to investments, pension, Social Security,
      retirement, alimony, child support or maintenance &mdash; supporting documentation such
      as account statements, divorce decrees or court orders must be provided.</div>
      </div>
    </div>

    <div class="rule">
      <h2>Credit Score</h2>
      <div>
      <p>To qualify, residents must have a minimum credit score of <strong>600</strong>.</p>
      <table class="credit">
        <thead>
          <tr><th>Score</th><th>Outcome</th></tr>
        </thead>
        <tbody>
          <tr><td>400&ndash;599</td><td>Disqualified</td></tr>
          <tr><td>600&ndash;639</td><td>Considered with stipulations (double deposit)</td></tr>
          <tr><td>640&ndash;700</td><td>Considered</td></tr>
          <tr><td>700+</td><td>Highly considered</td></tr>
        </tbody>
      </table>
      </div>
    </div>

    <div class="rule">
      <h2>Rental History Verification</h2>
      <div>
      <p>Previous landlord contact information is required. Failure to provide valid contact
      information may void the rental application.</p>
      </div>
    </div>

    <div class="rule">
      <h2>Security Deposit</h2>
      <div>
      <ul>
        <li>A security deposit is not collected if the application is denied.</li>
        <li>The standard security deposit is equal to one month of rent and is required
        within <strong>48 hours</strong> of application approval.</li>
        <li>The security deposit is not considered rent, nor does it apply toward the rent at
        the first or the last month of the lease.</li>
        <li>All monies due must be collected prior to move-in unless otherwise agreed to in
        writing.</li>
        <li><strong>Tenant is required to move in within 25 days after signing the lease.</strong></li>
      </ul>
      </div>
    </div>

    <div class="rule">
      <h2>Pets</h2>
      <div>
      <p><strong>Two pet maximum</strong> on any One KC Property Group managed property.</p>
      <p>Pet deposits are non-refundable up to $500. <strong>Any portion of the pet deposit
      exceeding $500 is refundable.</strong></p>
      <div class="pet-grid">
        <div class="pet">
          <h3>Dog over 35 lbs</h3>
          <b>$500</b>
          <span>non-refundable deposit</span>
          <span>plus $50 monthly pet rent</span>
        </div>
        <div class="pet">
          <h3>Dog under 35 lbs</h3>
          <b>$300</b>
          <span>non-refundable deposit</span>
          <span>plus $30 monthly pet rent</span>
        </div>
        <div class="pet">
          <h3>Cat</h3>
          <b>$250</b>
          <span>non-refundable deposit</span>
          <span>plus $25 monthly pet rent</span>
        </div>
      </div>
      <h3>Service or Support Animal</h3>
      <p>We are happy to accept service and emotional support animals with proper
      documentation. All deposits and fees will be waived.</p>
      </div>
    </div>

    <div class="rule">
      <h2>Renters Insurance Requirements</h2>
      <div>
      <p>Tenant is required to maintain renter&rsquo;s insurance, including general liability
      coverage in an amount not less than <strong>$100,000</strong>, at all times during the
      term of the lease and any renewal terms.</p>
      </div>
    </div>

    <div class="rule">
      <h2>Reasons for Disqualification</h2>
      <div>
      <p>In addition to the application requirements listed above, your application is subject
      to denial if any of the following has happened to you in the past:</p>
      <ul>
        <li><strong>Eviction, foreclosure or bankruptcy within the past 5 years.</strong>
        Applicants must have no evictions, foreclosures or bankruptcies on record within
        the last five years.</li>
        <li>Criminal, sex offense, and terrorist database check: we check these databases for
        all occupants over 18. We do not rent to any person required to register as a sex
        offender. Criminal backgrounds involving violent crimes, sex offenses and/or domestic
        violence and/or involving the possession or distribution of weapons are all grounds
        for denial of an application. An exception may be made for type and/or age of offense
        &mdash; please provide details at the time of application.</li>
        <li>Registered sex offender, or persons required to be registered as a sex offender.</li>
        <li>Unpaid debt or collection from a bank, lender, collection agency, previous property
        owner, manager or landlord-type agency as reported on the applicant&rsquo;s credit
        bureaus or otherwise disclosed.</li>
      </ul>
      </div>
    </div>

    <div class="rule">
      <h2>Other Things to Consider Before Applying</h2>
      <div>
      <ul>
        <li>We require a minimum 12-month lease. In winter months a longer lease term may be
        presented.</li>
        <li>Application fees are non-refundable.</li>
        <li>We may conduct a periodic walkthrough of the interior and exterior of the property,
        which will be documented with photographs and shared with the property&rsquo;s landlord.</li>
        <li><strong>Late fees are non-negotiable and non-refundable. A $50.00 late fee is
        charged on the 5th, plus $5.00 each day after.</strong></li>
        <li>The terms of the lease are non-negotiable.</li>
        <li>Multiple applications may be received. We will not accept applications on a
        property that has already received a security deposit. If you were able to apply, the
        property was still available at that time. If multiple applications are received, all
        applications will be presented to the property owner for approval or denial. In all
        scenarios, you will be notified regardless of the outcome.</li>
      </ul>
      </div>
    </div>

    <div class="rule">
      <h2>Non-Discrimination Statement</h2>
      <div>
      <p>One KC Property Group does not discriminate in the rental, lease, or negotiation for
      real property based on race, color, religion, sex, national origin, familial status, or
      handicap, and shall comply with all federal, state, and local laws concerning
      discrimination.</p>
      <p>One KC Property Group and the owners reserve the right to deny an applicant based on
      management or owner discretion so long as it is for a non-discriminatory reason.</p>
      </div>
    </div>

  </div>
</section>
""" + CTA_BAND


FAQ = page_head(
    "Frequently Asked Questions",
    "Answers to the questions we hear most often from applicants and residents.",
    IMG_INTERIOR_WIDE,
) + f"""
<section>
  <div class="wrap rules rules-faq">

    <div class="rule">
      <h2>Applying</h2>
      <div>
    <details class="faq" open>
      <summary>How long does the application reviewing process take?</summary>
      <div class="answer">
        <p>The application reviewing process typically takes 2&ndash;3 business days after a
        completed application submission.</p>
      </div>
    </details>
    <details class="faq">
      <summary>Why is there an application fee?</summary>
      <div class="answer">
        <p>The application fee covers the cost of the credit report, background check, and
        income and employment verification. The screening process is handled by Stessa, and
        the application fee is paid directly to Stessa. We do not receive any portion of this
        fee.</p>
      </div>
    </details>
    <details class="faq">
      <summary>How much is the security deposit?</summary>
      <div class="answer">
        <p>The standard security deposit is equal to one month of rent and is required within
        48 hours of approval.</p>
        <p>All deposits and the first month&rsquo;s rent, or prorated rent, must be collected
        prior to move-in unless otherwise agreed to in writing.</p>
      </div>
    </details>
    <details class="faq">
      <summary>Are there any additional monthly fees, such as a tenant benefit package, annual renewal fee, or administrative fee?</summary>
      <div class="answer">
        <p>No, we do not charge any additional fees unless they are outlined in the lease.</p>
      </div>
    </details>
      </div>
    </div>

    <div class="rule">
      <h2>Moving in</h2>
      <div>
    <details class="faq">
      <summary>What do I need before move-in?</summary>
      <div class="answer">
        <p>We need all of the following before we can release keys:</p>
        <ul>
          <li>Lease agreement signed by all parties.</li>
          <li>Prorated rent, plus any applicable pet and/or HOA fees.</li>
          <li>Confirmation or account numbers for all utilities.</li>
          <li>A renters insurance policy emailed to
          <a href="mailto:{EMAIL}">{EMAIL}</a>, meeting all requirements
          detailed in your lease.</li>
        </ul>
        <p>Specific, detailed instructions are provided once you have confirmed your move-in
        date with the leasing department.</p>
      </div>
    </details>
    <details class="faq">
      <summary>How do I move in?</summary>
      <div class="answer">
        <p>Once we have received all of the required items above, you will get a text message
        from us with a link to obtain the code to the lockbox at the property. Your keys are
        inside the lockbox.</p>
      </div>
    </details>
    <details class="faq">
      <summary>Will the move-in condition be documented?</summary>
      <div class="answer">
        <p>Yes. We will complete a move-in walkthrough at the time of your move-in. Photos and
        videos will be taken and shared with you. You may note any additional items and submit
        them within two weeks of your move-in date.</p>
      </div>
    </details>
    <details class="faq">
      <summary>Will the owner do any updating or extra cleaning before I move in?</summary>
      <div class="answer">
        <p>Each home is professionally cleaned before move-in and rented in &ldquo;as-is&rdquo;
        condition. The property will be in the same condition as shown during your viewing.
        Cosmetic repairs or updates are not included. Any maintenance concerns noticed at
        move-in can be submitted through the maintenance portal for review.</p>
      </div>
    </details>
      </div>
    </div>

    <div class="rule">
      <h2>Maintenance</h2>
      <div>
    <details class="faq">
      <summary>How do I submit a maintenance request?</summary>
      <div class="answer">
        <p>Submit maintenance requests through your
        <a href="{RESIDENT_PORTAL}" rel="noopener">tenant portal</a> &mdash; the same portal you
        used to apply and to make payments. <strong>Verbal requests and emails are not accepted
        forms of maintenance request.</strong></p>
        <p>Any emergency ticket you enter should also be followed by a voice message left on the
        emergency maintenance line at <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
      </div>
    </details>
    <details class="faq">
      <summary>What counts as a maintenance emergency?</summary>
      <div class="answer">
        <div class="note" style="margin-top:0"><strong>If you are experiencing a fire, or smoke
        or sparks in your home, call 911 before contacting One KC Property Group.</strong></div>
        <p>The following are treated as maintenance emergencies:</p>
        <ul>
          <li>Active flooding.</li>
          <li>A broken pipe or major plumbing leak that is not contained by a tub, sink or toilet.</li>
          <li>Heating system not functioning, with an inside temperature of 68&deg;F or below.</li>
          <li>Cooling system not functioning, with an inside temperature of 85&deg;F or above.</li>
          <li>A clog in the main sewer line, or an uncontained sewage or septic backup.</li>
          <li>A clogged or non-functioning toilet, if it is the only toilet in the home.</li>
          <li>No water in the entire home, or no hot water for more than 12 hours, when not
          related to a utility outage.</li>
          <li>Complete power failure within the home for more than 12 hours, when not related
          to a utility power outage.</li>
        </ul>
      </div>
    </details>
      </div>
    </div>

  </div>
</section>
""" + CTA_BAND


ABOUT = page_head(
    "About Us",
    "A family-owned property management company serving the Kansas City metro since 2022.",
) + f"""
<section>
  <div class="wrap split">
    <div>
      <h2>Family owned since 2022</h2>
      <p class="lede">One KC Property Group, LLC is a family-owned and operated property
      management company. We started in 2022 with a straightforward idea: manage rental homes
      the way we would want our own managed &mdash; carefully, honestly, and without the
      surprise fees that have become common in this industry.</p>
      <p>Because we are family run, the person you speak with is the person handling your home.
      We keep our portfolio at a size we can genuinely stay on top of, which means applications
      get reviewed quickly, maintenance requests reach a real person, and owners hear from us
      before there is a problem rather than after.</p>
    </div>
    <div class="photo"><img src="{IMG_KC_SKYLINE}" alt="The downtown Kansas City skyline on a clear day" loading="lazy"></div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <h2>What you can expect from us</h2>
    <dl class="services">
      <div><dt>{WINDOW}Clear expectations</dt><dd>Our full application requirements are published on this site. You will
        know whether you qualify before you pay an application fee.</dd></div>
      <div><dt>{WINDOW}No surprise fees</dt><dd>No administration fees, no lease preparation fees, and no monthly
        tenant benefit packages or renewal fees beyond what is written in your lease.</dd></div>
      <div><dt>{WINDOW}Documented condition</dt><dd>Every home is professionally cleaned before move-in, and we complete a
        documented walkthrough with photos and video that we share with you.</dd></div>
      <div><dt>{WINDOW}Fair housing</dt><dd>We comply with all federal, state and local fair housing laws and do not
        discriminate in the rental, lease or negotiation for real property.</dd></div>
    </dl>
  </div>
</section>

{CTA_BAND}
"""


# Fee calculator on the Owners page. Keep the numbers here in step with the
# fees written on the page.
OWNERS_SCRIPT = """
<script>
(function () {
  var rent = document.getElementById('calc-rent');
  var slide = document.getElementById('calc-slide');
  var show = function (id, n) {
    document.getElementById(id).textContent = '$' + n.toLocaleString('en-US',
      { minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2 });
  };
  var cents = function (n) { return Math.round(n * 100) / 100; };
  function update() {
    var r = parseFloat(rent.value);
    var ok = r > 0 && r <= 20000;
    rent.setAttribute('aria-invalid', ok ? 'false' : 'true');
    if (!ok) {
      ['calc-m', 'calc-k', 'calc-l'].forEach(function (id) { document.getElementById(id).textContent = '\u2013'; });
      return;
    }
    var monthly = Math.max(cents(r * 0.06), 75);
    var leasing = Math.max(cents(r * 0.5), 750);
    show('calc-m', monthly);
    show('calc-k', Math.max(cents(r - monthly), 0));
    show('calc-l', leasing);
  }
  rent.addEventListener('input', function () { slide.value = rent.value; update(); });
  slide.addEventListener('input', function () { rent.value = slide.value; update(); });
  update();
})();
</script>
"""


OWNERS = page_head(
    "Property management for owners",
    "We lease, maintain and look after your rental home in Kansas City, Kansas and nearby Kansas suburbs, and keep you informed.",
    IMG_GRAY_HOME,
    f"""
      <div class="btn-row">
        <a class="btn btn-primary" href="#call">Introduction call</a>
        <a class="btn btn-ghost" href="#fees">See what it costs</a>
      </div>""",
) + f"""
<section>
  <div class="wrap">
    <div class="section-head">
      <h2>What we do for you</h2>
      <p class="lede">From the first evaluation to the monthly statement, one team handles the
      day-to-day work of your rental.</p>
    </div>
    <div class="stages">
      <div>
        <h3>{WINDOW}Get it rented</h3>
        <dl>
          <div><dt>Property evaluation</dt><dd>Once the agreement is signed, we evaluate your property in detail. We identify needed repairs, note the features that will help it rent, and talk through your financial goals.</dd></div>
          <div><dt>Marketing</dt><dd>We advertise your home on Zillow, Apartments.com and other paid rental sites, at no cost to you.</dd></div>
          <div><dt>Leasing</dt><dd>We answer every phone and email inquiry, schedule and conduct all showings, and screen prospective tenants.</dd></div>
        </dl>
      </div>
      <div>
        <h3>{WINDOW}Keep it running</h3>
        <dl>
          <div><dt>Maintenance</dt><dd>Our experienced technicians and vendors handle routine repairs and emergencies.</dd></div>
          <div><dt>Inspections</dt><dd>We complete a walk-through inspection every year, and more often if you ask.</dd></div>
        </dl>
      </div>
      <div>
        <h3>{WINDOW}Keep you covered</h3>
        <dl>
          <div><dt>Accounting statements</dt><dd>Each month you receive a statement of the property's income and expenses by email, or by US Mail if you prefer.</dd></div>
          <div><dt>Evictions</dt><dd>If it comes to that, we manage the process from start to finish: court filings, hearings, tenant communication and debt collection, with a licensed attorney where one is required.</dd></div>
        </dl>
      </div>
    </div>
  </div>
</section>

<section class="alt" id="fees">
  <div class="wrap">
    <div class="section-head">
      <h2>Three simple fees</h2>
      <p class="lede">These are our full management fees. Only need a tenant placement service?
      <a href="#placement">See how it works</a>.</p>
    </div>
    <div class="fees">
      <div class="main-fee">
        <h3>Monthly management</h3>
        <b>6%</b>
        <span class="min">of the monthly rent, $75 minimum</span>
        <p>Covers the routine management of your property. Our goal is to meet or exceed your
        financial expectations.</p>
      </div>
      <div>
        <h3>Leasing fee</h3>
        <b>50%</b>
        <span class="min">of the first month's rent, with a minimum fee of $750</span>
        <p>Charged only upon successful placement of a new tenant.</p>
      </div>
      <div>
        <h3>Account setup</h3>
        <b>$100</b>
        <span class="min">one time</span>
        <p>Charged once, when we set up your account.</p>
      </div>
    </div>
    <form class="calc" id="calc" onsubmit="return false">
      <div>
        <h3>What would it cost for your home?</h3>
        <label for="calc-rent">Monthly rent</label>
        <div class="money"><span aria-hidden="true">$</span><input id="calc-rent" type="number" inputmode="numeric" min="300" max="20000" step="1" value="1800"></div>
        <input id="calc-slide" type="range" min="600" max="4000" step="25" value="1800" aria-label="Monthly rent slider">
      </div>
      <div class="costs" aria-live="polite">
        <h4>Every month</h4>
        <dl>
          <div class="lead"><dt>Management fee<small>6% of the rent, $75 minimum</small></dt><dd id="calc-m">$108</dd></div>
          <div><dt>What's left of the rent<small>After our management fee</small></dt><dd id="calc-k">$1,692</dd></div>
        </dl>
        <h4>One time</h4>
        <dl>
          <div><dt>Leasing fee<small>50% of the first month's rent, with a minimum fee of $750. Charged only upon successful placement of a new tenant.</small></dt><dd id="calc-l">$900</dd></div>
          <div><dt>Account setup fee<small>When we set up your account</small></dt><dd>$100</dd></div>
        </dl>
      </div>
      <p>An estimate. It doesn't include repairs or optional services. Your management agreement sets the final terms.</p>
    </form>
    <div class="placement" id="placement">
      <div>
        <h3>Only need a tenant? We offer tenant placement on its own.</h3>
        <p>We advertise your home, answer inquiries, conduct the showings, screen applicants with
        background and credit checks, and assist with the lease signing. After move-in, you manage the
        home yourself, with no monthly management fee.</p>
      </div>
      <div>
        <b>50%</b>
        <span class="min">of the first month's rent, with a minimum fee of $750</span>
      </div>
    </div>
  </div>
</section>

<section id="call">
  <div class="wrap split-text book">
    <h2>Introduction call</h2>
    <div>
      <p class="lede">Pick a time that suits you. We'll go over our process, answer your questions
      and talk through what your home could rent for.</p>
      <a class="btn btn-primary" href="{BOOKING_URL}" target="_blank" rel="noopener" aria-label="Book a call, opens Cal.com in a new tab">Book a call</a>
      <p>Prefer to reach out directly? Call <a href="tel:{PHONE_TEL}">{PHONE}</a> or email
      <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap split-text">
    <h2>More help when you need it</h2>
    <div>
      <p class="lede">As a full-service company, we can also take care of:</p>
      <ul class="extras">
        <li>Lawn care</li>
        <li>Snow removal</li>
        <li>Mortgage payments</li>
        <li>Insurance payments</li>
        <li>Property tax payments</li>
        <li>Year-end tax expense preparation</li>
      </ul>
    </div>
    <h2>Our experience</h2>
    <div>
      <p class="lede">Our team brings over 20 years of combined property management experience, with a
      focus on providing reliable service, responsive communication, and protecting property
      owners' investments.</p>
    </div>
  </div>
</section>

""" + closing(
    "Let's talk about your property",
    "Tell us the address, whether it's occupied and what you'd like help with.",
    book=True,
) + OWNERS_SCRIPT


CONTACT = page_head(
    "Contact Us",
    "Questions about an application, a property, or managing your rental home? "
    "Reach out and we will get back to you.",
    IMG_CONTACT_HEAD,
) + f"""
<section>
  <div class="wrap">
    <div class="reach">
      <a href="tel:{PHONE_TEL}"><h2>Call us</h2><b>{PHONE}</b></a>
      <a href="mailto:{EMAIL}"><h2>General inquiries</h2><b>{EMAIL}</b></a>
    </div>
    <div class="rules rules-contact">
      <div class="rule">
        <h2>Looking for a home</h2>
        <div>
          <a class="big" href="mailto:{LEASING_EMAIL}">{LEASING_EMAIL}</a>
          <p>Questions about available homes, showings or your application.</p>
        </div>
      </div>
      <div class="rule">
        <h2>Current residents</h2>
        <div>
          <a class="big" href="mailto:{MAINTENANCE_EMAIL}">{MAINTENANCE_EMAIL}</a>
          <p>This is our maintenance department. Submit maintenance requests through your
          <a href="{RESIDENT_PORTAL}" rel="noopener">tenant portal</a>.</p>
        </div>
      </div>
      <div class="rule">
        <h2>Property owners</h2>
        <div>
          <a class="big" href="mailto:{EMAIL}">{EMAIL}</a>
          <p>Ask about managing your rental home, or read about
          <a href="/owners/">our services and fees</a>.</p>
        </div>
      </div>
      <div class="rule">
        <h2>Service area</h2>
        <div><p class="big">Kansas City metro</p></div>
      </div>
    </div>
  </div>
</section>

<section class="alt list">
  <div class="wrap">
    <h2>Before you contact us</h2>
    <div>
      <a href="/requirements/"><h3>Application Requirements</h3><p>Application fees, income and credit requirements, pet policy and deposits.</p>{WINDOW}</a>
      <a href="/faq/"><h3>FAQ</h3><p>Review times, move-in steps and maintenance.</p>{WINDOW}</a>
      <p class="note"><strong>Applying for a home?</strong> Please read the application requirements in full
      first. Application fees are non-refundable, and each occupant 18 or older must submit a
      separate application.</p>
    </div>
  </div>
</section>
"""


# (url path, output file, legacy .html filename, title, description, body)
PAGES = [
    ("/", "index.html", None, "One KC Property Group | Rental Homes in Kansas City",
     "One KC Property Group, LLC — a family-owned property management company renting quality homes across the Kansas City metro since 2022.",
     HOME),
    ("/requirements/", "requirements/index.html", "requirements.html", "Application Requirements",
     "Application fee, income, credit score, rental history, security deposit, pet policy and renters insurance requirements for One KC Property Group rentals.",
     REQUIREMENTS),
    ("/faq/", "faq/index.html", "faq.html", "FAQ",
     "Frequently asked questions about applying to rent a home with One KC Property Group, including review times, fees, deposits and move-in.",
     FAQ),
    ("/owners/", "owners/index.html", None, "Property Management for Owners",
     "Property management for rental owners in Kansas City, Kansas and nearby Kansas suburbs: marketing, leasing, maintenance, inspections and monthly statements for 6% of rent.",
     OWNERS),
    ("/about/", "about/index.html", "about.html", "About Us",
     "One KC Property Group is a family-owned property management company serving the Kansas City metro since 2022.",
     ABOUT),
    ("/contact/", "contact/index.html", "contact.html", "Contact",
     "Contact One KC Property Group, LLC by email or phone about rental applications and property management in the Kansas City metro.",
     CONTACT),
]


def redirect_stub(new_url):
    """Old .html address -> new clean URL. Kept so existing links and anything
    Google already indexed do not 404."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Redirecting&hellip;</title>
<link rel="canonical" href="{SITE_URL}{new_url}">
<meta http-equiv="refresh" content="0; url={new_url}">
<meta name="robots" content="noindex">
</head>
<body>
<p>This page has moved to <a href="{new_url}">{SITE_URL}{new_url}</a>.</p>
<script>location.replace("{new_url}");</script>
</body>
</html>
"""


out = os.path.dirname(os.path.abspath(__file__))


def write(relpath, text):
    path = os.path.join(out, relpath)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", relpath)


for url_path, outfile, legacy, title, desc, body in PAGES:
    write(outfile, shell(url_path, title, desc, body))
    if legacy:
        write(legacy, redirect_stub(url_path))

write("CNAME", "onekcpropertygroup.com\n")
write(".nojekyll", "")

# --- SEO: sitemap.xml + robots.txt ---------------------------------------
import datetime

today = datetime.date.today().isoformat()
urls = "\n".join(
    "  <url>\n    <loc>{}</loc>\n    <lastmod>{}</lastmod>\n"
    "    <changefreq>monthly</changefreq>\n    <priority>{}</priority>\n  </url>".format(
        canonical(u), today, "1.0" if u == "/" else "0.8"
    )
    for u, _o, _l, _t, _d, _b in PAGES
)

write("sitemap.xml",
      '<?xml version="1.0" encoding="UTF-8"?>\n'
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + urls + "\n</urlset>\n")

write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: " + SITE_URL + "/sitemap.xml\n")
