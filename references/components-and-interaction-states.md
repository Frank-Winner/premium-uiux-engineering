# Components and interaction states

## Component selection

Build the component set from the product's tasks, content and page inventory. For each proposed component, answer:

1. What user problem does it solve?
2. Why is this pattern better than a simpler alternative?
3. Where does it belong in the information hierarchy?
4. Which states and input modes must it support?
5. Is it already implemented in the project or design system?
6. What is the accessible semantic pattern?
7. Does it need custom visuals, or can a native control solve the task more reliably?

Do not create components merely to fill a component showcase. Do not turn every content region into a card. Reuse and compose before introducing near-duplicates.

## Component specification template

For every significant reusable component, document:

- Name and purpose.
- Anatomy and content requirements.
- Variants and sizing.
- State model.
- Pointer, keyboard and touch behaviour.
- Focus order and dismissal behaviour.
- Responsive changes.
- Accessibility semantics and announcements.
- Motion (if any) and reduced-motion fallback.
- Error and edge cases.

## State checklist

Select relevant states rather than mechanically implementing every state for every element:

- Default/resting.
- Hover (where a hover device exists).
- Focus-visible.
- Pressed/active.
- Selected/toggled.
- Disabled/unavailable.
- Loading/pending.
- Empty/no results.
- Validation/error.
- Success/complete.
- Expanded/collapsed.
- Read-only or permission-restricted.

Hover must never be the only way to discover essential content or operate a feature. Touch and keyboard equivalents are required where relevant.

## Common interaction contracts

- Buttons perform an action; links navigate. Do not disguise one as the other.
- Inputs have persistent labels, understandable instructions and linked validation messages.
- Menus, dialogs, tabs, comboboxes and other composite widgets follow the appropriate WAI-ARIA Authoring Practices only when their semantics truly match that pattern.
- Dialogs manage focus, have a clear name, dismiss appropriately and return focus sensibly.
- Toggles expose their state semantically, not only through colour or icon changes.
- Async actions prevent duplicate submission where appropriate and communicate pending/result states.
- Destructive actions explain consequences and provide confirmation or undo when appropriate.

## Avoid

- Fake controls that only change appearance but have no working behaviour.
- Custom widgets where a native HTML control is sufficient.
- Unnecessary modal use, nested dropdowns, hover-only disclosures or card-in-card layouts.
- Inconsistent button hierarchy, radius, icon placement or interaction feedback.
