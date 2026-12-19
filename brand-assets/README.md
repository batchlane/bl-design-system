# Batchlane brand asset library (DRAFT for Founder approval)

**Logo update, 19 Dec 2026:** the Founder approved **C1 (Interlocking Trade Mark)** for Batchlane UAE and Batchlane India. C1 replaces the old factory+box mark everywhere in this library. BL Catalog is unchanged.

Reusable assets for **BL Catalog**, **Batchlane UAE** and **Batchlane India**, for X, Instagram, Facebook, LinkedIn, WhatsApp Status, banners, decks and docs.
Nothing here has been posted, scheduled or uploaded anywhere. All files are drafts.

## Folder layout

    brand-assets/
      README.md
      shared-base.css          base styles shared by all templates (tokens are CSS variables per product)
      build.py, _lib.py        rebuild all templates + PNG renders (python3 build.py)
      make_sheets.py           rebuild the 3 contact sheets
      icons/                   18 outline SVG icons, 24px, stroke=currentColor
      logos/                   C1 mark sources (c1-uae.svg, c1-india.svg), wordmark generator (outline.py, make_wordmarks.py, c1_marks.py); archive-factory-box/ holds the retired factory+box PNGs (not used by any build)
      bl-catalog/              wordmarks, avatar, banners/, templates/, renders/
      batchlane-uae/           same kit + mark.svg (avatar colours), mark-light.svg, mark-dark.svg (C1)
      batchlane-india/         same kit + mark.svg (avatar colours), mark-light.svg, mark-dark.svg (C1)
      previews/                bl-catalog-sheet.png, batchlane-uae-sheet.png, batchlane-india-sheet.png (1600x1100)

## Inventory

| Product | Wordmarks | Avatar | Banners | Templates (HTML) | Renders (PNG) |
|---|---|---|---|---|---|
| bl-catalog | wordmark-light.svg, wordmark-dark.svg | avatar-1024.png | x-header-1500x500, linkedin-banner-1584x396, facebook-cover-820x312 | 9 | ui-spotlight 1080x1080 + 1080x1920, workflow 1080x1080 + 1600x900, carousel-slide 1080x1080 |
| batchlane-uae | wordmark-light.svg, wordmark-dark.svg | avatar-1024.png | same 3 | 11 | marketplace-spotlight 1080x1080 + 1080x1920, workflow 1080x1080 + 1600x900 + 1080x1920, carousel-slide 1080x1080 |
| batchlane-india | wordmark-light.svg, wordmark-dark.svg | avatar-1024.png | same 3 | 11 | same as UAE |

Icons (18): arrow-right, catalog, check-circle, globe, invoice, layers, offline, pdf, phone, search, share, shield, sync, tag, team, truck, whatsapp, zap.

## Brand tokens

### BL Catalog
| Role | Look A (marketing frames) | Look B VR-0 (inside phone UI mockups) |
|---|---|---|
| Background | #F6F1EC | #FAF9F6 |
| Accent | #C65D3B | #C2542E |
| Ink | #2B2B2B | #241F19 |
| Status | - | Ready #2C6138, Low stock #7A5312 |
| Font | Inter | Inter |

Source: BL-design-system.md (verified). Tagline: "Your catalog, ready to share." Neutral wording only. The app icon is used unmodified (logos/bl-catalog-app-icon.svg and the avatar).

### Batchlane UAE (Look C)
| Role | Colour |
|---|---|
| Background | #F8FAFC |
| Ink | #0F172A |
| Muted | #475569 |
| Border | #E2E8F0 |
| Accent (emerald) | #047857, dark #065F46, soft #ECFDF5 |
| Font | Geist |

Source: BL-design-system.md (verified). Wordmark "Batchlane" plus the C1 Interlocking Trade Mark (mint #6EE7B7 + white on emerald #047857; on light backgrounds #34D399 + #047857). Domain batchlane.ae. Currency AED.

### Batchlane India
| Role | Colour | Status |
|---|---|---|
| Background | #F8FAFC | Verified in repo tokens (shared light theme) |
| Ink | #0F172A | Verified (shared light theme) |
| Muted | #475569 | Verified (shared light theme) |
| Border | #E2E8F0 | Verified (shared light theme) |
| Accent | #2563EB (blue) | Verified in the design-token colours used by batchlane-india-platform |
| Brand / logo | #1A2B4A (navy) | Verified in repo tokens and public/brand/batchlane-logo.svg |
| Accent soft | #EFF6FF | AI choice: light tint of #2563EB for chips (not a named repo token) |
| Font | Geist | Verified (layout.tsx, globals.css) |
| Name | "Batchlane India", badge "India" | Verified (fallback-registry.ts) |
| Domain | batchlane.co.in | From earlier research; the live site returned a Vercel security checkpoint, so not re-confirmed live |
| Currency | INR (rupee sign) | Verified in messages/en.json |

India mark: C1 in blue #3B82F6 + white on navy #1A2B4A; on light backgrounds #2563EB + #1A2B4A. India does not use the UAE emerald. It uses the shared slate base with a blue accent and the navy brand mark.

## What each template is for
- **UI / marketplace spotlight** (1080x1080, 1080x1920): product UI mockup. Catalog shows the phone app; UAE and India show a buyer-web browser card. Sample rows, amounts and statuses are illustrative and labelled as such.
- **3-step workflow** (1080x1080, 1600x900, plus 1080x1920 for UAE and India): numbered steps with icons and mini UI chips.
- **Carousel slide** (1080x1080): numbered badge, headline, UI detail, footer and page dots.
- **Banners**: X header, LinkedIn banner, Facebook cover.
- **Story safe zones**: all 1080x1920 frames keep content between y=250 and y=1670 (checked: content starts at y 270 or lower and ends by y 1648).

## How to reuse
- **Icons:** inline the SVG or use an img tag. Set the CSS color on the parent to terracotta #C65D3B, emerald #047857 or blue #2563EB; the strokes use currentColor.
- **Marks:** batchlane-uae/mark.svg and batchlane-india/mark.svg are the C1 mark in avatar colours (place on the brand tile). mark-light.svg is for light backgrounds, mark-dark.svg for dark backgrounds. All are pure vector paths on a 64x64 grid.
- **Wordmarks:** wordmark-light.svg is for light backgrounds, wordmark-dark.svg for dark backgrounds. Text is converted to outlines, so no font is needed.
- **Templates:** each templates/*.html is self-contained with inline CSS. Edit the text, then render:
  google-chrome --headless --hide-scrollbars --window-size=W,H --screenshot=out.png file:///workspace/brand-assets/PRODUCT/templates/NAME.html
  Or rebuild everything with: python3 build.py
- **Avatars:** 1024x1024. Platforms crop to a circle; the marks sit inside the central safe area.

## Verified vs assumed
- Verified: BL Catalog and UAE tokens (design system doc); India accent #2563EB, brand #1A2B4A, Geist, name, rupee usage and product focus (requirements and quotes, MOQ and pricing negotiation, enquiries and deals) from the batchlane-india-platform repo.
- Assumed / AI choice: India #EFF6FF soft tint; India domain batchlane.co.in (not re-confirmed live); all illustrative sample items, prices and statuses in mockups (Lot A/B/C placeholders, labelled "Illustrative").
- Copy: marketplace headlines ("Wholesale marketplace for the UAE", "Find manufacturers and wholesalers in India") follow the products' own site wording.

## Figma
- C1 marks and lockups for Batchlane UAE and India: [Batchlane Brand Marks — C1 (UAE & India)](https://www.figma.com/design/cZsRLrO7PmvCuvQfLCc8l8)
