# Frontend implementation

## Inspect before changing

For an existing project, inspect:

- Framework, language, build system, routing and app entry points.
- Existing page/component structure and shared layouts.
- Design tokens, global styles, typography, icon set and asset conventions.
- Existing component and animation libraries and versions.
- Responsive patterns, accessibility primitives and test tooling.
- Naming conventions, coding style and project-specific constraints.

Do not rebuild the UI in a parallel directory or introduce a replacement framework without explicit authorization. Patch the existing implementation in the smallest coherent way.

## Stack selection

Use the current stack. If choosing a new stack is genuinely in scope, compare options against project requirements, team familiarity, accessibility, maintenance, performance and deployment constraints. Explain any dependency added and why simpler native capabilities are insufficient.

Examples:

- **Vanilla HTML/CSS/JavaScript or PHP-rendered pages:** use semantic HTML, native controls, CSS custom properties, progressive enhancement and focused JavaScript. PHP does not prevent a polished frontend.
- **React:** follow the existing component architecture and design system. Consider Radix or React Aria only for interaction primitives where their behaviour is needed and compatible.
- **Other frameworks:** use the framework's existing accessible components or a proven compatible primitive set. Do not force React libraries into another stack.

## Implementation rules

1. Separate content, structure, styles and behaviour according to the project's architecture.
2. Use semantic HTML first. Add ARIA only when native semantics are insufficient; incorrect ARIA is worse than no ARIA.
3. Keep state transitions explicit. A visual state must reflect the real application state, not a timer or cosmetic toggle that lies about completion.
4. Make every visible control functional or clearly non-interactive. Do not render dead buttons, fake links or decorative controls that look actionable.
5. Use design tokens rather than scattered repeated raw values. Avoid unscoped overrides that destabilize shared components.
6. Keep responsive styles and component variants maintainable. Avoid hard-coded heights that clip dynamic content.
7. Use proper image dimensions, responsive sources and loading priorities. Do not lazy-load the above-the-fold primary image when doing so harms perceived loading; do not eager-load every offscreen image.
8. Load fonts responsibly and avoid layout shifts. Respect licenses and the existing asset policy.
9. Use event handling and state management consistent with the framework. Do not attach duplicate handlers or create memory leaks.
10. Keep JavaScript proportional to the interaction. Do not use a large animation dependency for a simple hover transition.
11. Provide useful loading, empty, error, success and disabled states where the task requires them.
12. Preserve security and privacy requirements. Never put secrets or sensitive business logic in frontend code.

## Library evaluation gate

Before adding a package, verify the exact package (not only its parent design system):

- Is it maintained and documented?
- Is the version compatible with the project's framework and runtime?
- Is its license acceptable?
- Does the project already include an equivalent?
- Does it offer meaningful accessibility/behaviour benefits?
- What is its bundle, runtime and maintenance cost?
- Is there a migration or deprecation notice?

Do not rely on stars, marketing claims, testimonials or a repository's last commit alone as proof of suitability.

## Handoff

For substantial implementation, describe modified files, components, tokens, dependencies, important interaction contracts, responsive rules, commands/tests run and limitations. Do not claim a test passed unless it was actually run and its result inspected.
