# MR visual identity

## Direction

The redesigned identity treats **MR** as a compact engineering monogram: two connected geometric letterforms with a forward-moving diagonal. The mark is deliberately abstract rather than a literal typed “MR”, so it can work as a small avatar, an inline brand stamp, or part of the README hero.

The visual language is restrained and technical: deep ink surfaces, cool neutral space, and a cyan-to-teal accent that suggests clarity, flow, and connection.

## Primary assets

- `profile/mr-mark-dark.svg` — monogram for dark surfaces.
- `profile/mr-mark-light.svg` — monogram for light surfaces.
- `profile/hero-en-dark.svg` / `hero-en-light.svg` — English hero.
- `profile/hero-fa-dark.svg` / `hero-fa-light.svg` — text-free Persian hero with the monogram positioned on the right; the Persian title is rendered as live RTL README text.
- `profile/mr-monogram-concept.png` — generated concept artwork retained as a brand exploration reference. The compact SVG mark is the production-ready version.

![MR monogram concept artwork](./profile/mr-monogram-concept.png)

## Colour tokens

| Token | Value | Use |
|:---|:---|:---|
| Ink | `#0A1424` | Dark hero background |
| Deep blue | `#101F34` | Dark secondary surface |
| Paper | `#F7F9FC` | Light hero background |
| Slate | `#526477` | Secondary text on light surfaces |
| Cyan | `#35C7D8` | Accent start on dark surfaces |
| Mint | `#62E6BC` | Accent end on dark surfaces |
| Teal | `#0F766E` | Accent start on light surfaces |
| Sky | `#0EA5E9` | Accent end on light surfaces |

## Usage rules

1. Use the same monogram geometry in every context.
2. Select the matching dark/light SVG variant; do not recolour by applying CSS filters.
3. Keep the hero artwork at its natural aspect ratio. It is designed to scale to the available README width.
4. Keep body content calm: one clear heading per section, short paragraphs, and a small number of project links.
5. Avoid adding decorative badges or third-party counters unless they provide information that is genuinely useful and reliably maintained.
6. In Persian content, preserve right-to-left paragraph alignment while keeping technology names and repository identifiers in their original Latin spelling.
