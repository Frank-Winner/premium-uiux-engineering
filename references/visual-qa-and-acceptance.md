# Visual QA, functional verification and acceptance

## Purpose

Prevent source-code checks from being mistaken for a polished, working interface. QA must be proportionate to the changed scope and the user's acceptance criteria.

## 1. Verify against the brief

Before testing, derive a short acceptance list from the user's actual instructions. Include the specified stack, screens, visual references, interactions, responsive rules and exclusions. Do not silently add new acceptance criteria unrelated to the task.

## 2. Source and build checks

Use existing project commands first:
- Format/lint/typecheck.
- Build/compile.
- Unit/component tests.
- Route and asset checks.
- Console/runtime/network checks.

Do not install a new test framework for a tiny task unless requested or justified. Passing a build proves only that the build succeeded.

## 3. Rendered visual inspection

When browser tooling is available and visual work is in scope:
1. Open the actual rendered page, not only source files.
2. Capture relevant desktop and mobile screenshots.
3. Inspect typography, spacing, alignment, hierarchy, image crops, icons, colour, density, borders, shadows and page rhythm.
4. Compare against supplied screenshots/Figma or the accepted visual specification.
5. Check the top, middle and bottom of long pages, plus important states.
6. Identify concrete deviations; fix those within scope.
7. Re-capture only the affected areas after a focused correction, then do a final relevant check.

Do not claim pixel-perfect similarity unless the reference and rendering conditions support that comparison. Do not judge quality solely from one screenshot or one viewport.

## 4. Functional inspection

Exercise actual user paths, not just page loads:
- Navigation and active/current state.
- Open/close menu, dialog, disclosure and popover.
- Form validation, pending, success and failure where testable.
- Data loading/empty/error/permission states.
- Sort/filter/search/pagination if implemented.
- Responsive interactions, touch and keyboard.
- Backend requests and persistence where a real backend is connected.

Use test data carefully. Avoid destructive operations against production data unless explicitly authorized and safely controlled.

## 5. Responsive inspection

Choose widths that cover the actual breakpoints and content transitions. Include intermediate widths, not only desktop and mobile labels. Check narrow phone, common phone, tablet, laptop and large desktop as relevant. Check horizontal overflow, clipped text, crowded controls, awkward order and overlays.

## 6. QA proportionality

- Small component fix: check the component and affected surrounding layout/states.
- Single page: check the page at relevant widths and its main interactions.
- Multi-page website: check all required routes, shared navigation/footer, important page states and responsive behaviour.
- Complex app: add role/permission, API, data, error and critical journey checks.

Do not run an exhaustive audit after an isolated nonvisual change unless risk justifies it.

## 7. Evidence and report

Separate:
- **Verified:** exact checks performed and their results.
- **Reviewed but not fully tested:** source or static inspection only.
- **Not verified:** unavailable browser, Figma, backend, assistive technology, test account or environment.

A concise final report normally includes completed scope, key files, tests performed, remaining blocker/limitations. Do not produce a lengthy QA report unless requested.

## 8. Visual acceptance thresholds

For a new interface without an approved type scale, check the rendered CSS/computed styles against the defaults in `references/colour-typography-and-tokens.md`: body ≥16px; common navigation, labels and control text ≥14px; supporting descriptions/helper/metadata ≥12px. Flag repeated 7–11px interface text as a defect unless a genuine dense-data case and readability evidence justify it. These thresholds are not a substitute for contrast, zoom, reflow or human review.

Also inspect:
- Product/image identity and brand match; reject unrelated logos or misleading imagery.
- Content hierarchy and vertical rhythm across the whole page, not only the hero.
- Focus-visible, invalid, disabled, pending, empty and success states where relevant.
- One complete responsive pass for the changed routes at the chosen breakpoints; after a correction, test only the affected layout and one final smoke check.
- Form labels, IDs, `name` mapping, input types and option payload values when a backend/API is specified.

## 9. Acceptance gate

Do not declare completion when:
- A user-specified technology or requirement was overridden.
- A primary route, asset or user flow is broken.
- Important controls are nonfunctional or misleading.
- A consequential action displays success without confirmation.
- Critical layout or interaction fails at a required viewport.
- A serious security/accessibility issue was introduced.
- The implementation materially diverges from an approved reference without authorization.

If a defect is outside scope or cannot be fixed safely, report it plainly rather than hiding it.
