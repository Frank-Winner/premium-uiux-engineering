# Layouts and responsive design

## Plan structure before decoration

Create a page map and structural layout for each materially different page type. A landing page, article, dashboard, settings screen and checkout flow have different information and task structures; do not start from one universal template.

## Layout decisions

- Establish a clear content hierarchy and reading order.
- Use grids, columns and alignment to express relationships, not as decorative geometry.
- Select a content width appropriate to the content type. Long-form text, dashboards, forms and visual galleries do not need identical widths.
- Use consistent spacing tokens, but allow deliberate variation for grouping, hierarchy and rhythm.
- Choose density based on task frequency, information volume and user expertise. Dense does not automatically mean professional; sparse does not automatically mean premium.
- Group related controls and content. Separate unrelated tasks visually and semantically.
- Make the primary action discoverable without allowing it to overpower the content.
- Preserve a sensible visual and focus order when layouts change.
- Avoid layout shift when images, fonts, async data or validation messages load.

## Responsive behaviour

Responsive design is not simply shrinking desktop columns. Define what changes and why:

- Which columns stack, collapse, scroll or move?
- Which navigation items move into a menu, and how is that menu operated?
- Which controls remain visible and usable by touch?
- How do tables, filters, sidebars, modals and data visualizations behave?
- Does content order still match its importance and reading flow?
- Do headings, labels, buttons and error messages wrap without clipping?

Use content-driven breakpoints. Do not select breakpoints solely because a particular device model exists. Use fluid sizing where helpful, and test intermediate widths rather than only named desktop/mobile widths.

## Responsive verification matrix

At minimum, inspect representative narrow phone, wide phone, tablet, laptop and wide desktop viewports when the product targets them. Include intermediate widths where navigation or grid transitions occur. Verify:

- No unintended horizontal page overflow.
- No clipped text or inaccessible actions.
- No hover-only interaction on touch devices.
- Adequate target size and spacing.
- Usable navigation, dialogs, tables, forms and overlays.
- Content hierarchy remains understandable.
- Zoom/text enlargement does not break the essential task.

For web, consider WCAG 2.2 reflow and text resizing requirements; do not treat one screenshot at one width as responsive proof.

## Visual patterns to challenge

Do not default to a centred hero, alternating image/text bands, three-card feature rows, logo strips, pricing cards, floating blobs or a dashboard full of stat cards. Use them only when they communicate real content or support a real task.

Use asymmetry, editorial composition, whitespace, image crops, full-bleed regions, dense working surfaces or restrained modular grids when the product's content and brand justify them. Do not use variation as decoration without a hierarchy rationale.

## Reference perspective

Apple HIG is useful for general hierarchy and adaptability insights, but it contains platform-specific guidance. Apply native Apple conventions only when designing for those platforms or when the underlying principle is genuinely platform-neutral. GOV.UK and Material design guidance are also context-specific; adapt the reasoning, not their entire visual language.
