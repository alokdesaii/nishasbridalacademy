# Stitches pages/*.html into full pages with the shared header/footer.
# Run: python3 build.py   (writes index.html, bridal.html, ... to this folder)
# ponytail: string templating, swap for a static-site generator if the site grows past ~15 pages
import pathlib, re

ROOT = pathlib.Path(__file__).parent
NAV = [("bridal.html", "Bridal"), ("portfolio.html", "Portfolio"), ("academy.html", "Academy"), ("about.html", "About"), ("contact.html", "Contact")]
WA = "https://wa.me/919892477399"

def layout(page, title, desc, body):
    links = "".join(f'<li><a href="{h}"{" aria-current=page" if h == page else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="img/emblem.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=6">
</head>
<body>
<header>
  <div class="wrap nav">
    <a href="index.html" class="brand"><img src="img/emblem.png" alt=""><span><b>Nisha Desai</b><small>Nisha's Bridal Academy</small></span></a>
    <ul class="menu">{links}</ul>
    <a href="contact.html" class="btn solid">Book Now</a>
    <details class="mnav"><summary>Menu</summary><ul><li><a href="index.html">Home</a></li>{links}</ul></details>
  </div>
</header>
<main>
{body}
</main>
<footer>
  <div class="wrap">
    <div class="cols">
      <div><img class="logo" src="img/logo.png" alt="Nisha's Bridal Academy, Makeup &amp; Hair"></div>
      <div><h4>Explore</h4><ul>{links}</ul></div>
      <div><h4>Contact</h4><ul><li><a href="tel:+919892477399">+91 98924 77399</a></li><li><a href="mailto:nishadesai.in@gmail.com">nishadesai.in@gmail.com</a></li><li><a href="https://www.instagram.com/nishasbridalacademy/" target="_blank" rel="noopener">Instagram</a></li></ul></div>
      <div><h4>Studio</h4><ul><li>Andheri, Mumbai</li><li>Maharashtra, India</li></ul></div>
    </div>
    <div class="base"><span>© 2026 Nisha's Bridal Academy</span><span>Bridal Makeup &amp; Hair · Since 1992</span></div>
  </div>
</footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.5 14.1c-.2.6-1.3 1.2-1.8 1.3-.5 0-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg></a>
</body>
</html>
"""

for src in sorted((ROOT / "pages").glob("*.html")):
    text = src.read_text()
    m = re.match(r"<!--\s*(.*?)\s*\|\s*(.*?)\s*-->\n", text)
    assert m, f"{src.name}: first line must be <!-- title | description -->"
    (ROOT / src.name).write_text(layout(src.name, m[1], m[2], text[m.end():]))
    print("built", src.name)
