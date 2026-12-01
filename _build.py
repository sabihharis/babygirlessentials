"""The Finds Nest website builder.

Run:  python3 _build.py   (inside this folder) -> writes the .html pages.
Edit text here, not in the .html files. Files starting with "_" are not published by GitHub Pages.
"""
from pathlib import Path

SITE = "The Finds Nest"
DOMAIN = "thefindsnest.com"
EMAIL = "hello@thefindsnest.com"
BABY_PIN = "https://www.pinterest.com/babygirlessentials/"
HOME_PIN = "https://www.pinterest.com/theprettyhomefinds/"
UPDATED = "December 1, 2026"
YEAR = "2026"

OUT = Path(__file__).resolve().parent

LOGO = """<svg viewBox="0 0 64 64" aria-hidden="true">
  <ellipse cx="32" cy="40" rx="24" ry="13" fill="#d9b994"/>
  <path d="M9 38c8 6 38 6 46 0" stroke="#a9805a" stroke-width="2.4" fill="none" stroke-linecap="round"/>
  <path d="M12 44c9 5 31 5 40 0" stroke="#a9805a" stroke-width="2" fill="none" stroke-linecap="round"/>
  <circle cx="24" cy="31" r="7.5" fill="#f6dfe0"/><circle cx="34" cy="29" r="8" fill="#fffdf9" stroke="#e8ddd0"/>
  <circle cx="43" cy="32" r="7" fill="#e3e8dc"/>
  <path d="M32 12c2 4 6 5 9 3-1 4-5 7-9 6" fill="#7f8f6e"/>
</svg>"""

FONTS = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500&family=Nunito:wght@400;600;700;800&display=swap" rel="stylesheet">"""

DISCLOSURE = ("As an Amazon Associate we earn from qualifying purchases. Some links on our site and pins are "
              "affiliate links: if you buy through them we may earn a small commission, at no extra cost to you.")


def page(name, title, desc, body, active=""):
    def nav(href, label, cls=""):
        on = " on" if href == active else ""
        return f'<a class="{cls}{on}" href="{href}">{label}</a>'
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://{DOMAIN}/{'' if name == 'index.html' else name}">
<link rel="canonical" href="https://{DOMAIN}/{'' if name == 'index.html' else name}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🪺</text></svg>">
<meta name="p:domain_verify" content="0c79af6e38ccbfcae03c8a4640645dd6"/>
<meta name="p:domain_verify" content="1bb4006e05b46ed413b7b32a2ae8dca3"/>
{FONTS}
<link rel="stylesheet" href="style.css">
</head>
<body>
<nav class="nav">
  <div class="container">
    <a class="brand" href="index.html">{LOGO}{SITE}</a>
    <div class="nav-links">
      {nav("index.html#collections", "Collections", "hide-sm ")}
      {nav("about.html", "About")}
      {nav("contact.html", "Contact")}
    </div>
  </div>
</nav>
{body}
<footer>
  <div class="container">
    <div>
      <a class="brand" href="index.html">{LOGO}{SITE}</a>
      <p class="disc">{DISCLOSURE}</p>
    </div>
    <div class="links">
      <a href="about.html">About</a>
      <a href="contact.html">Contact</a>
      <a href="privacy-policy.html">Privacy Policy</a>
      <a href="terms.html">Terms</a>
      <a href="{HOME_PIN}" target="_blank" rel="noopener">Pretty Home Finds</a>
      <a href="{BABY_PIN}" target="_blank" rel="noopener">Baby Girl Essentials</a>
    </div>
    <p class="copy">© {YEAR} {SITE} · {DOMAIN} · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</footer>
