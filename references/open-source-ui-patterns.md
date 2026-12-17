# Open-source UI implementation patterns — audited references

## Purpose and limits

This module distils implementation practices from two audited MIT-licensed repositories. It is a pattern reference, not a default stack, dependency recommendation or instruction to copy code.

**Audited on 15 December 2026:**

| Repository | GitHub snapshot | Scope inspected | What it is useful for |
|---|---:|---|---|
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | 130,650 stars; 11,428 forks; MIT; active repository; inspected commit `c666d3c` (7 Dec 2026) | README, v4 registry architecture, Button, Field, Input, Select and Dialog source | Source-owned composable components, semantic theme tokens, explicit variants, form field composition and reusable examples |
| [radix-ui/primitives](https://github.com/radix-ui/primitives) | 19,797 stars; 1,378 forks; MIT; active repository | README, Dialog, Select, Checkbox implementation and official Dialog/Dropdown Menu/Select documentation | Headless accessible interaction primitives, focus control, keyboard patterns, form participation and composable anatomy |

GitHub stars/forks indicate visible community reach, not a measured count of production deployments or proof that every implementation is high quality. Repository activity and licence status were checked as part of this snapshot; re-check live status, supported versions and licence before installing or copying any code in a real project.

## 1. shadcn/ui — what to adopt

The repository's central model is **open source, open code, locally owned components**. It does not ask every project to accept a sealed visual component package. Its registry distributes component source and related files so developers can inspect, modify and own them. The current v4 registry separates authored component bases from style-token files and generated registry outputs; it includes both Base UI and Radix bases. Do not misdescribe current shadcn/ui as Radix-only.

### Reusable implementation patterns

1. **Composable component anatomy.** A complex component exposes its meaningful parts (for example, Dialog root, trigger, portal, overlay, content, title and description). This makes structure, styling and behaviour easier to understand and override than one opaque component with many unrelated flags.
2. **Small, named variants.** Button source defines a deliberate set of semantic variants (default, destructive, outline, secondary, ghost, link) and sizes. Variants encode stable intent; transient conditions such as loading, disabled or invalid remain states. Do not multiply variants for arbitrary colour combinations.
3. **Semantic design tokens.** Components consume roles such as background, foreground, primary, border, ring, destructive and muted foreground. A theme changes these semantic assignments instead of requiring each component's class list to be rewritten. Apply the principle in CSS custom properties, Sass maps, Bootstrap variables or the user's existing styling system.
4. **Form field composition.** FieldSet/Legend/FieldGroup/Field/FieldLabel/FieldContent/FieldDescription provide hierarchy and grouping. The underlying input retains native form properties. Labels, descriptions, required state and invalid state are explicit—not inferred from placeholder text.
5. **Visible interaction states.** Inputs and buttons account for focus-visible, disabled and invalid styles. A state has both behaviour and visual treatment; it is not decorative class churn.
6. **Source-to-output separation.** Authored components, tokens, examples and generated registry output are separate. This makes examples inspectable and distribution repeatable. Only build this registry-level infrastructure when a project genuinely needs a reusable component library.
7. **Inspectable composition hooks.** Stable data-slot/data-state attributes can provide styling and test hooks where useful. They are optional implementation details, not a requirement to add data attributes to every element.

### What not to copy blindly

- Do not copy Tailwind classes, React components, Radix imports or CLI setup into a PHP, vanilla HTML, Vue, Bootstrap or other incompatible project.
- Do not install the `shadcn` CLI simply because a component pattern is useful.
- Do not install a component framework when a native element or existing project component already solves the task.
- Do not treat every shadcn example, registry item or third-party registry as officially maintained or production-ready. Review exact source, dependencies, licence and compatibility.
- Current v4 supports more than one underlying primitive base. Check the exact selected base and component version rather than assuming behaviour is identical across bases.

## 2. Radix Primitives — what to adopt

Radix is a low-level, unstyled React primitive library. Its value is the behaviour behind complex controls: semantics, keyboard operation, focus management, controlled/uncontrolled state, modality, dismissal and positioning. It intentionally leaves visual design to the consuming system.

### Reusable interaction patterns

1. **Native first, primitive second.** Use a native input/select/button when it provides the right interaction. A custom listbox, combobox, menu or dialog creates a larger accessibility and testing obligation. Use an existing primitive only when the project stack supports it and the custom behaviour is actually needed.
2. **Controlled and uncontrolled state are explicit.** Components can accept external state or manage a default internally. Avoid duplicating state in the page and component so that visible state can drift from actual state.
3. **Dialog focus contract.** A modal dialog has an accessible title (and description where useful), moves focus into the dialog, contains keyboard focus while modal, supports Tab/Shift+Tab, closes with Escape when appropriate, and restores focus to its trigger. Background interaction and scroll locking match modal/nonmodal intent. A visually centered box without this behaviour is not a complete dialog.
4. **Menu keyboard contract.** A button opens the menu; arrow keys move through menu items; Enter/Space activates; Escape closes and returns focus to the trigger; typeahead and submenu direction work where implemented. Use menu semantics only for action menus, not generic site navigation or every dropdown-looking list.
5. **Select contract.** Decide whether a native `<select>` is sufficient before custom implementation. A custom select needs an accessible label, selected and active item distinction, keyboard open/navigation/selection, Escape dismissal and trigger focus restoration. Grouping, placeholder, disabled and RTL behaviour must be correct where supported.
6. **Form participation.** A custom checkbox/select still needs deliberate form semantics: name, value, required/disabled state, reset and submission behaviour. A visually correct custom control that is absent from the submitted payload is not integration-ready.
7. **Positioning and layering.** Popovers/menus need viewport collision handling, stacking/layer dismissal and scroll behaviour. Their open/close animation should reflect actual state and placement, not arbitrary transform guesses.
8. **Component state contract.** Define open/closed, checked/unchecked/indeterminate, selected/unselected, disabled, invalid and loading only where meaningful. Keep state reflected in semantics and visible output.

### What not to copy blindly

- Radix primitives are React-based; do not bring them into a non-React project or replace the requested stack.
- Do not recreate Radix's internal focus/portal/state machinery by copying isolated internals. Use the maintained package when it is compatible and authorised, or prefer native HTML and established project patterns.
- Radix's accessibility support does not make a consuming app automatically accessible. Correct names, labels, descriptions, contrast, focus styling, content and surrounding page semantics remain the application's responsibility.

## 3. Combined operating recipe

Use this sequence for a consequential component; skip steps that do not apply:

1. Choose native HTML or the existing project primitive first. Only then decide whether a new dependency is needed.
2. Define the component's purpose, semantic element, anatomy and data contract.
3. Define a small named variant set and the actual interaction states.
4. Style from semantic tokens; do not scatter raw values across variants.
5. For forms, define the field contract (label, id, name, type, value, constraints, help/error associations) before styling.
6. For overlays and composite widgets, define keyboard, focus, dismissal, portal/layer and responsive behaviour before visual polish.
7. Test the interaction with keyboard and pointer/touch, including disabled/error/empty states that apply.
8. Reuse the pattern in the existing stack; do not build a parallel design system for a one-page deliverable.

## Primary source files and docs

The following source links are pinned to the inspected repository commits where possible:

### shadcn/ui
- [Repository README](https://github.com/shadcn-ui/ui/blob/c666d3cf934de461faf5ebfb24717cf06ab3bbd5/README.md)
- [v4 registry architecture](https://github.com/shadcn-ui/ui/blob/c666d3cf934de461faf5ebfb24717cf06ab3bbd5/apps/v4/registry/README.md)
- [Button source](https://github.com/shadcn-ui/ui/blob/c666d3cf934de461faf5ebfb24717cf06ab3bbd5/apps/v4/registry/new-york-v4/ui/button.tsx)
- [Field source](https://github.com/shadcn-ui/ui/blob/c666d3cf934de461faf5ebfb24717cf06ab3bbd5/apps/v4/registry/new-york-v4/ui/field.tsx)
- [Input source](https://github.com/shadcn-ui/ui/blob/c666d3cf934de461faf5ebfb24717cf06ab3bbd5/apps/v4/registry/new-york-v4/ui/input.tsx)
- [Select source](https://github.com/shadcn-ui/ui/blob/c666d3cf934de461faf5ebfb24717cf06ab3bbd5/apps/v4/registry/new-york-v4/ui/select.tsx)
- [Dialog source](https://github.com/shadcn-ui/ui/blob/c666d3cf934de461faf5ebfb24717cf06ab3bbd5/apps/v4/registry/new-york-v4/ui/dialog.tsx)
- [Theming guide](https://ui.shadcn.com/docs/theming)
- [Input and Field usage](https://ui.shadcn.com/docs/components/base/input)

### Radix UI
- [Repository README](https://github.com/radix-ui/primitives/blob/aec970155d0bdf0fe7da1530b8041109239af5b3/README.md)
- [Dialog implementation](https://github.com/radix-ui/primitives/blob/aec970155d0bdf0fe7da1530b8041109239af5b3/packages/react/dialog/src/dialog.tsx)
- [Select implementation](https://github.com/radix-ui/primitives/blob/aec970155d0bdf0fe7da1530b8041109239af5b3/packages/react/select/src/select.tsx)
- [Checkbox implementation](https://github.com/radix-ui/primitives/blob/aec970155d0bdf0fe7da1530b8041109239af5b3/packages/react/checkbox/src/checkbox.tsx)
- [Dialog interaction documentation](https://www.radix-ui.com/primitives/docs/components/dialog)
- [Dropdown Menu keyboard documentation](https://www.radix-ui.com/primitives/docs/components/dropdown-menu)
- [Select keyboard and labelling documentation](https://www.radix-ui.com/primitives/docs/components/select)

