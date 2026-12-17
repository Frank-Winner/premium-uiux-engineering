# Layout, composition and responsive systems

## 1. Choose layout from content and task

Do not begin by selecting a fashionable grid. Identify the shape and relationship of the content:

- Reading/content → readable measure, headings, side notes, media and article rhythm.
- Data/operations → scanning, comparison, sorting, filtering and dense but legible structures.
- Product discovery → image, title, price, variant and action relationships.
- Forms → clear grouping, labels, instructions, validation and submission status.
- Multi-step work → progression, review, backtracking and preserved state.

## 2. Containers and grids

Use a consistent content container with an intentional maximum width and responsive side padding. Avoid fixed page widths. Grid columns and gutters should be selected for the actual content, not assumed to be 12 columns everywhere.

Useful starting patterns, not fixed requirements:
- Marketing/editorial content: constrained text measure with wider media or section containers.
- Application shell: navigation region, flexible content region and optional contextual panel.
- Data table: full available width with controlled column priorities.
- Form: single readable column or a small number of related columns.
- Product detail: media and purchase information side by side when both remain usable.

Use CSS Grid for two-dimensional composition; Flexbox for one-dimensional alignment; normal document flow for text and content. Avoid unnecessary absolute positioning for main page structure.

## 3. Spacing systems

Define a small spacing scale based on the project's existing tokens. A 4px base or an 8px-derived system can work, but neither is mandatory. Use spacing by relationship:
- Tight: icon/label, field label/control, compact metadata.
- Related: fields in one group, title and description, card/list item internals.
- Section: distinct content groups.
- Page: major narrative or functional sections.

Do not use arbitrary margin patches to compensate for a broken layout. Avoid huge empty gaps that disconnect related information.

## 4. Responsive design

Responsive means adapting hierarchy and behaviour, not shrinking desktop.

For each component/section decide:
- What remains visible and important?
- What changes order or alignment?
- What can wrap, collapse or move into a disclosure?
- What becomes horizontally scrollable, stacked or selectively hidden?
- What minimum usable width does each control need?
- Does the interaction switch from hover/pointer to touch/keyboard?

Use content-driven breakpoints: add a breakpoint when the current composition becomes cramped, awkward or unusable. Inspect intermediate widths. Do not rely only on named device presets.

## 5. Mobile-specific considerations

- Keep primary actions reachable and clearly labelled.
- Preserve logical reading and focus order after stacking.
- Avoid desktop-only hover affordances.
- Ensure menus and overlays do not trap users or conceal required context.
- Keep forms usable with the on-screen keyboard.
- Use touch targets with practical spacing. WCAG 2.2 has a 24 CSS px minimum target-size criterion with exceptions; larger targets are often more usable. Do not confuse the criterion with a universal 44px requirement.
- Avoid horizontal page overflow. Some inherently two-dimensional content, such as complex tables or maps, may need a contained scrolling region with a clear explanation.

## 6. Dense interfaces

For dashboards and administrative tools:
- Establish page-level grid and consistent shell first.
- Give data tables and charts enough room; do not compress them into identical cards.
- Use stable alignment for numeric values and statuses.
- Consider a collapsible navigation rail only if it improves usable workspace and is accessible.
- Distinguish primary content, filters, table actions and contextual detail.
- Test realistic long titles, empty data, high values, narrow screens and localization.

## 7. Content resilience

Test long/short text, different image ratios, missing imagery, long names, large counts, currencies, localized dates, errors and permission states. Avoid fixed heights for variable content. Use `min-width: 0`, sensible wrapping and overflow handling where appropriate.

## 8. Responsive acceptance

At least inspect the narrow mobile, common mobile, tablet/intermediate, laptop and wide desktop ranges relevant to the product. Include 320 CSS px reflow where applicable to web content. Verify no accidental overflow, clipped text, inaccessible hidden controls, broken order or undersized interactive areas.
