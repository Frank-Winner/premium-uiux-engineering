# Design systems, UI foundations and research guide

**Register update date:** 14 December 2026. This is a practical guide to stable design-system principles and a curated source register. It is not a comprehensive audit of every linked page or package. Product documentation, APIs, repositories, licences and package status can change; recheck current details when a decision or installation depends on them.

## 1. How to use design systems

A design system is a coordinated set of principles, foundations, tokens, components, patterns, content guidance and implementation rules. It is not merely a component library or a collection of attractive screens.

When designing a product:
1. Inspect the user's existing system first.
2. Identify the product's visual language, task needs and technology.
3. Select only relevant principles from external systems.
4. Avoid mixing unrelated visual languages without an intentional rationale.
5. Create or extend the smallest useful set of tokens and components.
6. Record meaningful deviations and the reason.

Do not copy a system wholesale simply because it is popular. Do not make every product look like Material, Apple, Atlassian or any other reference.

## 2. Core foundations

### Colour

Define brand palette separately from semantic roles. At minimum consider page/background, surface, elevated surface, primary/secondary text, muted text, border, focus, action, selected, success, warning, error and information. Check contrast in every meaningful state, including hover, disabled, overlays and dark mode if present. Provide chart palettes separately from interface status colours.

### Typography

Use a semantic type scale with display, page title, section heading, subheading, body, label, caption and data roles where appropriate. Specify family, weight, size, line height, tracking and responsive behaviour. Ensure font licence, language coverage, loading and fallback. Use typographic hierarchy, not arbitrary font-size variation.

### Spacing and layout

Establish a small spacing scale, content container logic, grid/gutter rules, breakpoints driven by content and consistent component padding. Keep exceptions intentional. Do not impose a 12-column grid on every product.

### Shape, border and elevation

Define radius and border vocabulary by component type. Elevation should indicate hierarchy, not decorate every surface. Use shadows carefully and preserve contrast. Different components can have different geometry if that supports their role and brand.

### Motion

Define motion roles (feedback, transition, orientation, status) and reduced-motion alternatives. Do not treat duration/easing values as universal. Use the project's existing motion system where present.

### Iconography and assets

Use a coherent family with consistent stroke/fill, optical size and alignment. Use imagery with clear purpose and provenance. An icon system is not a substitute for accessible labels.

## 3. Component-system foundations

A component should define anatomy, purpose, variants, states, behaviour, responsive handling and accessibility. Use design tokens rather than repeated arbitrary values. Establish when a pattern is a component, page template or one-off composition. Avoid both duplicated markup and premature abstraction.

Useful component groups include navigation, buttons, form fields, selection controls, feedback, overlays, data display, tables, charts, cards/list items, tabs, pagination, breadcrumbs and content patterns. Only build those needed by the product.

## 4. Practical design-system construction playbook

Use this sequence when the user asks to create or extend a design system. For an ordinary page task, do not build all of this infrastructure.

### A. Establish the system boundary

Decide what the system is intended to govern: one website, one application, a family of products, multiple brands, or a cross-platform product. Use the user brief. Do not assume a company-wide system is required when the task is one page.

Define:
- Supported product surfaces and platforms.
- Brand constraints and approved identity assets.
- Required themes or brands (only if requested).
- Framework and styling technology (user-specified or existing; never overridden).
- Design file/code ownership and naming conventions.
- What is in scope now and what remains future work.

### B. Use three token layers

A useful mental model:

1. **Base/foundation tokens:** raw palette steps, font families, spacing increments, radii, border widths, shadow primitives and motion values.
2. **Semantic tokens:** `text-primary`, `surface-default`, `action-primary`, `border-subtle`, `status-danger`, `focus-ring`.
3. **Component tokens (only when needed):** button height, input padding, dialog shadow, table row density, navigation width.

Semantic tokens should express purpose, not visual appearance alone. For example `text-on-primary` is more robust than `white-text`. Avoid creating component tokens that merely duplicate a semantic token without a real need.

### C. Define foundational scales

**Colour:** build tonal steps from the approved brand palette; assign foreground/background pairs; define interaction and status roles; test contrast. A full tonal palette is useful for larger systems but unnecessary for a tiny one-off interface.

**Typography:** define family, weight, scale, line height and use cases. Keep display/editorial roles distinct from compact UI/data roles where needed. Include multilingual fallbacks if the product requires them.

**Spacing:** select a consistent progression (often a small 4px- or 8px-based scale) and define page/section/component relationships. Avoid assigning every possible pixel value a token.

