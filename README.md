<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/example-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/example-light.svg">
  <img src="assets/example-dark.svg" alt="Example hero banner made from this prompt: ASCII portrait on the left, animated terminal profile on the right" width="100%">
</picture>

<sub>↑ example output of the prompt below — pure SVG, SMIL animations, placeholder identity. It switches with your GitHub theme.</sub>

# SVG Hero Banner — Master Prompt

**One prompt → a premium, fully animated GitHub profile header in pure SVG.**
No JavaScript, no images, no build step. Dark + light versions.

![pure svg](https://img.shields.io/badge/pure-SVG-7C3AED?style=flat-square&labelColor=030712)
![smil](https://img.shields.io/badge/animations-SMIL-22D3EE?style=flat-square&labelColor=030712)
![no js](https://img.shields.io/badge/JavaScript-none-10B981?style=flat-square&labelColor=030712)
![themes](https://img.shields.io/badge/themes-dark%20%2B%20light-94A3B8?style=flat-square&labelColor=030712)

[How to use](#-how-to-use) · [Embed](#-embed-it-in-your-profile) · [Customize](#-customize) · [GitHub tips](#-github-tips) · [The prompt](#-the-prompt) · [Lessons](#-lessons-from-a-real-build) · [Türkçe](#-türkçe)

</div>

---

## ✨ What you get

| | |
| --- | --- |
| **Left** | ASCII portrait that reveals line by line, floats, and shifts through a gradient |
| **Right** | Terminal window: greeting, your name, typing role carousel, info rows, glowing skill pills |
| **Background** | Drifting radial glows, noise, particles, scanline, glass reflection, border shimmer |
| **Output** | `dark.svg` + `light.svg` with identical layout, palettes tuned for GitHub's themes, plus one-column `-mobile` versions for phones |

## 🚀 How to use

1. Copy [the prompt](#-the-prompt) into your AI coding assistant (Claude, ChatGPT, Cursor, …).
2. Replace the placeholders with your own details — or ask the assistant to interview you first.
3. Save the two files it returns as `dark.svg` and `light.svg`, open them in a browser and iterate
   ("slower typing", "fewer particles", "my palette") until it feels right.

> Tip: ask for the output as **files**, not pasted into chat — long SVGs get truncated in chat replies.

## 🧩 Embed it in your profile

Put both files in your profile repo (`<your-username>/<your-username>`) and add this to its `README.md`:

```html
<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="dark-mobile.svg">
  <source media="(max-width: 640px)" srcset="light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="light.svg">
  <img src="dark.svg" alt="Your name — your role" width="100%">
</picture>
```

GitHub picks the file that matches the visitor's theme, and the one-column version on screens
under 640 px. The profile README only shows if the `<your-username>/<your-username>` repo is
**public**.

## 🎨 Customize

| Placeholder in the prompt | Replace with |
| --- | --- |
| `{NAME}` / "I'm {NAME}" | your name or handle |
| role list (*Frontend Engineer*, …) | 3–5 short phrases; they type one after another |
| Location · Education · Current Focus · Portfolio · Email | your details — or drop the ones you don't want public |
| skill pills | 6–12 tools you actually use |
| links | badges under the banner in your README (links inside the SVG can't be clicked) |
| accent gradient | three hex colors; keep good contrast on both themes |

## 🧰 GitHub tips

- **SVG in a README is shown as an image.** Animations play, but there is **no interaction**: hover
  effects and links inside the SVG won't work. Put clickable links in Markdown below the banner.
- **No external fonts** load inside an SVG image. A system font stack works but looks different on
  every machine; for an exact look, convert the text to vector paths (fontTools + HarfBuzz) and keep
  only the ASCII art as monospace `<text>`.
- **Phones:** a wide banner shrinks to ~360 px and its text becomes unreadable. Ship a one-column
  variant and choose it with a `max-width` media query (see the snippet above).
- **No scripts.** Everything must be SVG/SMIL (or CSS) animation — exactly what the prompt asks for.
- **Keep it light.** The example here is ~35 KB per theme; very large SVGs load slowly on profile pages.
- **Privacy:** an e-mail or city in the banner is public and easy to scrape. Use a contact page or
  leave those rows out. Keep personal data out of every commit, too: after a history rewrite GitHub
  still serves the old commits by SHA until GitHub Support purges them.

## 📜 The prompt

```text
Master prompt
Create a premium GitHub Profile README hero banner entirely in pure SVG.
The output MUST be responsive, optimized for GitHub, and look exactly like a high-end
developer profile.
========================
GENERAL LAYOUT
========================
Canvas:
- 1180 × 610
- Rounded corners
- Modern spacing
- Perfect alignment
Split into two sections.
LEFT SIDE
Occupies around 38%.
Contains:
• Large animated ASCII portrait.
The ASCII should:
- reveal line-by-line
- have typing animation
- include scanline effect
- glowing gradient
- cursor blink
- cyber terminal feeling
ASCII uses gradient colors instead of plain text.
Gradient slowly shifts between colors.
ASCII should slightly float.
RIGHT SIDE
Professional terminal window.
Include:
Greeting
Hi 👋
I'm {NAME}
Animated typing text
Example:
Frontend Engineer
Full Stack Developer
Open Source Contributor
UI Engineer
AI Enthusiast
Each phrase types character-by-character.
Below that:
Location
Education
Current Focus
Portfolio
Email
Each item reveals sequentially.
Then:
Skills section
Display glowing pills.
Examples
React
Next.js
Node.js
TypeScript
Tailwind
Python
Docker
Postgres
AWS
Git
Figma
Pills animate in one by one and pulse softly.
No hover effects: GitHub shows the SVG through <img>, so it never receives the mouse.
Lay pills out from measured text widths and split them into balanced rows; never let one pill sit
alone on the last row.
Bottom:
A short prompt line such as "$ links ↓".
Do NOT draw social icons or links inside the SVG: nothing inside an <img> can be clicked.
The real links go in the README, under the banner, as Markdown or badges.
========================
ANIMATIONS
========================
Everything must animate.
ASCII
Reveal line-by-line
Gradient moves continuously
Typing cursor blinks
Terminal
Typing animation
Sequential reveal
Cursor blinking
Background
Floating radial gradients
Noise texture
Moving scanline
Tiny animated particles
Glass reflection
Border shimmer
Subtle floating glow
Nothing should feel static.
========================
VISUAL STYLE
========================
Glassmorphism
Background blur
Soft reflections
Rounded corners
Thin glowing borders
Modern premium UI
Depth using shadows
No flat colors.
Everything should feel like Apple + Linear + Vercel.
========================
DARK MODE
========================
Background
#030712
Panels
#0F172A
Border
rgba(255,255,255,.08)
Text
#F8FAFC
Muted text
#94A3B8
Accent Gradient
#7C3AED
↓
#22D3EE
↓
#10B981
ASCII
Animated cyan-purple gradient.
Glow
cyan + violet.
Background glow
Blue
Purple
Emerald
Very subtle.
========================
LIGHT MODE
========================
Background
#FFFFFF
Panels
#F8FAFC
Border
rgba(15,23,42,.08)
Primary text
#0F172A
Secondary text
#475569
Accent Gradient
#2563EB
↓
#06B6D4
↓
#10B981
ASCII
Blue → Cyan gradient.
Glow should be softer than dark mode.
Background
Very subtle radial gradients.
Soft shadows.
Glass effect remains.
========================
SVG REQUIREMENTS
========================
Use ONLY
linearGradient
radialGradient
filter
mask
clipPath
animate
animateTransform
animateMotion
No JavaScript.
Everything must be SMIL animations.
GitHub compatible.
========================
GITHUB REALITY (read before drawing anything)
========================
GitHub renders README images through <img> behind its image proxy. Inside <img>:
- Web fonts and any external file do not load. A font-family list only picks the viewer's own
  installed fonts, so the same SVG looks different on every machine. Convert display text (name,
  roles, info, pills) to vector <path> outlines from an open-licence font (for example with
  fontTools + HarfBuzz).
- Keep the ASCII portrait as <text> in a generic monospace stack: any monospace font keeps the
  columns aligned, and outlining ~1,500 glyphs would bloat the file. Set font-variant-ligatures:none.
- SMIL animations (animate, animateTransform) do run. Hover, clicks and links do not.
- Typing effect: animate the width of a clipPath rect whose x starts exactly at the first glyph of
  the text, and move the cursor with the same keyTimes. A clip that starts later cuts off letters.
- A gradient across many <text> lines needs gradientUnits="userSpaceOnUse"; with the default
  objectBoundingBox each line gets its own tiny gradient and the portrait looks one colour.
========================
ASCII PORTRAIT FROM A PHOTO
========================
- Generate it with a script from a local photo. Never commit the photo (add it to .gitignore).
- Cut out the plain backdrop first, then crop tightly to head and shoulders.
- Use a short ramp with clearly different densities, such as " .:-=+*#%@". Long 70-character
  ramps look like noise at small sizes.
- Add a light edge map so glasses, jaw and smile read.
- Make one ASCII file PER THEME. Glyphs are light on the dark theme, so there BRIGHT pixels get
  the dense glyphs; on the light theme DARK pixels do. One shared mapping turns one theme into a
  photo negative.
========================
PHONES
========================
A 1180-wide banner shrinks to about 360 px on a phone, and 15 px text becomes ~5 px. Also generate
a one-column, larger-type variant (about 720 wide) and pick it with <picture> media queries
(first matching <source> wins):
  (max-width: 640px) and (prefers-color-scheme: dark) -> dark-mobile.svg
  (max-width: 640px)                                  -> light-mobile.svg
  (prefers-color-scheme: dark)                        -> dark.svg
  (prefers-color-scheme: light)                       -> light.svg
========================
MICRO ANIMATIONS
========================
✔ Border shimmer
✔ Gradient movement
✔ Floating particles
✔ Typing cursor
✔ Scanline sweep
✔ Glow pulse
✔ Sequential reveal
✔ Floating ASCII
✔ Animated gradients
✔ Noise overlay
✔ Glass reflections
========================
QUALITY
========================
The SVG should look like a $500 GitHub profile header.
Extremely polished.
Minimal.
Elegant.
Modern.
Premium.
Pixel-perfect.
No cartoon style.
No unnecessary colors.
Everything should feel like GitHub + Vercel + Linear + Apple Design.
Generate FOUR SVG files:
1. dark.svg
2. light.svg
3. dark-mobile.svg
4. light-mobile.svg
Dark and light share layout and animations and differ only in palette (and in the ASCII file).
Also give the README snippet: the <picture> element above, then the real links as badges under it.
Before calling it done, open each file in a real browser after the animations finish, at desktop
width and at ~390 px, and check that nothing overlaps or gets cut off.
```

<details>
<summary><b>How the example banner was made</b></summary>

`assets/example-dark.svg` and `assets/example-light.svg` were built by following the prompt's
spec (layout, palettes, SMIL-only animations) with placeholder details. The script that writes
them is in [`tools/generate_example.py`](tools/generate_example.py) — run
`python tools/generate_example.py` from the repo root to regenerate.
</details>

## 🧪 Lessons from a real build

The prompt was used for [cemdenizexe's own profile banner](https://github.com/cemdenizexe/cemdenizexe),
and the first result had problems that are now written into the prompt. The scripts there
([`gen_banner.py`](https://github.com/cemdenizexe/cemdenizexe/blob/master/gen_banner.py),
[`make_ascii.py`](https://github.com/cemdenizexe/cemdenizexe/blob/master/make_ascii.py)) are a
working reference for outlined text, the per-theme ASCII portrait and the phone layout.

| What went wrong | Why | Fix now in the prompt |
| --- | --- | --- |
| Fonts looked different on every computer | `<img>` cannot load web fonts, so `font-family` falls back to whatever the viewer has | Outline display text to paths; keep only the ASCII as monospace `<text>` |
| The typing animation cut off the first letters | The clip rect started further right than the text | Start the clip at the text's x; move the cursor with the same timing |
| Social links did nothing | Nothing inside an `<img>` is clickable, and hover never fires | Links go under the banner as badges; no hover effects |
| The portrait was unreadable on the dark theme | One brightness mapping for both themes made the dark one a negative | One ASCII file per theme, a 10-step ramp, backdrop removed, edge map |
| The portrait looked one colour | Each `<text>` line got its own tiny gradient | `gradientUnits="userSpaceOnUse"` |
| Text was ~5 px on phones | The wide banner scales down to the phone's width | A one-column phone variant picked by `<picture>` media queries |
| The banner did not show on the profile | GitHub only shows the README of a **public** `username/username` repo | Make that repo public |

---

## 🇹🇷 Türkçe

<details>
<summary>Özeti aç</summary>

Bu repo, GitHub profilin için **tamamen SVG ile, JavaScript'siz, animasyonlu** bir başlık (hero
banner) ürettiren bir **master prompt** içeriyor. Prompt'u yapay zekâ asistanına yapıştır, yer
tutucuları kendi bilgilerinle değiştir, çıkan `dark.svg` ve `light.svg` dosyalarını profil
repona koy ve yukarıdaki `<picture>` kodunu README'ne ekle. Üstteki banner bu prompt'tan çıkan
örnek bir sonuçtur (isim ve bilgiler yer tutucudur).

Not: SVG, README'de resim olarak gösterilir; animasyon çalışır ama içindeki linkler ve hover
efektleri çalışmaz. Web fontları da yüklenmez; yazının her bilgisayarda aynı görünmesi için
vektöre çevir. Telefonda okunması için dar ekranlara tek sütunlu ayrı bir sürüm ver. Banner'a
e-posta ya da şehir yazarsan herkese açık olur. Profil README'si sadece `kullanıcıadı/kullanıcıadı`
reposu public ise görünür.
</details>
