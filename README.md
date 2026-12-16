# Personal Website

My personal portfolio website, built with Next.js, React and Tailwind CSS. It presents who I am, my experience, my software projects and my graphic design work, and lets visitors download my CV or contact me through a protected form.

**Live site:** https://portfolyowebsite-wine.vercel.app/

## Features

- **Pages:** home, about (`/hakkimda`), experience (`/deneyim`), projects (`/projeler`), designs (`/tasarimlar`) and contact (`/iletisim`). The old English paths `/about` and `/contact` redirect to the new ones.
- **Two languages:** Turkish and English, switched with a toggle; the choice is remembered in the browser.
- **Light and dark theme** with `next-themes`.
- **Design gallery** with posters, badges and event visuals I designed.
- **Animations** with Framer Motion: fade-ins, a scrolling marquee of the technologies I use and a dotted background pattern.
- **CV download** in Turkish and English (PDF). The CV is generated as an ATS-friendly Word file by a Python script (`cv/build_cv.py`).
- **Contact form** that sends email through [Resend](https://resend.com), protected by Google reCAPTCHA v2, input validation and a simple per-IP rate limit.
- **Security headers:** a strict Content Security Policy, HSTS, `X-Frame-Options`, `Referrer-Policy` and `Permissions-Policy` (see `next.config.ts`).

## Tech stack

Next.js 16 (App Router) · React 19 · TypeScript · Tailwind CSS 4 · Framer Motion · next-themes · Resend · reCAPTCHA v2 · Vercel

## Project structure

```
app/            pages (App Router) and the contact API route (app/api/contact)
components/     navigation, footer, theme and language toggles, galleries, contact form
components/ui/  small animation components (blur fade, marquee, dot pattern)
lib/content.ts  all site text in Turkish and English
cv/             CV generator script and the generated Word files
public/         images, technology icons, design work and the CV PDFs
```

## Running locally

1. Install the dependencies:

   ```bash
   npm install
   ```

2. Copy `.env.example` to `.env.local` and fill in the keys:

   | Variable | Purpose |
   |---|---|
   | `NEXT_PUBLIC_RECAPTCHA_SITE_KEY` | reCAPTCHA v2 site key (checkbox) |
   | `RECAPTCHA_SECRET_KEY` | reCAPTCHA v2 secret key |
   | `RESEND_API_KEY` | Resend API key for sending contact emails |

3. Start the development server and open http://localhost:3000:

   ```bash
   npm run dev
   ```

To regenerate the CV files, run `python cv/build_cv.py` (requires `python-docx`).

## License

Copyright (c) 2026 Tuna Parlak. All rights reserved. The source code is public for viewing only and may not be used, copied, modified or distributed without written permission; see [LICENSE](LICENSE) for details, including the notice for starter code from create-next-app.
