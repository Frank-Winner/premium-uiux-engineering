# Accessibility, performance and quality assurance

## Accessibility target

For web interfaces, target WCAG 2.2 Level AA unless the project requires a stricter target. This is a design and implementation target, not a certification claim.

Check the applicable requirements, including:

- Text contrast: generally at least 4.5:1 for normal text and 3:1 for large text (with the standard's defined exceptions).
- Non-text contrast for meaningful controls and visual state indicators.
- Keyboard operability and logical focus order.
- Clearly visible focus indicators.
- Labels, names, roles and values for interactive controls.
- Error identification and instructions.
- Reflow, text resizing and content not clipped or obscured.
- Adequate target size/spacing according to the applicable WCAG criterion.
- No information communicated by colour alone.
- Meaningful alternatives for non-text content.

Do not use ARIA as a shortcut around native HTML semantics. Use WAI-ARIA Authoring Practices for composite widgets such as menus, tabs, dialogs, listboxes and toolbars. APG examples are implementation references, not drop-in production code; test them in the target stack and assistive technologies.

## Motion accessibility

- Respect the `prefers-reduced-motion` media feature.
- Remove or substantially reduce non-essential parallax, zoom, tilt, large panning, confetti and looping decorative motion for users who request reduced motion.
- Preserve state changes and feedback using non-motion cues.
- Do not flash content or create disorienting movement.
- Avoid using motion as the only channel for an announcement; expose dynamic status appropriately.
- WCAG 2.2 criterion 2.3.3 Animation from Interactions is Level AAA. The skill recommends reduced-motion support as a normal quality practice even where the project formally targets AA.

## Performance

Inspect:

- Layout shifts caused by images, fonts, async content or inserted validation messages.
- Image sizes, responsive source selection, compression and loading priority.
- Font loading and fallback behaviour.
- Expensive animation and unnecessary continuous motion.
- Large dependencies and unused code.
- Excessive DOM complexity and expensive event listeners.
- Main-thread work and responsiveness during interaction.

Prefer `transform` and `opacity` for many animations, but profile rather than assume. The best property depends on the effect and browser. Use `will-change` sparingly and only when measurement justifies it.

## QA checklist

### Functional
- Every action, link, menu, toggle, form and dialog does what its label promises.
- Loading, empty, error, success and disabled states are coherent.
- Validation is understandable and associated with the right field.
- Async actions cannot easily be double-submitted where that would be harmful.
- Critical outcomes are persisted or clearly reported by the real system.

### Visual
- Typography, spacing, colour roles, iconography and component shapes are consistent.
- Content is realistic and does not clip, overlap or create accidental orphaned controls.
- Images have appropriate aspect ratios, focal crops and responsive behaviour.
- No decorative effects compete with primary tasks.
- Existing pages and shared components remain visually coherent after changes.

### Responsive
- Inspect every target class of device and intermediate widths around layout breakpoints.
- Verify navigation, forms, tables, sidebars, dialogs, media and data visualization.
- Check zoom/text enlargement and long/translated content where applicable.

### Accessibility
- Operate the core task with keyboard only.
- Verify visible focus, labels, headings, landmarks, reading order and status feedback.
- Test reduced motion.
- Run automated checks, then manually inspect their findings.
- Test with representative screen readers when the environment and scope allow.

### Evidence

Record the environment, viewports, tools and tests actually run. Distinguish:

- Verified: directly tested and observed.
- Inspected: reviewed in source or rendered output without full runtime testing.
- Assumed: plausible but not validated.
- Not tested: unavailable or outside scope.

Automated audits and AI heuristics do not replace usability testing with representative users. Do not claim user validation without actual participant research.