</body>
</html>
"""
    (OUT / name).write_text(html, encoding="utf-8")


HERO_ART = """<svg viewBox="0 0 360 300" role="img" aria-label="Pins of home and baby finds">
  <rect x="12" y="20" width="150" height="190" rx="18" fill="#efe4d6"/>
  <rect x="26" y="34" width="122" height="120" rx="12" fill="#fffdf9"/>
  <rect x="52" y="70" width="70" height="60" rx="8" fill="#d9b994"/><rect x="60" y="58" width="54" height="14" rx="4" fill="#b96a4b"/>
  <rect x="26" y="166" width="90" height="10" rx="5" fill="#b96a4b"/><rect x="26" y="184" width="60" height="8" rx="4" fill="#cdbba8"/>
  <rect x="186" y="6" width="160" height="140" rx="18" fill="#f6dfe0"/>
  <circle cx="266" cy="66" r="34" fill="#fffdf9"/><path d="M248 66c6-10 30-10 36 0-6 10-30 10-36 0z" fill="#e7a8ad"/><circle cx="266" cy="66" r="6" fill="#c97a80"/>
  <rect x="204" y="114" width="96" height="10" rx="5" fill="#c97a80"/>
  <rect x="186" y="160" width="160" height="130" rx="18" fill="#e3e8dc"/>
  <path d="M232 260c0-40 14-70 34-70s34 30 34 70z" fill="#fffdf9"/><path d="M266 196c-6-18 4-32 18-36-2 14-8 26-18 36z" fill="#7f8f6e"/>
  <rect x="12" y="224" width="150" height="66" rx="18" fill="#fffdf9" stroke="#e8ddd0"/>
  <text x="30" y="254" font-family="Georgia, serif" font-size="18" fill="#3a2f2a">Found it,</text>
  <text x="30" y="276" font-family="Georgia, serif" font-size="18" font-style="italic" fill="#b96a4b">loved it.</text>
</svg>"""

INDEX = f"""
<header class="hero">
  <div class="container">
    <div>
      <span class="eyebrow">Hand-picked Amazon finds · New pins daily</span>
      <h1>Pretty, practical finds for your <em>home</em> and little ones</h1>
      <p class="lead">{SITE} is a small, Pinterest-first brand. We browse thousands of products and share only the
        clever, cozy and beautiful ones, so you can find what you need in minutes.</p>
      <div class="hero-cta">
        <a class="btn btn-main" href="#collections">See our collections</a>
        <a class="btn btn-ghost" href="about.html">How we choose</a>
      </div>
    </div>
    <div class="hero-art">{HERO_ART}</div>
  </div>
</header>

<section id="collections" class="white">
  <div class="container">
    <div class="head">
      <span class="kicker">Our collections</span>
      <h2>Two Pinterest accounts, one cozy nest</h2>
      <p>Follow the one that fits you, or both.</p>
    </div>
    <div class="cards">
      <a class="card" href="{HOME_PIN}" target="_blank" rel="noopener">
        <span class="tag">Home</span>
        <h3>Pretty Home Finds</h3>
        <p>Amazon home finds that make everyday life easier and every room a little prettier.</p>
        <ul><li>Kitchen gadgets &amp; coffee bar ideas</li><li>Pantry, fridge &amp; bathroom organization</li>
          <li>Cozy decor, bedroom &amp; seasonal decor</li><li>Gift ideas for her</li></ul>
        <span class="go">Follow on Pinterest →</span>
      </a>
      <a class="card baby" href="{BABY_PIN}" target="_blank" rel="noopener">
        <span class="tag">Baby</span>
        <h3>Baby Girl Essentials</h3>
        <p>Sweet, useful finds for baby girls and the moms who love them.</p>
        <ul><li>Baby girl must-haves &amp; outfits</li><li>Nursery ideas</li>
          <li>Baby shower &amp; new mom gifts</li><li>Toddler toys &amp; holiday favorites</li></ul>
        <span class="go">Follow on Pinterest →</span>
      </a>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="head">
      <span class="kicker">How we pick</span>
      <h2>Less scrolling, better finds</h2>
    </div>
    <div class="features">
      <div class="feature"><div class="ic">⭐</div><h3>Loved by real buyers</h3>
        <p>We look for products with strong, consistent customer reviews.</p></div>
      <div class="feature"><div class="ic">🌿</div><h3>Pretty and useful</h3>
        <p>Every find has to solve a real problem or make a space feel nicer.</p></div>
      <div class="feature"><div class="ic">🗓️</div><h3>Fresh every season</h3>
        <p>Holiday decor, spring cleaning, back to school: ideas that fit the moment.</p></div>
    </div>
  </div>
