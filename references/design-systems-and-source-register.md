# Design systems and source register

**Reference check date:** 12 December 2026. Links and package status can change; revisit live sources before using a library or relying on version-specific guidance.

## Agent Skills packaging standard

- [Agent Skills specification](https://agentskills.io/specification) — required `SKILL.md` YAML frontmatter, folder naming, optional `references/` and `assets/` directories, progressive disclosure and validation guidance. The package follows its required `name`/`description` fields and keeps the main skill instructions below 500 lines.

## How to interpret this register

The purpose is to learn from credible, primary sources without copying an entire design language into every product. Select sources according to the task. Do not treat endorsements, vendor testimonials, stars or popularity as independent evidence of quality.

Evidence types:

- **Standard/specification:** normative requirements or a published technical specification.
- **First-party design guidance:** a company documents how it designs its own products.
- **Research:** published study, usability test or documented research method.
- **Repository evidence:** source code, maintenance notice, releases, issues and license.
- **Vendor testimonial:** a quote selected and published by the vendor; useful context, not independent verification.
- **Inspiration:** visual or interaction example; not proof of usability or accessibility.

## Core design systems

| Source | Strongest use | Evidence type | Limitations and cautions |
|---|---|---|---|
| [Material Design 3](https://m3.material.io/) | Colour roles, theming, component foundations and coherent visual tokens. | First-party design guidance. | A distinct product language, not a universal visual template. Material principles can inform custom brands without copying Material styling. |
| [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) | Hierarchy, layout, typography, content density, adaptability and platform interaction. | First-party platform guidance. | Many recommendations are Apple-platform-specific. Do not transplant iOS controls into web UI without reason. |
| [Atlassian Design System](https://atlassian.design/) | SaaS/product UI, foundations, design tokens, component composition and content design. | First-party design guidance; internal product use described by Atlassian. | Optimized for Atlassian's ecosystem. Testimonials on its site are vendor-published and not independent studies. |
| [GitHub Primer](https://primer.style/) | Developer/product interfaces, foundations, tokens and React/server-rendered patterns. | First-party guidance and repositories. | Check the exact package. Primer CSS README states it is in KTLO mode and directs users to Primer React or View Components for fuller patterns; do not generalize this status to the whole Primer system. |
| [IBM Carbon](https://carbondesignsystem.com/) | Enterprise software, data-heavy layouts, complex forms and information-dense interfaces. | First-party guidance and [active repository](https://github.com/carbon-design-system/carbon). | It is an enterprise design language; use its structure and component guidance selectively for other product types. |
| [Microsoft Fluent 2](https://fluent2.microsoft.design/) | Motion principles, duration/easing, hierarchy, consistency and accessibility guidance. | First-party design guidance. | Distinguish the exact Fluent version and implementation package. A motion principle does not automatically justify an effect in a different brand. |
| [Shopify Polaris](https://shopify.dev/docs/api/polaris) | Shopify merchant/admin experiences and commerce app conventions. | First-party design guidance and implementation. | The former `Shopify/polaris-react` repository is archived/deprecated. Shopify points new app development to Polaris Web Components. Check current documentation; do not recommend the archived React package for new work. |

## UX, patterns and research

| Source | Strongest use | Evidence type | Limitations |
|---|---|---|---|
| [Nielsen Norman Group: 10 usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) | Broad inspection prompts for visibility, consistency, error prevention, recovery and recognition. | Published UX heuristics; last review date is shown on the source. | Heuristics are rules of thumb, not a layout recipe or substitute for user testing. |
| [GOV.UK Design System patterns](https://design-system.service.gov.uk/patterns/) | Task-specific service patterns with written guidance and coded examples. | Public-service design guidance and pattern documentation. | Context is government services; verify applicability and evidence before adapting to commercial products. |
| [Baymard research methodology](https://baymard.com/research/methodology) | Ecommerce usability testing, benchmarking and checkout/product discovery issues. | Research methodology disclosed by Baymard. | Detailed research access is partly paid. Do not claim to have read findings that are unavailable. Ecommerce-focused, not universal. |
| [Apple HIG Layout](https://developer.apple.com/design/human-interface-guidelines/layout) | Reading order, grouping, hierarchy and adaptation across sizes. | First-party platform guidance. | Platform-specific details need adaptation for web. |

## Component behaviour and implementation references

| Source | Strongest use | Evidence type | Limitations |
|---|---|---|---|
| [WAI-ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) | Expected roles, states and keyboard interaction for complex widgets. | W3C/WAI implementation guidance. | APG patterns are not visual design systems. Follow the pattern only when the widget semantics match; native HTML may be simpler and more robust. |
| [Radix Primitives](https://www.radix-ui.com/primitives) | Unstyled React primitives with interaction, focus and keyboard behaviour. | Documentation and [public repository](https://github.com/radix-ui/primitives). | React-specific; not a universal dependency. Check version and component suitability. |
| [Adobe React Aria](https://react-spectrum.adobe.com/react-aria/) | Accessible React interactions, adaptable components and behaviour. | Documentation and [public repository](https://github.com/adobe/react-spectrum). | React ecosystem; distinguish React Aria components/hooks and the broader React Spectrum system. |
| [Motion](https://motion.dev/) | Coordinated React animation and gestures when complexity warrants it. | Library documentation and implementation. | Not required for simple CSS transitions; evaluate dependency and runtime cost. |

## Motion, accessibility and web platform references

- [Fluent 2 Motion](https://fluent2.microsoft.design/motion) — functional, natural, consistent and appealing motion; duration/easing, hierarchy and accessibility guidance. First-party design guidance.
- [60fps.design](https://60fps.design/) — the site visible in the user's second screenshot. Use as inspiration/discovery only. Inspect examples in context; do not treat popularity or visual polish as evidence of usability.
- [MDN: `prefers-reduced-motion`](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion) — web platform implementation reference.
- [MDN: CSS performance](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS) and [animation performance](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Animation_performance_and_frame_rate) — performance considerations and techniques.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) — normative web accessibility standard.
- [Understanding WCAG 1.4.3 Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum) — interpretation and contrast techniques.
- [WAI-ARIA APG: Keyboard Interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) — focus and keyboard interaction guidance.

## GitHub repository checks

The following repository facts were checked through GitHub repository metadata and/or project README on 12 December 2026. Treat status as a snapshot, not a promise of future maintenance.

| Repository | Checked observation | Implication |
|---|---|---|
| [primer/css](https://github.com/primer/css) | Repository is not archived; README explicitly says project is in KTLO mode and directs fuller patterns to Primer React or View Components. | Do not use Primer CSS as the default actively developed component implementation. |
| [primer/react](https://github.com/primer/react) | Repository is not archived at check time. | Inspect package releases and compatibility before adoption. |
| [carbon-design-system/carbon](https://github.com/carbon-design-system/carbon) | Repository is not archived at check time; repository declares Apache-2.0. | Potential implementation source for compatible Carbon-based projects; verify packages/versions. |
| [microsoft/fluentui](https://github.com/microsoft/fluentui) | Repository is not archived at check time; README describes multiple web projects/versions. | Identify the exact Fluent project and version. Do not mix migration generations blindly. |
| [radix-ui/primitives](https://github.com/radix-ui/primitives) | Repository is not archived at check time; README describes low-level accessible primitives. | React-oriented primitives; evaluate per component. |
| [adobe/react-spectrum](https://github.com/adobe/react-spectrum) | Repository is not archived at check time; README describes adaptive, accessible UX libraries. | Evaluate the relevant React Aria package, not the repository name alone. |
| [Shopify/polaris-react-archive](https://github.com/Shopify/polaris-react-archive) | Repository is archived; README says the React library is deprecated and points new Shopify app work to Polaris Web Components. | Do not recommend the archived React library for new development. |

A repository's recent commit does not prove API stability, accessibility, security or suitability. Inspect releases, migration notices, issue activity, license, package downloads where relevant, and the project's own docs.

## Source and testimonial policy

The skill prioritizes primary documentation, published standards, source code and disclosed research methodology. Testimonials published by a vendor may be recorded as vendor-published testimonials, but they are not independently verified simply because the quoted person's identity is searchable. Do not use testimonials as proof of performance, usability or superiority.

## Rechecking

Recheck the source before making version-specific recommendations, installing a package, or relying on current API details. Record the verification date and exact package. Do not silently update project dependencies based on a research link.
