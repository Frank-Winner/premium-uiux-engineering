# Design-system foundations and component recipes

This guide provides implementation-ready design-system detail so agents do not need to research stable fundamentals from scratch. It is a reusable reference, not a mandate to create a complete design system for every project. Follow the user's brand, stack, project constraints and requested scope.

## 1. System layers

A practical design system may contain these layers:

1. **Principles:** product values, accessibility, content, interaction and visual principles.
2. **Foundations:** colour, typography, spacing, grid, shape, elevation, iconography and motion.
3. **Semantic tokens:** named roles that express intent, such as `text-primary`, `surface-raised`, `action-primary`, `border-subtle` and `status-danger`.
4. **Components:** reusable controls and content structures.
5. **Patterns:** recurring arrangements that solve user tasks, such as a filterable list or checkout summary.
6. **Templates:** repeatable page/screen composition for a product area.
7. **Guidance:** when to use, when not to use, content rules, behaviour, accessibility and examples.

Do not create every layer if the project needs only a small page or a handful of shared controls.

## 2. Token architecture

Prefer three token levels when the system is large enough:

- **Primitive/base:** raw palette, spacing units, font families, radii, shadow primitives and timing values.
- **Semantic:** intent-based assignments such as `color.text.primary`, `color.surface.canvas`, `color.action.primary`, `color.status.error`.
- **Component:** only where a component needs a distinct parameter, such as `button.height.md` or `table.row.compact`.

Avoid tokens that merely rename a raw value without conveying role. Keep tokens traceable to their source. Use the project's existing naming and format where established.

### Colour roles

A useful semantic colour inventory:

| Role | Meaning |
|---|---|
| `background/canvas` | Page-level background |
| `surface/default` | Standard content/control surface |
| `surface/raised` | Dialog, popover or raised context |
| `surface/subtle` | Low-emphasis grouping |
| `text/primary` | Main reading text |
| `text/secondary` | Supporting information |
| `text/muted` | Low-priority metadata; still readable |
| `text/inverse` | Text on dark/brand surface |
| `action/primary` | Main action surface/text |
| `action/secondary` | Secondary action |
| `border/subtle` | Nonessential separation |
| `border/default` | Functional control boundaries |
| `focus/outer` and `focus/inner` | Visible focus treatment |
| `status/success`, `warning`, `danger`, `info` | State communication |
| `selection/default` | Selected row/item/control state |

Define foregrounds for important backgrounds (`on-primary`, `on-inverse`, etc.) and validate actual pairs. Do not assume white text passes on every brand colour.

### Typography roles

Common roles:

- Display / campaign hero.
- Page title.
- Section title.
- Subsection title.
- Body lead.
- Body default.
- Body small.
- Form label.
- Button/action label.
- Metadata/caption.
- Numeric/data (often tabular figures when alignment matters).
- Code/monospace (where the product displays code or technical values).

For each, define family, size, weight, line height, tracking and responsive behaviour. Keep display typography distinct from compact interface typography when the content demands it. Use optical hierarchy and readable line lengths, not random font changes.

### Spacing and layout

Create a small scale and map it to semantic relationships: inline, control, component, group, section and page. Establish page gutters, content max-widths, grid/gutter rules and breakpoint behaviour. Do not make every measurement a token. A 4px or 8px base is a useful starting point, not a law.

### Shape and elevation

Use radius roles such as `control`, `surface`, `overlay` and `pill` only where needed. Elevation should communicate layering (menu, popover, modal), not make every card float. Use borders and surface contrast when elevation is unnecessary.

### Motion tokens

Define a short set of durations and easing curves for quick feedback, standard transitions and larger spatial changes. Ensure reduced-motion alternatives. Timing should be tested in context rather than copied from a reference clip.

## 3. Foundations checklist

Before building reusable components, agree only the foundations that matter:

- Brand colours and semantic roles.
- Typography family and hierarchy.
- Spacing scale, content widths and responsive gutters.
- Radius/border/shadow vocabulary.
- Icon family and sizing convention.
- Image/illustration direction.
- Motion principles and reduced-motion behaviour.
- Focus and status treatments.
- Dark theme or multi-brand support only if required.

## 4. Component recipe cards

### Button

**Anatomy:** optional leading icon, label, optional trailing icon, loading indicator.

**Variants:** primary, secondary, tertiary/ghost, destructive, link. Add only those required by the product.

**States:** default, hover, focus-visible, pressed, loading, disabled. Preserve button width during loading where practical. Do not show success solely by changing colour.

**Rules:** use a real `<button>` for actions and a link for navigation. Do not use several equally loud primary actions in a single region. Give icon-only buttons an accessible name.

### Text field

**Anatomy:** label, required/optional cue, input, optional hint, error/status message, optional trailing action.

