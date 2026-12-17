# Colour, typography and design tokens

## 1. Build a semantic system, not a pile of hex values

Use the existing brand/system first. For a new system, define semantic roles and then assign actual values:

- Brand: primary, secondary, accent, inverse.
- Background: page canvas, surface, raised surface, inverse surface.
- Text: primary, secondary, muted, inverse, link.
- Border: subtle, default, strong, focus.
- Interaction: hover, pressed, selected, disabled.
- Status: success, warning, error, information.
- Data visualisation: categorical and sequential palette with contrast and meaning rules.

Do not rely on colour alone to communicate state. Pair status with text, icon, shape or another cue.

## 2. Palette construction

A useful palette defines tonal steps, semantic roles and contrast pairs. Choose colour based on brand, context, display conditions and accessibility. Do not force a fixed proportion such as 60–30–10. Use the 60–30–10 heuristic only when helpful to manage dominant, supporting and accent visual weight.

Test actual foreground/background combinations rather than judging colours in isolation. WCAG 2.2 AA generally requires:
- Normal text: at least 4.5:1 contrast.
- Large text: at least 3:1.
- Relevant non-text UI boundaries and graphical objects: at least 3:1 against adjacent colours where required by the criterion.

Disabled controls and decorative elements have specific exceptions; do not misuse exceptions to weaken important content. Contrast calculations do not replace checking rendered states, opacity, imagery and focus indicators.

## 3. Dark and light themes

Do not generate a dark theme by simply inverting every colour. Define theme-specific surfaces, text, borders, overlays, status colours and elevation. Check contrast and visual hierarchy in each theme. Do not add dark mode unless requested or already part of the product's system.

## 4. Typography system

Choose fonts for purpose, character, readability, language coverage, availability and licence. Use a controlled family set, typically one or two families unless the design calls for more.

Define semantic roles rather than styling each element independently:
- Display / hero.
- Page title.
- Section heading.
- Subheading.
- Body large / default / small.
- Label / control.
- Caption / metadata.
- Numeric / data (optional, if alignment benefits from tabular figures).

For each role specify size, weight, line height, letter spacing and responsive behaviour. Use fluid sizing where useful, but avoid dramatic scaling that breaks at intermediate widths. Prioritise real content and likely line lengths when setting heading size.

Default implementation acceptance guidance (unless the user explicitly specifies otherwise):
- Body copy: generally at least 16px on desktop and mobile. Long-form content usually benefits from a constrained line measure; roughly 55–80 characters is a useful starting range, not a rule.
- Common navigation, form labels, button labels and control text: generally at least 14px.
- Supporting descriptions, helper text, timestamps and metadata: generally at least 12px.
- Dense data tables/charts may use compact text only when the density is necessary; do not shrink the entire interface to fit. Text below 12px requires an explicit product-density reason and must remain legible at normal zoom with adequate contrast.
- Headings need enough line-height to avoid clipping and enough width to wrap intentionally. Do not use oversized hero headings to disguise weak hierarchy or compensate for unreadable supporting text.
- These are project quality gates, not WCAG font-size rules. Still verify actual contrast, zoom/reflow and rendered legibility. The user's explicit typography system wins unless a material accessibility/usability conflict is surfaced.

## 5. Font loading and fallback

- First check existing local fonts and established project conventions.
- Confirm licence and source before bundling a font.
- Prefer WOFF2 for web delivery when permitted.
- Provide appropriate fallback stacks with similar metrics.
- Use `font-display` deliberately and inspect layout shift.
- Do not silently rely on an external font CDN when the user requires offline/local operation.
- Avoid fake weights if a real weight or variable font is available.

## 6. Spacing, radius, elevation and motion tokens

Define only tokens needed by the project. Common groups:
- Spacing scale.
- Container widths and page gutters.
- Border widths and radii.
- Elevation/shadow levels.
- Focus ring width/offset/colour.
- Component heights and control spacing.
- Motion duration/easing and reduced-motion behaviour.

Use consistent increments while allowing intentional exceptions. Do not create dozens of near-duplicate tokens before the system requires them.

## 7. Token naming and implementation

Prefer meaning-based names such as `--color-text-primary`, `--surface-raised`, `--border-default`, `--space-section`, `--radius-control`, `--focus-ring`. Keep raw palette values separate from semantic assignments when a token system is needed.

For Tailwind, Bootstrap, CSS variables, Sass or another specified system, map tokens to the user's requested styling system. Do not impose a different styling framework.

## 8. 60–30–10 decision test

Ask:
- Is one colour clearly dominant?
- Does a supporting colour create structure rather than compete?
- Is the accent used for a small number of high-value moments?
- Does saturation or contrast create too much emphasis even when the accent occupies little area?
- Do photography and data visualisations change perceived balance?

Use a different ratio or no ratio when brand, content or product context requires it.