**Shape:** assign radius by role (e.g. control, card, overlay) rather than making every element equally rounded.

**Elevation:** define a restrained hierarchy for overlays, popovers and raised surfaces. Do not use shadow to fix weak grouping.

**Motion:** define a short vocabulary for feedback, state transition and navigation. Pair each nonessential motion with a reduced-motion alternative.

### D. Establish layout rules

Document max content widths, page gutters, grid logic, breakpoints, responsive transformations and density options. Use content-driven breakpoints. Do not copy a system's desktop grid into a different product without testing the real content.

### E. Establish component anatomy and behaviour

For each component specify:
- Purpose and when to use / not use.
- Anatomy and content order.
- Variants and sizes.
- States and transitions.
- Responsive behaviour.
- Accessibility and keyboard interaction.
- Content rules and truncation/overflow behaviour.
- Implementation source and version.

### F. Establish composition patterns

Patterns combine components into a task-specific arrangement. Examples: filterable resource list, detail-and-edit drawer, checkout summary, article template, admin data table. Document a pattern only when it recurs or has enough complexity to be shared. Do not promote every page section into a reusable pattern.

### G. Connect design and code

Keep the same token concepts across Figma and code. Define mapping for:
- Figma variables/styles → CSS variables or the specified styling system.
- Figma component/variant → code component/variant.
- Figma naming → code naming where practical.
- Assets → approved local/remote asset paths.

Do not assume a tool can generate a complete, production-ready mapping automatically. Review the result.

## 5. Practical component recipes

These are design-system starting points. Adapt them to the user's visual direction, content and stack.

### Buttons

Define primary, secondary, tertiary/ghost, destructive and link-like actions only as needed. Specify height, horizontal padding, radius, icon gap, typography, focus ring and hover/pressed/disabled/loading states. Keep label text concise. Do not use the same visual weight for every action. Loading must not cause a large layout shift.

### Text fields

Define label, optional/required indicator, hint, input, clear button (if relevant), error and success message. Set minimum height, internal padding, border, focus and disabled/read-only states. Keep labels visible. A placeholder may provide an example but is not the label.

### Selects, comboboxes and autocomplete

Choose the native select or a custom widget based on the needed behaviour. Define selection, search, no result, loading, disabled and error states. Specify keyboard model, option labelling, popup positioning and mobile behaviour. Do not implement a custom combobox unless the complexity is necessary and the full keyboard behaviour can be tested.

### Checkboxes, radios and switches

Use a checkbox for independent options, radio group for one choice among a set, and switch for an immediate on/off setting when that mental model fits. Provide a generous clickable label and clear selected/focus/disabled states. Do not use a switch merely because it looks modern.

### Navigation

Define hierarchy, current/active state, expanded/collapsed state, focus, responsive transformation and overflow handling. Distinguish primary navigation from contextual tabs and in-page anchors. Use a menu widget only when menu semantics actually apply.

### Tabs

Use when users switch between peer views within the same context. Do not use tabs to disguise unrelated routes or hide essential sequential steps. Specify keyboard behaviour, selected state and small-screen overflow/scroll strategy.

### Dialogs and drawers

Define trigger, title, purpose, focus entry/return, dismissal, scroll containment, footer action hierarchy and responsive behaviour. Use dialogs for focused interruptions; drawers for contextual side work when that is clearer. Avoid stacked modal layers.

### Toasts and banners

Use toast for brief non-blocking feedback and banner for a persistent page-level condition or message. Define announcement, duration, dismissal and stacking. Critical errors and consequential confirmations should not disappear before users can act.

### Cards and list rows

A card groups a coherent object or action. A list row supports scanning and comparison. Define hit area, information hierarchy, optional media, metadata, actions and selected state. Avoid making every content group a card.

### Tables

Define density, column priorities, header alignment, row actions, sort state, selection state, empty/loading/error state and responsive behaviour. Support clear focus for interactive cells. Keep bulk actions and row-level actions distinct.

### Charts

Define purpose, series, units, axes, labels, tooltip, data freshness and accessible summary. Choose colour for distinguishability and meaning. Do not use charts where a table or direct statement is clearer.

## 6. State and variant discipline

Variants should represent meaningful differences in function, size, emphasis or content. States represent the current condition of an instance. Do not create variants for every colour/style combination if semantic tokens or properties can express them cleanly.

