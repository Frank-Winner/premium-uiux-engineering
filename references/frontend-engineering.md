# Frontend engineering and implementation

## 1. Technology authority

The user's explicit stack is locked. Reuse the existing project stack if one exists. Do not replace the framework, language, styling system, router, build tool or runtime because a sample or Figma output prefers something else.

Examples of possible stacks include HTML/CSS/JavaScript, PHP-rendered templates, React, Vue, Svelte, Angular, Next.js, Nuxt, Astro or others. This list is illustrative, not a recommendation or closed support list.

If the user asks the agent to choose a framework, research and select an appropriate option. Otherwise, do not independently choose the primary framework. If implementation cannot proceed without that choice and no existing convention applies, ask one concise question.

## 2. Inspect before building

For existing projects inspect:
- Project instructions and source-of-truth documentation.
- Relevant package/dependency manifests and scripts.
- Entry points, route structure, shared shells and components.
- Existing styles/tokens and asset paths.
- State/data flow and API client patterns.
- Tests and relevant sibling features.

Do not read or rewrite the entire repository when targeted inspection is sufficient.

## 3. Architecture

Use component boundaries that match stable UI responsibilities and reuse. Avoid a monolithic page and avoid excessive abstraction. Keep separation appropriate to the stack:
- Structure/markup or components.
- Styling and design tokens.
- State and interaction logic.
- Data access/API client.
- Routing and page composition.

Follow established project conventions. For a small site, simple shared CSS and focused JavaScript may be sufficient. A large application may need stronger module and state boundaries. Do not add architecture solely to look sophisticated.

## 4. Component implementation

- Keep components focused and composable.
- Use semantic HTML and native controls where appropriate.
- Keep state ownership clear; avoid duplicated state that can drift.
- Define real loading, empty, error, success and disabled states where relevant.
- Ensure buttons, links, menus, forms and controls actually work.
- Avoid click handlers on non-interactive elements when a native element fits.
- Preserve user-entered data on recoverable errors.

## 5. Styling systems

Use the user's specified CSS approach (Tailwind, Bootstrap, CSS Modules, Sass, plain CSS, CSS-in-JS or another system). Do not install or migrate to a different styling system.

Use design tokens for repeated values where the project benefits. Avoid scattered magic numbers, specificity wars, unnecessary overrides, duplicated page styles and global selectors that break unrelated areas. Use responsive units and container/layout rules intentionally.

## 6. Icons, charts, UI and animation packages

Check existing dependencies first. Select only the packages needed for requested functionality and compatible with the stack. Verify current docs, package identity, version, maintenance, licence, bundle implications and migration/deprecation notices before installation where these facts matter.

Potential examples (not mandatory defaults):
- Icons: Lucide, Phosphor, Heroicons, Tabler, Material Symbols.
- React interaction primitives: Radix UI, React Aria.
- Charts: Chart.js, Apache ECharts, Recharts, D3 or a project-native solution.
- Animation: CSS, Web Animations API, Motion, GSAP.
- Forms/schema: native forms or existing project libraries; React Hook Form/Zod are examples only when compatible and justified.

Do not combine multiple icon families or animation libraries without a real reason. Never install a React package in a non-React project merely because it appears in this guide.

## 7. Performance and robustness

- Optimize image dimensions and formats for actual display.
- Avoid unnecessary JavaScript and duplicate dependencies.
- Prevent cumulative layout shift by reserving media dimensions and designing loading states.
- Lazy-load offscreen media where suitable; do not lazy-load critical above-the-fold media indiscriminately.
- Keep motion efficient and avoid unnecessary re-renders.
- Handle network failure, timeouts and stale data appropriately.
- Avoid exposing secrets or sensitive backend data in client bundles.

## 8. Design-to-code fidelity

Treat approved Figma/screenshots/specs as constraints. Map actual tokens, spacing, typography, assets, component states and responsive behaviour. Where code context is incomplete, inspect the design or ask only for material missing information. Do not make an unrequested visual redesign to simplify implementation.

## 9. Implementation quality

Use the existing formatter, linter, type checker, test runner and build scripts. Do not install a new toolchain just to run a simple check. Check console/runtime errors, broken assets/routes and relevant user flows. Document any checks unavailable in the environment.