</section>

<section class="white">
  <div class="container">
    <div class="band">
      <div><h2>Questions or ideas?</h2><p>We read every message. Say hello any time.</p></div>
      <a class="btn" href="contact.html">Contact us</a>
    </div>
  </div>
</section>
"""

ABOUT = f"""
<header class="page-head"><div class="container"><span class="kicker">About</span>
  <h1>About {SITE}</h1><p>Small brand, carefully chosen finds.</p></div></header>
<main class="container"><article class="doc">
  <h2>Who we are</h2>
  <p>{SITE} is an independent, Pinterest-first curation brand. We run two Pinterest accounts:
    <a href="{HOME_PIN}">Pretty Home Finds</a> (home, kitchen, organization and cozy decor) and
    <a href="{BABY_PIN}">Baby Girl Essentials</a> (baby girl products, nursery ideas and gifts for new moms).
    Our audience is mainly shoppers in the United States.</p>
  <h2>What we do</h2>
  <p>We research products on Amazon, read the reviews, and design our own pins for the ones we would happily
    recommend to a friend. Each pin is reviewed and chosen by a person before it is published.</p>
  <h2>How we choose products</h2>
  <ul>
    <li>Strong, consistent customer reviews</li>
    <li>Clear photos and honest product details</li>
    <li>Useful, good-looking and fairly priced</li>
    <li>No medical or exaggerated claims in our pins</li>
  </ul>
  <h2>How we earn</h2>
  <p>{DISCLOSURE} This helps keep our boards free. Prices and availability are set by Amazon and can change.</p>
  <h2>Get in touch</h2>
  <p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> or visit our <a href="contact.html">contact page</a>.</p>
</article></main>
"""

CONTACT = f"""
<header class="page-head"><div class="container"><span class="kicker">Contact</span>
  <h1>Say hello</h1><p>Questions, product suggestions or partnership ideas are welcome.</p></div></header>
<main class="container"><article class="doc">
  <div class="contact-box"><b>Email:</b> <a href="mailto:{EMAIL}">{EMAIL}</a><br>
    We usually reply within 2 business days.</div>
  <h2>On Pinterest</h2>
  <p>You can also message us on <a href="{HOME_PIN}">Pretty Home Finds</a> or
    <a href="{BABY_PIN}">Baby Girl Essentials</a>.</p>
  <h2>Order questions</h2>
  <p>We do not sell products ourselves. For orders, shipping, returns or refunds, please contact Amazon or the
    seller directly from your Amazon account.</p>
  <h2>Privacy requests</h2>
  <p>To ask about your data, email us with the subject "Privacy". See our <a href="privacy-policy.html">Privacy Policy</a>.</p>
</article></main>
"""

PRIVACY = f"""
<header class="page-head"><div class="container"><span class="kicker">Legal</span>
  <h1>Privacy Policy</h1><p>Last updated: {UPDATED}</p></div></header>