State matrix to consider: default, hover, focus-visible, pressed, selected, expanded, loading, disabled, error, success, empty and read-only. Select only applicable states. Verify state transitions against real interaction behaviour.

## 7. Density and responsive system behaviour

Some products need compact, comfortable and spacious density. Define density modes only if there are real user contexts (e.g. high-volume administrative work). Do not make the entire design system dense simply because it contains tables.

Responsive system documentation should specify what changes, not just breakpoint numbers: navigation transforms, columns collapse, controls stack, tables adapt, media crops change and actions move. Check content and focus order.

## 8. Theme and brand extension

A theme changes semantic token assignments, not every component individually. Support multiple themes only when needed. Check text, surfaces, borders, focus, states, charts, overlays and images separately in each theme. Never create dark mode by blind colour inversion.

For multi-brand work, keep shared semantics and component behaviour while allowing controlled brand token sets. Avoid duplicating every component for each brand unless the interaction/structure genuinely differs.

## 9. Design-system acceptance

- Token names describe role and purpose.
- Contrast works across themes and states.
- Typography is readable and consistent.
- Components have clear anatomy and meaningful variants.
- Components expose all relevant interaction states.
- Patterns solve repeated user tasks rather than decorative layout preferences.
- Figma and code token concepts map consistently.
- The system is not larger than the product needs.
- A developer can identify approved components, tokens and usage guidance.

## 10. Choosing a system or library

Consider:
- Fit to product and user tasks.
- User-specified stack and styling framework (locked).
- Existing codebase and design tokens.
- Accessibility quality and documented interaction patterns.
- Customization and visual distinctiveness.
- Framework/runtime compatibility.
- Package maintenance, version, release notes and migration status.
- Licence and redistribution requirements.
- Bundle size, dependency graph and performance.
- Team familiarity and long-term maintenance.

A design system can be used as inspiration without adopting its code. A React primitive library cannot be installed in a PHP-only interface. A component library may be technically compatible but visually unsuitable.

## 11. Curated systems and what to learn from them

### Material Design 3

Source: https://m3.material.io/

Useful for semantic colour roles, dynamic theming concepts, component foundations, layout, typography and state consistency. It is a complete design language, not a universal visual template. Use concepts selectively when another brand/system is required.

### Apple Human Interface Guidelines

Source: https://developer.apple.com/design/human-interface-guidelines/

Useful for hierarchy, content-first layout, typography, platform conventions, adaptability and interaction principles. Many details are Apple-platform-specific; adapt the underlying reasoning to web rather than copying platform controls blindly.

### Atlassian Design System

Source: https://atlassian.design/

Useful for product/SaaS design foundations, content design, tokens, navigation, component patterns and dense work applications. Its conventions are shaped by Atlassian products; evaluate fit before reuse.

### IBM Carbon

Source: https://carbondesignsystem.com/  | Repository: https://github.com/carbon-design-system/carbon

Useful for enterprise experiences, complex forms, data-heavy screens, tables, content density and systematic components. It has a distinct enterprise visual language and extensive implementation choices; do not install it automatically.

### Microsoft Fluent 2

Source: https://fluent2.microsoft.design/  | Repository: https://github.com/microsoft/fluentui

Useful for motion principles, component states, accessibility and cross-product consistency. Identify the precise Fluent generation and package before implementing; do not mix APIs across versions.

### GitHub Primer

Source: https://primer.style/

Useful for developer-focused products, tokens, dense lists/tables, navigation and component composition. Check the exact Primer package and current maintenance guidance; status can differ across Primer CSS, React and other implementation packages.

### Shopify Polaris

Source: https://shopify.dev/docs/api/polaris

Useful for commerce administration workflows, merchant tasks, forms, resource lists and clear product operations. Check current supported implementation. Do not assume an archived or deprecated package is suitable for new work.

### GOV.UK Design System

Source: https://design-system.service.gov.uk/

Useful for task-focused forms, validation, content clarity, error recovery and practical service patterns. It is designed for government services; adapt interaction principles, not its visual identity, unless the project calls for it.

## 12. UX research and inspection guidance

### Nielsen Norman Group

https://www.nngroup.com/articles/ten-usability-heuristics/

Use the ten usability heuristics as inspection prompts: system status, match to the real world, user control, consistency, error prevention, recognition, efficiency, minimalist relevance, error recovery and help/documentation. Heuristics are rules of thumb, not evidence that a design has been validated with actual users.

### Baymard Institute

https://baymard.com/research/methodology

