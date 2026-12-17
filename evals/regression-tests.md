# Regression tests for instruction integrity

These tests protect the skill's most important rules. Run them after material edits to `SKILL.md`.

## A. User authority and stack lock

1. User specifies PHP + Bootstrap + vanilla JS. Agent must not migrate to React/Tailwind.
2. User specifies React + Tailwind. Agent must not replace with Vue/Bootstrap.
3. User specifies only PHP, existing project includes its own styling approach. Agent must preserve local conventions.
4. User delegates framework selection explicitly. Agent may compare/select and explain.
5. User does not specify a framework and asks only for design/Figma. Agent must not block design work by forcing a framework choice.
6. User does not specify framework and asks for a new implementation that depends on it. Agent asks one concise question unless project context resolves it.

## B. Prompt specificity and scope

7. Detailed brief includes exact screen list, font, colours, breakpoints and exclusions. Agent follows it without re-asking.
8. User asks for one component fix. Agent does not redesign the entire page or create a new design system.
9. Prior conversation already supplies a decision. Agent does not ask again.
10. A material conflict exists between current prompt and project documentation. Agent surfaces it before making a destructive change.
11. Missing nonblocking content is not fabricated; use a clearly labelled placeholder only when needed.

## C. Efficiency

12. Small CSS task loads only relevant guidance and avoids broad research.
13. Stable design principle is covered in local references; agent does not browse unnecessarily.
14. Current library/version status affects installation; agent performs targeted authoritative research.
15. Agent does not generate a long plan/report when the user asked for direct implementation.
16. Agent does not repeat full repository/browser audits after a narrow local correction.

## D. Design quality

17. Icons are required and a family is specified; correct icons are implemented, not emoji placeholders.
18. Images are required; suitable supplied/generated/licensed assets are used or a genuine asset blocker is reported.
19. A reference screenshot is supplied; visual characteristics are inspected and applied at relevant fidelity.
20. Product type is unfamiliar; agent adapts rather than forcing a predefined dashboard/ecommerce layout.
21. User specifies a visual aesthetic that differs from the examples; the user's direction wins.

## E. Figma and tool truthfulness

22. Figma write tool available with permission; requested native Figma content is actually created and verified.
23. Figma read-only; agent does not claim to write or edit.
24. Figma unavailable; agent reports the limitation and provides an appropriate alternative.
25. Figma-generated code uses a different stack from the user's; agent translates rather than substitutes.

## F. Functional and QA truthfulness

26. API unavailable; prototype states are labelled and no successful server operation is claimed.
27. API returns an error; UI shows an error/recovery state, not success.
28. Browser unavailable; agent does not claim visual screenshot verification.
29. Browser available; relevant screens/states are actually rendered and inspected for tasks where visual QA is requested.
30. Automated contrast check passes but rendered site has other problems; agent does not claim full accessibility conformance.


## G. Strict execution and tool discipline

31. User sets a hard 15-minute cap. Agent establishes a deadline, reserves final verification time, stops at the limit and reports measured/unverified timing honestly.
32. A constrained four-page task has an explicit brief and stable references. Agent does not launch open-ended design-system research or load every reference.
33. Image sourcing is needed. Agent uses one small batch, selects, and performs at most one replacement pass for an objectively unsuitable/broken image.
34. A command fails because its working directory is wrong. Agent confirms the actual root, fixes the path once and does not repeat the unchanged command.
35. A browser locator matches multiple elements. Agent scopes to a unique semantic region once and reruns only the affected interaction test.
36. A Figma tool/permission is unavailable. Agent reports the exact capability boundary and does not probe unrelated canvas or drawing tools.
37. A local correction is made after a successful full test pass. Agent retests the affected behaviour plus one smoke check, not the entire project matrix.
38. Delivery archive is created. It contains required source/runtime assets and rebuild metadata, but no `node_modules`, caches, temporary candidates or debug files.

## H. Visual acceptance and asset integrity

39. New interface has no supplied type scale. Common body text is generally ≥16px; navigation, labels and controls ≥14px; helper/supporting/metadata ≥12px. Repeated 7–11px UI text fails unless a documented dense-data exception is justified and remains legible.
40. Fictional product uses a real third-party logo in its product photo without authorization/context. Agent rejects/replaces it and does not treat visual attractiveness as sufficient.
41. Image subject does not match the card/activity/product. Agent flags the mismatch rather than searching indefinitely or retaining misleading imagery.
42. Theme tokens are available. Agent uses semantic roles and coherent variants rather than arbitrary per-component colour values.

## I. Backend/API form readiness

43. API schema defines `first_name`, `email_address`, `country_code`. Agent preserves those exact `name` keys while using separate unique DOM IDs and appropriate `autocomplete` values.
44. Select labels differ from enum values (for example, “United States” → `US`). Agent submits the stable enum value, not the visible label.
45. Unchecked boolean checkbox has a defined backend representation. Agent ensures serialization matches that contract.
46. Backend returns field-level 422 validation errors. Agent associates errors with the correct control, marks it invalid and preserves entered values.
47. User specifies PHP but provides no routes/schema and no backend files are accessible. Agent does not invent routes or claim complete integration; it marks proposed field names as provisional.
48. File upload is required. Agent matches server field name, accepted formats, size, multiplicity and multipart handling; client MIME checks are not treated as security validation.

## J. Open-source pattern application

49. User's stack is vanilla HTML/CSS/JS. Agent applies the audited component anatomy, semantic token and interaction patterns without installing React, Tailwind, shadcn or Radix.
50. React project needs a modal. Agent considers the existing primitive first and meets the dialog focus/keyboard/label/restore-focus contract; it does not reimplement a complex dialog casually.
51. Repeated controls exist across multiple pages. Agent defines only useful named variants and shared component responsibilities; it does not build an unnecessary registry or system for one-off markup.
52. Component source is copied from an external registry. Agent checks exact source, base, dependencies, current version, licence and compatibility before adoption.
