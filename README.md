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

[How to use](#-how-to-use) · [Embed](#-embed-it-in-your-profile) · [Customize](#-customize) · [GitHub tips](#-github-tips) · [The prompt](#-the-prompt) · [Türkçe](#-türkçe)

</div>

---

## ✨ What you get

| | |
| --- | --- |
| **Left** | ASCII portrait that reveals line by line, floats, and shifts through a gradient |
| **Right** | Terminal window: greeting, your name, typing role carousel, info rows, glowing skill pills, social links |
| **Background** | Drifting radial glows, noise, particles, scanline, glass reflection, border shimmer |
| **Output** | `dark.svg` + `light.svg` with identical layout, palettes tuned for GitHub's themes |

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
  <source media="(prefers-color-scheme: dark)" srcset="dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="light.svg">
  <img src="dark.svg" alt="Your name — your role" width="100%">
</picture>
```

GitHub picks the file that matches the visitor's theme.

## 🎛️ Customize

| Placeholder in the prompt | Replace with |
| --- | --- |
| `{NAME}` / "I'm {NAME}" | your name or handle |
| role list (*Frontend Engineer*, …) | 3–5 short phrases; they type one after another |
| Location · Education · Current Focus · Portfolio · Email | your details — or drop the ones you don't want public |
| skill pills | 6–12 tools you actually use |
| social icons | your links |
| accent gradient | three hex colors; keep good contrast on both themes |

## 🛠️ GitHub tips

- **SVG in a README is shown as an image.** Animations play, but there is **no interaction**: hover
  effects and links inside the SVG won't work. Put clickable links in Markdown below the banner.
- **No external fonts** load inside an SVG image. Use system font stacks
  (`ui-monospace, Consolas, …`, `-apple-system, Segoe UI, …`).
- **No scripts.** Everything must be SVG/SMIL (or CSS) animation — exactly what the prompt asks for.
- **Keep it light.** The example here is ~35 KB per theme; very large SVGs load slowly on profile pages.
- **Privacy:** an e-mail or city in the banner is public and easy to scrape. Use a contact page or
  leave those rows out.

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
Hover effect:
pill slightly enlarges
glow increases
Bottom:
Social icons
GitHub
LinkedIn
Twitter
Portfolio
Minimal glowing icons.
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
Generate TWO separate SVG files:
1. dark.svg
2. light.svg
Both should have identical layout and animations while only changing the color palette to suit
dark and light GitHub themes.
```

<details>
<summary><b>How the example banner was made</b></summary>

`assets/example-dark.svg` and `assets/example-light.svg` were built by following the prompt's
spec (layout, palettes, SMIL-only animations) with placeholder details. The script that writes
them is in [`tools/generate_example.py`](tools/generate_example.py) — run
`python tools/generate_example.py` from the repo root to regenerate.
</details>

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
efektleri çalışmaz. Banner'a e-posta ya da şehir yazarsan herkese açık olur.
</details>