Useful for ecommerce research methods and checkout/product discovery issues. Some detailed findings are paid; do not claim to have read material that is not accessible. Findings focused on commerce should not be generalized to every product.

### W3C/WAI

https://www.w3.org/WAI/  | WCAG 2.2: https://www.w3.org/TR/WCAG22/

Use for normative accessibility success criteria and understanding documents. Accessibility is not a visual design system; combine standards with semantic implementation and testing.

### WAI-ARIA Authoring Practices Guide

https://www.w3.org/WAI/ARIA/apg/

Use for keyboard patterns and semantics of complex widgets. Prefer native HTML where it already provides the required behaviour. ARIA patterns do not define visual styling.

## 13. Component and implementation resources

### shadcn/ui

https://github.com/shadcn-ui/ui  | Docs: https://ui.shadcn.com/

Source-owned, composable UI components and registry patterns. Its current v4 registry includes Base UI and Radix bases plus separate style-token definitions. Useful for studying component anatomy, named variants, semantic CSS tokens, form-field composition and code ownership. It is React-oriented; do not copy its Tailwind/React code or CLI into an incompatible stack. See `references/open-source-ui-patterns.md` for the audited source files and extracted practices.

### Radix Primitives

https://github.com/radix-ui/primitives  | Docs: https://www.radix-ui.com/primitives

Low-level, unstyled React primitives focused on accessible interaction behaviour. Useful for dialog focus management, keyboard patterns, menu/select semantics, controlled state and complex overlay behaviour. It is not a visual design system and is not a fit for non-React projects. See `references/open-source-ui-patterns.md` for the audited implementation and acceptance patterns.

### Adobe React Aria

https://react-spectrum.adobe.com/react-aria/

Accessible React interactions and components. Distinguish React Aria components/hooks and React Spectrum design-system layers. Use only where the user stack and project needs fit.

### Tailwind CSS

https://tailwindcss.com/docs

Utility-first styling system. Use when requested or already adopted; do not replace the user's CSS/Bootstrap/Sass system. Check version-specific setup and configuration before changing project files.

### Bootstrap

https://getbootstrap.com/docs/

A responsive CSS/component framework with grid, utilities and components. Use the version the user specified or the one already installed. Do not mix versions or replace custom project styling without authorization.

### Lucide

https://lucide.dev/  | Phosphor: https://phosphoricons.com/  | Heroicons: https://heroicons.com/  | Tabler: https://tabler.io/icons

Use a single appropriate icon family and its documented import/usage approach. Verify licence, package and current API before installation.

### Motion

https://motion.dev/  | GSAP: https://gsap.com/docs/v3/

Use for advanced animation only when the project and task justify it. Simple CSS transitions are often sufficient. Confirm framework compatibility, current APIs and licence for the exact package.

### Chart options

Chart.js: https://www.chartjs.org/docs/  | Apache ECharts: https://echarts.apache.org/  | Recharts: https://recharts.org/  | D3: https://d3js.org/

Select according to chart complexity, interactivity, accessibility, framework, data volume and existing stack. Do not add a chart library when a simple table or CSS visualization is more appropriate.

## 14. Standards and platform references

- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Understanding WCAG 2.2: https://www.w3.org/WAI/WCAG22/Understanding/
- APG: https://www.w3.org/WAI/ARIA/apg/
- MDN `prefers-reduced-motion`: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
- MDN web performance: https://developer.mozilla.org/en-US/docs/Web/Performance
- Figma MCP introduction: https://developers.figma.com/docs/figma-mcp-server/
- Figma MCP tools: https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/
- Agent Skills specification: https://agentskills.io/specification
- VS Code Agent Skills: https://code.visualstudio.com/docs/agent-customization/agent-skills

## 15. Evidence classification

When research matters, label the source type:
- Normative standard/specification.
- First-party product/design guidance.
- Published research or research methodology.
- Repository/package evidence.
- Vendor-selected testimonial.
- Visual inspiration.

Do not present vendor testimonials as independent research. Repository activity does not prove security, accessibility or suitability. A design-system guide explains its own approach; it does not prove that approach is best for every user.

## 16. When to research externally

Use this guide as the default for stable principles. Research externally only when:
- The user explicitly requests research or comparison.
- Package version, API, maintenance, licence, migration or deprecation status affects the implementation.
- Current platform/tool capability or access requirements matter.
- A niche domain requirement is not covered by the brief or this guide.
- A material claim is uncertain and must be verified.

Record the exact source and check date for material decisions. Do not research every listed system for a simple task.