**States:** default, focus, filled, disabled, read-only, invalid, valid when useful.

**Rules:** label remains visible. Use correct input type and autocomplete. Associate hint/error programmatically. Don't use placeholder as a label. Provide enough contrast for boundaries and focus.

### Select / combobox / autocomplete

First decide whether a native select is sufficient. Custom comboboxes need full keyboard and screen-reader behaviour, including option navigation, active/selected state, no-results, loading, clear, disabled and popup positioning. Don't build a custom widget just to change its appearance.

### Checkbox / radio / switch

- Checkbox: independent selections.
- Radio: one selection from a set.
- Switch: immediate setting toggle with a clear on/off mental model.

Keep native semantics where possible. Make the label clickable. Show checked, unchecked, focus, disabled and indeterminate states only as appropriate. Don't use a switch as a visual synonym for every boolean form choice.

### Tabs

Use tabs for peer views in the same context, not for unrelated top-level navigation or sequential steps. Specify selected state, keyboard navigation, content relationship and mobile overflow strategy.

### Breadcrumbs

Use when users need hierarchy/context and a reliable route to parent areas. Don't add them to shallow sites where they create no value. Mark the current page appropriately.

### Dialog

Specify trigger, accessible title, description if needed, focus placement, focus containment, Escape/dismissal rules, return focus, scroll handling, action hierarchy and small-screen behaviour. Avoid nested dialogs and oversized workflows in a small modal.

### Drawer / side panel

Use for contextual inspection/editing or secondary workflows when users benefit from seeing the underlying page. Specify whether it is modal or nonmodal, focus behaviour, dismissal, width/height, mobile conversion and state persistence.

### Tooltip / popover

A tooltip is brief supplementary description; it is not a replacement for labels or essential content. A popover supports richer contextual content and actions. Define hover/focus/touch trigger, dismissal, collision and keyboard access. Follow WCAG hover/focus persistence/dismissibility rules where applicable.

### Toast / banner / inline alert

- Toast: brief, nonblocking event feedback.
- Banner: persistent page/section-level condition.
- Inline alert: contextual status near the affected content.

Don't use a toast as the only confirmation of payments, deletion or other consequential operations. Ensure messages are announced and remain available long enough.

### Card / list item

Use a card when a coherent item needs a container or action grouping. Use list rows for scanning/comparison. Specify image, title, metadata, action, selected state and responsive transformation. Avoid making all sections cards.

### Table

Specify column hierarchy, alignment, row density, sortable columns, selection/bulk actions, row actions, empty/loading/error states and mobile treatment. Distinguish interactive rows from links/buttons within rows. Provide table semantics and accessible header relationships.

### Chart

Specify the question the chart answers, series, units, time range, data source/freshness, labels, scale and comparison. Use colour consistently and distinguish categories with additional cues. Provide text/summary or table alternative for key data. Avoid charting decoration without a user decision to support.

### Navigation item

Specify hierarchy, active/current state, expanded/collapsed state, icon usage, tooltip (if collapsed), focus treatment and responsive behaviour. Don't rely on colour alone for current state.

## 5. Variant and state discipline

Variants represent stable design/function differences; states represent current condition. Keep component APIs understandable. Avoid creating a separate component for every colour/size combination if token and property mapping can handle it. Do not expose arbitrary combinations that the design system does not support.

## 6. Density modes

Use comfortable/default/compact density only when the product has real usage contexts that require it (for example, high-volume operational tables). Density should consistently affect row heights, spacing, controls and typography; do not simply shrink all fonts. Test readability and touch use in each supported density.

## 7. Figma and code parity

Where Figma is connected, use Variables for shared values when appropriate; create components and variants for repeated UI; use Auto Layout and constraints to support resizing. Map names and values to the user's code system (CSS custom properties, Tailwind tokens, Bootstrap variables, Sass variables or other requested styling method). A tool-generated import/export is not automatically a correct design-system mapping—review and test it.

## 8. Adoption levels

Choose the smallest appropriate adoption level:

- **Level 0 — use existing design:** no new system, just follow project rules.
- **Level 1 — local page tokens:** a few scoped tokens for a new page or isolated feature.
- **Level 2 — shared component set:** reusable components for several pages/features.
- **Level 3 — product design system:** documented foundations, components, variants and usage rules.
- **Level 4 — multi-product system:** cross-product governance, themes, release/versioning and migration strategy.

Do not build Level 3 or 4 infrastructure for a Level 1 request.

## 9. Design-system acceptance

- Tokens express meaningful roles.
- Typography and spacing are consistent and responsive.
- Component variants have clear use cases.
- Relevant component states exist and behave correctly.
- Accessibility states are included in foundations.
- Figma/code mapping is understandable when both are used.
- The system is no larger than the user's current scope requires.
- Designers and developers can identify the approved source for a component or token.
