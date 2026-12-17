# Changelog

## 2.0.0 — 14 December 2026

Major rebuild around the original developer goal: a product-agnostic UI/UX design and frontend-engineering skill that supports Figma, frontend implementation and backend integration when tools and permissions allow.

### Added
- Explicit, non-negotiable user-specified stack protection.
- Developer-owned brief and scope control; no autonomous product decisions beyond delegated authority.
- Efficient reference loading and research policy to reduce unnecessary context, token and time use.
- Detailed visual design, layout, typography, colour, asset, icon, component, motion and design-system guidance.
- Figma capability-aware workflows: write-capable, read-only and unavailable.
- Frontend engineering and backend integration guidance across user-selected technologies.
- Product-agnostic UX patterns with examples that are not a closed product list.
- Evidence-based visual QA and concise reporting rules.
- Expanded evaluation scenarios, rubric and stack/scope regression tests.

### Retained and clarified
- The 20 motion labels transcribed from the user's supplied video.
- 60–30–10 as an optional visual-balance heuristic, not a mandatory formula.
- Accessibility, responsive design, existing-project preservation and no-generic-decoration principles.

### Compatibility note
- Agent Skills are portable as a folder convention, but host discovery paths, tools, permissions and optional features vary. Verify the target agent's current documentation.

## 2.1.0 — 15 December 2026

Consolidated execution-control and implementation-quality release based on three frontend test outputs and a source-level audit.

### Added
- Mandatory time-box, bounded research/asset sourcing, one-retry tool discipline, focused QA and explicit stop rules.
- Audited open-source implementation patterns distilled from shadcn/ui and Radix Primitives without making either a default dependency or overriding the user's stack.
- Backend-aware form integration contract: visible labels, stable IDs, actual payload `name` keys, native types, browser hints, enum values, constraints, field errors, file transport and request-state verification.
- Enforceable default typography acceptance thresholds and stricter brand/image matching checks.
- Figma tool discovery, permission checks, exact-operation retry limits and post-write read-back verification.
- Updated host-specific installation locations for VS Code Copilot, Claude Code, Codex and Claude.ai ZIP upload.
- Regression tests for tool discipline, visual readability, assumptions, source pattern adoption and API form mapping.

### Corrected
- The 2.0 guidance was too qualitative: it recommended efficiency and readability but did not establish strict operating limits or enough measurable acceptance criteria.
- Backend form guidance did not make `name`-to-payload mapping a mandatory requirement.
- Figma guidance did not explicitly prevent unrelated-tool probing after Figma capability failures.

### Compatibility and validation boundary
- The audited repositories are implementation references only; their React/Tailwind dependencies are not adopted by this skill.
- Local package validation was run. Official `skills-ref validate`, installation/activation in Copilot, Claude and Codex, actual Figma read/write operations and an independent generated-product browser evaluation remain unverified for this release.