<main class="container"><article class="doc">
  <p>{SITE} ("we", "us") runs the website {DOMAIN} and the Pinterest accounts
    <a href="{HOME_PIN}">Pretty Home Finds</a> and <a href="{BABY_PIN}">Baby Girl Essentials</a>.
    This policy explains what information we handle and how.</p>

  <h2>Our Pinterest app</h2>
  <p>We use a small private tool, connected to the Pinterest API, to publish and schedule pins on our own
    Pinterest business accounts. A person on our team reviews and selects every pin before it is published;
    the tool does not post anything automatically on its own, and it is not offered to other users.</p>
  <ul>
    <li><b>What it accesses:</b> only our own accounts' profile, boards and pins, with the permissions we grant
      when we connect it.</li>
    <li><b>What it does not do:</b> it does not read, collect, store, sell or share data about other Pinterest
      users, and it does not follow, save, like or comment on other people's content.</li>
    <li><b>Where data is kept:</b> access tokens and pin drafts are stored only on our own computer, not on a
      server, and are never shared with anyone.</li>
    <li><b>Removing access:</b> we can disconnect the app at any time in Pinterest settings, and we delete the
      stored tokens when we stop using it.</li>
  </ul>

  <h2>Information we collect on this website</h2>
  <p>This website has no accounts, forms or tracking cookies, and we do not run analytics on it. Our host
    (GitHub Pages) may log basic technical data such as IP address and browser type for security and
    performance. If you email us, we use your email address and message only to reply to you.</p>

  <h2>Affiliate links</h2>
  <p>{DISCLOSURE} When you click an Amazon link, Amazon may use cookies under its own privacy policy.</p>

  <h2>Third-party websites</h2>
  <p>Our pins and pages link to other sites such as Amazon and Pinterest. Their own privacy policies apply.</p>

  <h2>Children</h2>
  <p>Our content is for adults (parents, homeowners and gift buyers). We do not knowingly collect information
    from children under 13.</p>

  <h2>Your choices</h2>
  <p>You can ask us to delete any email you sent us, or ask what information we hold about you, by writing to
    <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

  <h2>Changes</h2>
  <p>We may update this policy. The date at the top shows the latest version.</p>

  <h2>Contact</h2>
  <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</article></main>
"""

TERMS = f"""
<header class="page-head"><div class="container"><span class="kicker">Legal</span>
  <h1>Terms of Use</h1><p>Last updated: {UPDATED}</p></div></header>
<main class="container"><article class="doc">
  <h2>About these terms</h2>
  <p>By using {DOMAIN} or our Pinterest content you agree to these terms. If you do not agree, please do not use them.</p>
  <h2>Our content</h2>
  <p>Our pins, pin designs and website text are for general information and inspiration only. Product details,
    prices and availability come from the seller and can change at any time. Always check the product page
    before you buy.</p>
  <h2>Affiliate disclosure</h2>
  <p>{DISCLOSURE}</p>
  <h2>We are not the seller</h2>
  <p>We do not sell, ship or support any product. Purchases are made with Amazon or the third-party seller,
    under their terms. Questions about orders, returns, warranties or safety should go to them.</p>
  <h2>No warranty</h2>
  <p>We share products in good faith but cannot guarantee that a product will suit your needs. Our content is
    provided "as is", and to the extent allowed by law we are not liable for losses from using it.</p>
  <h2>Intellectual property</h2>
  <p>Our pin designs and text belong to {SITE}. Product names, photos and trademarks belong to their owners.
    You may save and share our pins on Pinterest as normal.</p>
  <h2>Changes</h2>
  <p>We may update these terms. The date at the top shows the latest version.</p>
  <h2>Contact</h2>
  <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</article></main>
"""

NOTFOUND = """
<header class="page-head"><div class="container"><span class="kicker">404</span>
  <h1>This page flew the nest</h1><p><a href="index.html">Back to the home page</a></p></div></header>
"""

page("index.html", f"{SITE} | Amazon Home Finds & Baby Girl Essentials",
     "Hand-picked Amazon finds for your home and little ones, from the creators of Pretty Home Finds and Baby Girl Essentials on Pinterest.",
     INDEX)
page("about.html", f"About | {SITE}", f"Who we are and how {SITE} chooses products.", ABOUT, "about.html")
page("contact.html", f"Contact | {SITE}", f"Contact {SITE}.", CONTACT, "contact.html")
page("privacy-policy.html", f"Privacy Policy | {SITE}", f"Privacy policy for {SITE} and our Pinterest publishing app.", PRIVACY)
page("terms.html", f"Terms of Use | {SITE}", f"Terms of use for {SITE}.", TERMS)
page("404.html", f"Page not found | {SITE}", "Page not found.", NOTFOUND)
(OUT / "CNAME").write_text(DOMAIN + "\n")
print("Website bana di:", ", ".join(sorted(p.name for p in OUT.glob("*.html"))))
