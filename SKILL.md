---
name: premium-uiux-engineering
description: Plan, design, implement, and review polished, premium-feeling user interfaces and frontends for websites and applications. Use when creating or improving UI/UX, layouts, design systems, responsive interfaces, interactive components, motion, or frontend implementation. Works across existing technology stacks and compatible Agent Skills environments.
metadata:
  version: "1.0.0"
---

# Premium UI/UX Engineering

## Purpose

Produce interfaces that are purposeful, distinctive, usable, accessible, responsive, technically sound, and visually coherent. Premium quality comes from good product understanding, information architecture, typography, spacing, content, consistency, detail, and reliable behaviour—not from adding effects or fashionable styling indiscriminately.

## Non-negotiable principles

1. **Understand before styling.** Establish the product, users, primary tasks, constraints, brand and success criteria before choosing a visual direction.
2. **Structure before decoration.** Information architecture, content hierarchy, user flows and page composition precede detailed visual styling.
3. **Judge before applying.** Treat design systems, colour ratios, component patterns and motion examples as references, not mandatory recipes.
4. **Design for the whole state model.** A component is not complete when its default appearance is complete. Define focus, active, disabled, loading, empty, error, success, expanded/collapsed and other relevant states.
5. **Preserve the project.** For existing products, inspect the codebase, current design language, components, routing and responsive behaviour first. Extend the established system unless a documented reason justifies change. Do not create parallel or replacement UI systems without authorization.
6. **Keep the stack.** Use the project's actual framework and conventions. Do not introduce React, an animation library, a component library or a build tool merely because a reference uses it.
7. **Function beats spectacle.** Every interaction must work and communicate a meaningful state. Visual effects must not hide content, delay tasks, or replace clear feedback.
8. **Accessibility is part of design.** Target WCAG 2.2 AA for web work unless the project specifies a stricter standard. Respect keyboard, touch, assistive technology, contrast and reduced-motion needs.
9. **No generic AI decoration.** Do not default to centred hero sections, repeated card grids, gradient blobs, glassmorphism, oversized pill controls, random floating ornaments, excessive shadows, or gratuitous animation. Use them only when they fit a defensible design rationale.
10. **Verify the rendered result.** Do not claim responsiveness, accessibility, visual fidelity or working interactions based only on source code inspection.

## Operating modes

Identify the mode from the request and project context:

- **New product:** build the experience and visual system from the requirements.
- **Existing product:** inspect and preserve its current architecture and design language; make the smallest coherent extension or correction.
- **Design-to-implementation:** treat supplied Figma frames, screenshots, design tokens and approved assets as the visual authority. Identify ambiguities rather than silently redesigning them.
- **UI review/refinement:** diagnose problems against user tasks, hierarchy, consistency, accessibility and implementation quality before proposing changes.

If important information is missing, make a clearly labelled, low-risk assumption where possible. Ask only when the missing fact materially changes the design or implementation.

## Required workflow

Follow these stages in order. Iterate when testing reveals a problem; do not treat the sequence as a rigid waterfall.

### 1. Discover the product

Read `references/product-discovery-and-design-brief.md`. Capture:
- Product type, audience, context of use and user goals.
- Primary tasks, business goals and critical conversion or completion paths.
- Content, page and feature requirements.
- Brand identity, existing assets and design references.
- Target devices, localization needs and accessibility expectations.
- Existing code, framework, dependencies, design tokens and constraints when applicable.

Do not invent requirements, user research findings, brand facts, testimonials or analytics.

### 2. Define UX and information architecture

Read `references/ux-and-information-architecture.md`. Map navigation, content groups, task flows, page purposes, key decisions, empty/error/recovery paths and success outcomes. Choose patterns because they solve a user problem, not because a template commonly contains them.

### 3. Plan layout and responsive behaviour

Read `references/layouts-and-responsive-design.md`. Establish page structure, content priority, grid/container logic, component placement, density, responsive transformations and likely edge cases before polishing individual components. Produce a sitemap, page outline, wireframe or equivalent plan proportional to project size.

### 4. Set the visual direction

Read `references/visual-direction-and-colour.md` and `references/typography-content-and-imagery.md`. Define a coherent visual direction and semantic design tokens. Evaluate the supplied 60–30–10 reference as a heuristic; do not force it. Explain unusual choices and preserve approved brand constraints.

### 5. Define components and states

Read `references/components-and-interaction-states.md`. Create a component inventory based on required tasks and pages. For each important component, define purpose, hierarchy, states, behaviour, responsive handling and accessibility. Reuse existing project components where sound.

### 6. Select motion deliberately

Read `references/premium-motion-catalogue.md`. Consider the 20 techniques captured in the user's supplied video, then select only those that improve comprehension, feedback, orientation, continuity or appropriate delight. State the purpose, trigger, duration/easing approach, reduced-motion alternative and fallback. Never add effects merely to demonstrate the catalogue.

### 7. Implement in the existing stack

Read `references/frontend-implementation.md`. Use semantic HTML and the project's supported technology. Keep layout, styling, state and behaviour maintainable. Build real interactions, not click-looking decorations. Do not add dependencies before checking existing capabilities and project constraints.

### 8. Review and refine

Read `references/accessibility-performance-and-qa.md`. Inspect actual rendered pages at representative viewport sizes when tools are available. Test keyboard and touch interactions, meaningful component states, responsive behaviour, accessibility and performance. Record what was tested, what failed and what could not be verified.

## Required project outputs

Scale the documentation to the size of the task. For substantial design or build work, provide:

- Product/design brief and assumptions.
- Information architecture and important user flows.
- Page/layout plan, including responsive behaviour.
- Visual direction and semantic token set.
- Component inventory and interaction/state specifications.
- Implementation decisions and dependencies added (with reasons).
- QA findings, limitations and remaining issues.

For a small UI change, do not create unnecessary paperwork; still apply the relevant checks.

## Reference-use rules

- Start with the project's own design files and documentation when they exist.
- Use official design-system documentation for its own rules; do not blend conflicting systems into one unprincipled visual language.
- Check the exact repository/package's maintenance status, release activity, framework compatibility, license and migration guidance before recommending installation.
- Distinguish normative standards, first-party design guidance, empirical research, repository evidence, and vendor-published testimonials. A testimonial is not independent proof.
- Record the source, claim supported, evidence type, limitations and verification date when research materially informs a decision.
- Read `references/design-systems-and-source-register.md` for the curated starting set. Recheck live sources for time-sensitive package or API decisions.

## Completion standard

A design is not complete because it looks attractive in one viewport. It is ready for handoff only when its purpose, hierarchy, visual system, interaction behaviour, responsive changes and relevant accessibility/performance checks have been reviewed. If browser, build, assistive-technology or user-testing tools are unavailable, state that limitation plainly instead of claiming verification.
