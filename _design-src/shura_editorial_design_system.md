---
name: "Shura — Nuro Healing Theme"
description: "Modern, approachable mental health & therapy design system for Shura inspired by Nuro, pairing soft sky-blue and blush-rose gradients with deep royal cobalt, pill-shaped actions, and rounded editorial cards."
---

## Overview

Shura is a faith-centered mental healthcare sanctuary for Muslims, presented in a welcoming, modern therapy aesthetic inspired by Nuro. Soft periwinkle-blue and blush-rose gradients create a gentle, reassuring atmosphere, anchored by deep royal cobalt (`#002677` / `#143C9E`) for high-trust navigation, primary pill buttons, and clinician nameplates.

## Colors

The palette pairs crisp white and soft cloud surfaces (`#F7F9FE`) with deep royal cobalt (`#002677` / `#143C9E`) and warm blush rose (`#8F485C` / `#FFD9E0` / `#FCE7ED`) for alternating feature cards and trust badges.

- **Primary (`#002677` / `#143C9E`)**: Deep royal cobalt used for top utility bars, primary pill CTAs, active feature cards, therapist nameplates, and the footer.
- **Secondary (`#8F485C` / `#FFECEF`)**: Blush rose used for alternating feature cards, rating/trust badges, and warm highlights.
- **Surface (`#FFFFFF` / `#F7F9FE`)**: Crisp white and soft sky-tinted off-white surfaces.

```yaml
colors:
  primary: "#002677"
  on-primary: "#FFFFFF"
  primary-container: "#143C9E"
  on-primary-container: "#DCE1FF"
  secondary: "#8F485C"
  on-secondary: "#FFFFFF"
  secondary-container: "#FFD9E0"
  on-secondary-container: "#571B2F"
  tertiary: "#3758B9"
  on-tertiary: "#FFFFFF"
  tertiary-container: "#DCE1FF"
  on-tertiary-container: "#00164E"
  error: "#BA1A1A"
  on-error: "#FFFFFF"
  background: "#F7F9FE"
  on-background: "#181C20"
  surface: "#F7F9FE"
  surface-dim: "#D8DADF"
  surface-bright: "#FFFFFF"
  surface-container-lowest: "#FFFFFF"
  surface-container-low: "#F1F4F9"
  surface-container: "#ECEEF3"
  surface-container-high: "#E6E8ED"
  surface-container-highest: "#E0E2E7"
  on-surface: "#181C20"
  on-surface-variant: "#444652"
  outline: "#747684"
  outline-variant: "#C4C5D4"
  inverse-surface: "#143C9E"
  inverse-on-surface: "#EFF1F6"
```

## Typography

**Wix Madefor Display** brings clean, friendly geometric clarity to headlines and section titles. **Instrument Sans** handles all body prose, navigation, and interface labels with crisp neo-grotesque legibility. **Amiri Quran** renders Quranic Arabic script with classical calligraphic proportions.

```yaml
typography:
  display-lg:
    fontFamily: "Wix Madefor Display"
    fontSize: 52px
    fontWeight: 700
    lineHeight: 58px
    letterSpacing: -0.75px
  display-lg-mobile:
    fontFamily: "Wix Madefor Display"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 38px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: "Wix Madefor Display"
    fontSize: 38px
    fontWeight: 700
    lineHeight: 44px
    letterSpacing: -0.5px
  headline-lg-mobile:
    fontFamily: "Wix Madefor Display"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 34px
    letterSpacing: -0.25px
  headline-md:
    fontFamily: "Wix Madefor Display"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 30px
    letterSpacing: -0.1px
  headline-sm:
    fontFamily: "Wix Madefor Display"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: 0px
  arabic-lg:
    fontFamily: "Amiri Quran"
    fontSize: 32px
    fontWeight: 400
    lineHeight: 64px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Instrument Sans"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
    letterSpacing: 0px
  body-md:
    fontFamily: "Instrument Sans"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Instrument Sans"
    fontSize: 15px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0px
  label-sm:
    fontFamily: "Instrument Sans"
    fontSize: 12px
    fontWeight: 700
    lineHeight: 16px
    letterSpacing: 0.8px
```

## Layout & Spacing

Desktop layouts use a 12-column grid constrained to `1200px` max width (`max-w-6xl`). Hero sections sit inside soft sky-blue-to-blush-rose gradient containers (`rounded-xl`), bridged by 4-column alternating feature strips, overlapping image collages, and clean 3-column clinician grids.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section-md: 56px
  section-lg: 80px
  page-margin: 24px
```

## Elevation & Depth

Soft, friendly elevation using subtle tonal shifts between `surface-container-lowest` (`#FFFFFF`), `secondary-container` (`#FFD9E0`), `tertiary-container` (`#DCE1FF`), and `primary-container` (`#143C9E`), paired with soft ambient shadows (`shadow-sm`) on floating trust badges and overlapping feature cards.

## Shapes

Generous, approachable rounded corners throughout: pill-shaped (`full`) buttons and badges, `16px` (`lg`) cards and image frames, and `24px` (`xl`) hero and banner containers.

```yaml
rounded:
  none: 0px
  sm: 6px
  DEFAULT: 12px
  md: 16px
  lg: 20px
  xl: 28px
  full: 9999px
```

## Motion & Micro-interaction

Smooth, responsive transitions on pill buttons, filter tabs, and cards.

```yaml
motion:
  state-change:
    duration: 150ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 280ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
```

## Voice & Content Strategy

Warm, reassuring, and clinically trustworthy. Sentence case for headings and navigation; clear action-oriented pill buttons (`Meet our therapists`, `Explore services`, `Request intro call`). Preserve authentic Islamic terminology (*Rahmah*, *Amanah*, *Ihsan*) alongside clear English equivalents.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Typography** → `@components/typography.html` — `typography-display`, `typography-body`, `typography-label`

## Do's and Don'ts

- **Do** use soft sky-blue (`tertiary-container`) to blush-rose (`secondary-container`) gradients for hero and CTA backdrops.
- **Do** use deep royal cobalt (`primary` / `primary-container`) for the top utility bar, primary pill buttons, clinician nameplates, and footer.
- **Do** use `rounded-full` for primary/secondary buttons and `rounded-lg` / `rounded-xl` for cards and photography.
- **Don't** use dark charcoal/olive palettes or sharp 0px editorial rules.
