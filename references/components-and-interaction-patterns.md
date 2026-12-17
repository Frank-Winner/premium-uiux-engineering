# Component design and interaction patterns

## 1. Component specification

For each reusable or consequential component, define only the details needed for its role:

- Purpose and user task.
- Anatomy and content hierarchy.
- Variants and size options.
- Default and relevant interaction states.
- Keyboard, pointer and touch behaviour.
- Responsive transformations.
- Accessibility semantics and labels.
- Data contract and persistence behaviour, if connected.

Do not build a component library for a one-off page unless reuse or project requirements justify it. Reuse existing components before introducing new ones.

## 2. States are part of the component

Select applicable states from:
- Default / idle.
- Hover (pointer only).
- Focus-visible.
- Pressed / active.
- Selected / checked / current.
- Expanded / collapsed.
- Loading / pending.
- Disabled / unavailable.
- Empty / no results.
- Validation error.
- Success / completed.
- Read-only / permission denied.

Not every component needs every state. Do not add decorative states with no real behaviour. State changes must correspond to actual application state.

## 3. Buttons, links and controls

- Use links for navigation and buttons for actions.
- Use native controls when they provide the required semantics and behaviour.
- Make primary, secondary, tertiary and destructive actions visibly distinct.
- Do not use multiple competing primary actions in one region without a clear hierarchy.
- Provide visible focus, hover and pressed states.
- Disabled state must be perceivable and explained where the reason is not obvious.
- Icon-only controls need accessible names, adequate target area and visible focus.

## 4. Forms

- Persistent associated label, help text, required/optional indication and appropriate native input type.
- Unique `id` for label/help/error associations; `name` for the actual form/API field key. Never confuse either with `autocomplete`.
- Explicit select/radio/checkbox values that match the backend contract, not just visible labels.
- Clear grouping with `<fieldset>`/`<legend>` where appropriate and logical tab order.
- Inline errors tied programmatically to controls; error summary when useful.
- Preserve entered values after recoverable server/client validation failure.
- Distinguish validation, pending, confirmed success and network/server failure.
- Prevent duplicate submissions for consequential operations.
- Confirm actual server success before showing completion.
- Do not use placeholder as sole label.
- Use autocomplete and input-purpose tokens as browser hints, never as payload field names.
- For a specified backend/API, follow `references/backend-integration.md`'s form integration-readiness contract before calling the form complete.

## 5. Overlays, popovers and menus

Choose the correct semantic interaction: disclosure, menu, listbox, combobox, tooltip, popover or dialog. Their behaviours are not interchangeable. Consult the WAI-ARIA Authoring Practices Guide for a matching pattern when building complex widgets; prefer native HTML when sufficient.

Define focus entry/return, Escape behaviour, outside dismissal, scrolling, positioning/collision, accessible naming and mobile behaviour. Never hide essential information behind a hover-only interaction.

## 6. Tables, charts and data components

- Tables require clear header relationships and a responsive strategy.
- Sorting controls expose direction and state.
- Pagination reports current position and range when helpful.
- Filters have visible active state and clear reset/remove actions.
- Charts need labels, units, time range, source/freshness and accessible summary or tabular alternative where appropriate.
- Do not use colour as the only data distinction.
- Do not invent metrics or imply simulated data is live.

## 7. Reusability and composition

Build components around stable responsibilities, not arbitrary visual fragments. Avoid both extremes: one giant page component and an overabstracted design system full of trivial wrappers. Use composition and named variants. Keep style and behaviour predictable.

## 8. Microcopy

Use concise, specific action labels and error guidance. Avoid vague messages such as "Something went wrong" without a next step. Do not invent legal, financial, medical or business promises. Maintain consistent terminology across the product.

## 9. Component acceptance

Test the component in context, at relevant widths, with long/empty content, focus/keyboard, touch and all relevant states. Verify the behaviour—not merely the appearance.

## 10. Complex interaction implementation pattern

For dialogs, menus, popovers, listboxes, comboboxes and custom selects, use native HTML or an existing maintained primitive before creating a custom widget. If a custom widget is necessary, define its anatomy, state ownership, semantics, keyboard pattern, focus entry/return, Escape/outside dismissal, portal/layer behaviour, positioning/collision handling and mobile behaviour before styling. Do not infer behaviour from appearance. See `references/open-source-ui-patterns.md` for distilled shadcn/ui and Radix patterns.
