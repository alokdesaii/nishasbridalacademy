<p align="center">
  <img src="img/logo.png" alt="Nisha's Bridal Academy" width="220">
</p>

<h1 align="center">Nisha's Bridal Academy</h1>

<p align="center">
  <em>Bridal makeup, hair &amp; professional training in Andheri, Mumbai.</em><br>
  30 years · 5,000+ brides · 10,000+ students
</p>

<p align="center">
  <a href="https://www.instagram.com/nishasbridalacademy/">Instagram</a> ·
  <a href="tel:+919892477399">+91 98924 77399</a>
</p>

---

<p align="center">
  <img src="img/hero.jpg" alt="Bridal look by Nisha Desai" width="32%">
  <img src="img/contact-bride.jpg" alt="Bride in red dupatta" width="32%">
  <img src="img/nisha-about.jpg" alt="Nisha Desai" width="32%">
</p>

## About

The official website of **Nisha Desai**, a bridal makeup artist and educator. It's a fast, static site with no frameworks or tracking, and nothing to maintain beyond HTML and CSS.

| Page | What's on it |
|---|---|
| **Home** | Hero, services, recent brides, academy, awards |
| **Bridal** | Bridal makeup and hair styling services |
| **Portfolio** | Bridal, reception and behind-the-scenes galleries |
| **Academy** | Courses and syllabi |
| **About** | Nisha's story, titles and honours |
| **Contact** | Enquiry form, delivered to email by [FormSubmit](https://formsubmit.co) |

## Project structure

```
pages/        Page content (edit these)
build.py      Wraps each page in the shared header, footer and WhatsApp button
*.html        Built pages (generated; don't edit directly)
style.css     All styles
img/          Photos and logo
```

## Run locally

Needs Python 3 only.

```bash
npm run dev
```

Then open http://localhost:8080.

## Making changes

1. Edit a file in `pages/`. Its first line holds the title and description: `<!-- Title | Description -->`.
2. Rebuild:
   ```bash
   python3 build.py
   ```
3. Commit **both** `pages/` and the built `*.html` files, then push. The host serves the built files.

**Tips**
- When replacing a photo, use a new filename so visitors don't see a cached old copy.
- After editing `style.css`, bump the `?v=` number in `build.py` for the same reason.

## Hosting

The site is plain static files and works on any static host, such as Cloudflare Pages, Netlify or GitHub Pages. Set no build command and use the repository root as the output directory.

---

<p align="center"><sub>© Nisha's Bridal Academy · Andheri, Mumbai</sub></p>
