# Visual direction and colour

## Set a visual direction intentionally

Before detailed styling, define a compact direction statement covering:

- Product character and brand fit.
- Visual hierarchy and intended emphasis.
- Level of density and whitespace.
- Colour temperature, saturation and contrast.
- Typography character.
- Surface, border, radius and elevation approach.
- Image/art direction and icon style.

The design should feel like one coherent product. Do not combine unrelated styles simply because each looks attractive in isolation.

## Semantic colour system

Define colours by role before choosing raw values. Typical roles include:

| Role family | Examples |
|---|---|
| Canvas and surfaces | `color.bg.canvas`, `color.bg.surface`, `color.bg.elevated` |
| Text | `color.text.primary`, `color.text.secondary`, `color.text.inverse` |
| Borders and separators | `color.border.default`, `color.border.strong` |
| Interactive | `color.action.primary`, `color.action.hover`, `color.action.disabled`, `color.focus.ring` |
| Feedback | `color.status.success`, `color.status.warning`, `color.status.error`, `color.status.info` |
| Brand accents | `color.brand.primary`, `color.brand.secondary`, `color.brand.accent` |

Names should describe the role, not the current hue. Keep a single source of truth in CSS custom properties, framework tokens or the project's existing token mechanism. Define light/dark/high-contrast themes only when required and test each independently.

## The user's 60–30–10 reference

The supplied screenshot displays three examples labelled **60% main, 30% second, 10% loud**. It illustrates a hierarchy of dominant, supporting and emphatic colours across different websites. It does not provide measured pixel-area audits, exact HEX values or proof that every interface should use those proportions.

Use this as a **starting heuristic**, not a mathematical requirement:

- **Main:** establishes the overall visual field. It may be a neutral canvas, a brand colour, an image or a restrained material/surface system.
- **Secondary:** creates structure, grouping, contrast and supporting hierarchy.
- **Loud/accent:** attracts attention to a limited set of important actions or moments.

Before applying it, ask whether the product benefits from that distribution. A content-heavy or enterprise interface may use mostly neutral surfaces with subtle semantic accents. A campaign page may use a stronger brand field. An editorial design may distribute colour through photography and typography rather than flat blocks.

Do not count only literal pixel area. Perceived prominence also depends on saturation, luminance, contrast, position, size and repetition. A small neon accent can dominate attention. State when you are using the heuristic, adapting it or rejecting it, and explain why.

## Colour selection rules

1. Start with an existing approved brand palette when one exists. Do not overwrite it casually.
2. Decide the emotional/brand direction from the product context; never default every product to blue/purple gradients.
3. Assign semantic roles and test actual foreground/background pairs, including hover, focus, disabled and error states.
4. Do not rely on hue alone to communicate status. Pair colour with text, iconography, shape or another cue.
5. Check contrast for normal text, large text, non-text controls and focus indicators against the applicable WCAG criteria.
6. Use accents sparingly and consistently. If everything is loud, hierarchy disappears.
7. Distinguish brand colours from semantic feedback colours. Do not use the brand accent as the error colour merely for palette consistency.
8. Consider images, video, gradients, transparency and overlays when checking contrast; text over imagery needs a dependable contrast treatment.
9. Avoid arbitrary rainbow palettes, unrelated accent colours, and gradient backgrounds added to conceal weak layout or hierarchy.
10. Document any deliberate contrast exception and the applicable standard; do not silently waive accessibility.

## Surface, elevation and shape

Choose a restrained surface model: canvas, surface, elevated surface, overlay. Use shadows, borders and background differences to communicate hierarchy—not to decorate every card. Avoid stacking multiple shadows, glass blur, borders and gradients on the same element without a clear need.

Set a small, consistent radius scale. Use pill shapes only where they are semantically or visually appropriate (e.g., compact tags, status chips, segmented controls), not as the default shape for every button, input and card.

## Validation

Inspect the actual page at representative sizes and theme settings. Check contrast programmatically when possible, then visually inspect focus, disabled, overlay and image-backed states. Automated contrast tools do not judge whether the palette is appropriate to the brand or hierarchy.
