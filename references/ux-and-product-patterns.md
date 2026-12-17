# UX architecture and product interaction patterns

## Purpose

Provide a practical baseline for structuring interfaces and task flows. These are reusable patterns, not fixed page templates. Choose only what the user's product and brief require.

## 1. Start with tasks

For each important user type, identify:

- What they are trying to accomplish.
- What information they need before acting.
- What decision or action comes next.
- What could prevent completion.
- What confirmation or recovery they need.

Translate goals into task flows before arranging screens. Do not invent roles, permissions or business processes. If the user provides them, preserve them exactly.

## 2. Information architecture

Use the simplest navigation model that makes the product understandable:

- Global navigation for major product areas.
- Local navigation for sections within an area.
- Contextual navigation for related records or tasks.
- Utility actions for account, help, settings or notifications when actually needed.

Keep terminology consistent with the product's language. A familiar label is preferable to a clever but ambiguous one. Avoid duplicate routes and competing navigation systems.

For large applications, make hierarchy visible: workspace/product area → section → current view/record. Breadcrumbs help when users need location context; they are not mandatory decoration.

## 3. General page/screen anatomy

A screen commonly needs some subset of:

1. Orientation: page title, context, breadcrumb or current section.
2. Primary task: one clear main action when applicable.
3. Supporting information: data, explanatory copy, filters, metadata or secondary actions.
4. Feedback: loading, saved, error, empty, success or progress state.
5. Recovery: undo, retry, edit, cancel, back or support route when relevant.

Do not mechanically add all five to every page. Use the user's requirements and task priority.

## 4. Common interaction patterns

### Navigation
- Mark the current location semantically and visually.
- Preserve predictable order across desktop/mobile.
- Use links for navigation and buttons for actions.
- Mobile navigation must work with keyboard and touch; do not require hover.
- For menus, decide whether the content is a simple disclosure, navigation list, menu widget or dialog. Do not apply `role="menu"` to ordinary website navigation without a reason.

### Search and filtering
- Search only when content volume or user tasks justify it.
- Make query scope clear. Preserve query and filters when navigating back if useful.
- Provide loading, no-results, empty-query and error states.
- Explain active filters and provide a clear way to remove them.
- Do not overbuild complex faceted filtering for a small content list.

### Data tables and lists
- Use tables for genuinely tabular relationships; lists/cards for independent records.
- Put key identifying information first. Align numeric data consistently.
- Support pagination, sorting and filtering only when the data volume and task need them.
- Explain empty results, loading and permission-limited states.
- For small screens, choose an explicit strategy: responsive columns, priority columns, row details, horizontal scrolling with clear affordance, or a list transformation. Do not blindly shrink dense tables.

### Forms and data entry
- Group fields by task and keep the number of fields proportionate.
- Use persistent labels; placeholder text is not a label.
- State required/optional clearly. Use input types and autocomplete semantics where applicable.
- Validate at an appropriate time; do not punish users while they are still entering ordinary text.
- Preserve valid input after errors. Place messages next to fields and provide an error summary for long/complex forms.
- Explain consequential actions and what happens after submission.

### Dialogs and drawers
- Use a dialog for a focused task that needs attention; use a drawer for contextual, supporting or inspect-and-edit work when it fits the product.
- Avoid nesting dialogs. Keep dismissal and focus behaviour predictable.
- Destructive actions need a clear consequence and an intentional confirmation when recovery is difficult.
- Do not put an entire complex workflow in a small modal by default.

### Notifications and feedback
- Inline feedback suits persistent, contextual outcomes.
- Toasts suit brief, non-blocking updates; do not use them as the sole record of a payment, deletion or critical operation.
- Confirm success only after the actual action succeeds.
- Errors should explain what happened and the next useful step, without exposing secrets or internal stack traces.

### Multi-step flows
- Divide only when the task has natural stages or meaningful cognitive load.
- Show progress and allow review/back navigation when appropriate.
- Preserve entered data between steps.
- Validate each stage when necessary, but handle server-side validation too.
- Explain irreversible or costly decisions before final submission.

## 5. Product-pattern examples (not a closed catalogue)

Use these as prompts for reasoning, not mandatory layouts.

### Dashboards / analytics
- Prioritise the user's operational questions, not the number of charts.
- Show date range, filters, metric definitions and freshness where relevant.
- Pair a metric with context or trend only when the comparison is meaningful.
- Tables often provide the detail behind summary metrics.
- Handle no data, partial data, stale data, failed requests and permission restrictions.

### Commerce / storefronts
- Support product discovery, comparison, product detail, variants, availability, price/fees, cart and checkout as required by the brief.
- Maintain the selected variant and quantity through the flow.
- Make total cost, delivery and payment consequences clear before confirmation.
- Distinguish cart state from submitted order state. Do not fake payment success.

### Booking / scheduling
- Clarify the resource, date/time, time zone, duration, availability and cancellation constraints.
- Keep availability feedback current and handle race conditions at submission.
- Confirm only after the booking service confirms.

### Learning / training platforms
- Distinguish learner, instructor and administrator tasks only when those roles exist.
- Make course progress, next lesson, assessment state and completion criteria understandable.
- Preserve progress and explain unavailable or locked content.

### CRM / management / internal tools
- Optimise frequent workflows, record context, status, ownership and auditability.
- Make permissions visible where they affect available actions.
- Design dense interfaces for scanning and predictable keyboard operation.

### Content / editorial / portfolio
- Prioritise reading, browsing and the creator's work. Use content-led hierarchy and intentional media presentation.
- Do not add artificial metrics, testimonials, filters or interactive decoration just to fill space.

### Social / community / collaboration
- Make identity, audience, visibility and moderation consequences explicit.
- Distinguish local UI state from persisted reactions, messages and membership changes.
- Provide useful empty, moderation and reporting states where required.

### Finance / health / legal / other high-consequence products
- Require accurate content, clear status, recoverability, privacy, permission and confirmation behaviour.
- Do not invent regulatory or professional claims. Follow relevant domain rules supplied by the user and seek authoritative verification when needed.

## 6. Content and information density

- Use real or clearly labelled sample content that resembles realistic length and variation.
- Do not rely on repeated lorem ipsum or identical values when content shape affects layout.
- Plan for long names, missing images, large numbers, empty values, localized dates, different currencies and permission-dependent actions when relevant.
- Avoid arbitrary card grids. Choose table, list, editorial layout, form, timeline, map, chart or card only when it supports the task.

## 7. UX acceptance questions

- Can the intended user identify where they are?
- Is the primary task visible and understandable?
- Are labels in the user's vocabulary?
- Is the next action clear?
- Does the interface provide timely and truthful feedback?
- Can users recover from errors or cancel when appropriate?
- Are critical actions and consequences clear?
- Does mobile preserve the task, not merely compress the layout?

Do not claim validated usability without tests with representative users. Heuristic inspection is not a usability study.
