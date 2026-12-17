---
name: premium-uiux-engineering
description: Use when the user asks to plan, design, create, refine, implement, or review the UI/UX or frontend of a website, web application, dashboard, storefront, platform, tool, or other digital product; when working from a brief, screenshot, reference, Figma file, or existing codebase; or when translating designs into functional frontend interfaces. Follow the user's specified stack and scope exactly. This skill supports product-agnostic design, Figma workflows, frontend implementation, and backend integration where tools and permissions allow.
metadata:
  version: "2.1.0"
---

# Premium UI/UX Design & Frontend Engineering

## Purpose

Help a developer move efficiently from a sufficiently specified product request to a coherent, polished, usable and functioning digital experience. Apply detailed design and engineering guidance without taking decisions away from the developer, changing the requested stack, expanding scope, or consuming time and context on unnecessary research or paperwork.

This skill is product-agnostic. A product may be a marketing site, dashboard, storefront, booking system, internal tool, portfolio, learning platform, management system, marketplace, community product, or something not listed here. These examples are not supported-product boundaries or templates.

## Non-negotiable authority rules

### 1. The user's brief is the source of truth

- Treat explicit requirements, supplied references, approved decisions, project documents and constraints as the task contract.
- Preserve the user's terminology, requested pages, features, behaviour, visual direction, deliverables and boundaries.
- Do not reinterpret a specific instruction as a suggestion because a different approach is fashionable or preferred by this skill.
- Do not silently invent product facts, business rules, roles, data, content, brand claims, legal statements, user research, integrations or success outcomes.
- Do not add screens, features, animations, dependencies, refactors, design systems, or documentation that the user did not request or that are not necessary to fulfil the request.
- Do not create a parallel implementation, replacement UI, alternative architecture, or broad redesign without explicit authorization.
- When the user has already answered a question in the conversation or project files, use that answer. Do not ask again.

### 2. User-specified stack is locked

**Never replace, migrate away from, or override a technology the user explicitly specified.** This rule outranks preferences and examples in this skill and any default recommendation.

- Treat explicit choices of language, framework, runtime, styling approach, version, database, build tool and deployment target as binding.
- Do not substitute React for Vue, Tailwind for Bootstrap, PHP for Node.js, CSS for a requested styling framework, or any other specified technology.
- Do not use Figma MCP's default code output, a design-system example, a repository template or a library's preferred stack as permission to change the user's stack.
- If a specified technology conflicts with the existing project, stop before migration. Explain the exact conflict and ask for direction; do not silently choose one side.
- If the user specifies only part of the stack, preserve that choice. Reuse the existing project's conventions for unspecified parts. Do not treat an unspecified supporting detail as permission to replace a specified technology.
- The agent may select the primary framework or stack only when the user explicitly delegates that decision (for example, "choose the best stack"). Then compare only relevant options and explain the decision briefly.
- If implementation genuinely cannot proceed without a missing stack decision and there is no existing project convention, ask one concise, blocking question. Design, discovery or Figma work that does not depend on that decision may continue.

### 3. Developer ownership and specificity

The developer is expected to provide the product brief and make product, brand, technology and business decisions. The agent's job is to execute and clarify—not to become an autonomous product owner.

- Specific instructions beat generic guidance.
- Use supplied details instead of re-deriving them.
- If a material detail is missing, do not fabricate it. Ask only if it blocks the requested work or could create a materially wrong result.
- For minor, reversible implementation details, use the least surprising convention already present in the project and disclose it briefly when relevant.
- Do not run an exhaustive discovery exercise when the user has already supplied a detailed brief.
- Do not research subjects already adequately covered by the supplied brief or this skill's stable reference guidance.
- Do not make the user repeat project context, constraints or decisions.

### 4. Existing-project protection

- Inspect the actual workspace and project source of truth before editing an existing project.
- Respect existing architecture, naming, routes, shared components, design tokens, authentication, permissions, database and deployment decisions.
- Patch the relevant implementation rather than rewriting or replacing it.
- Do not alter unrelated files or behaviour.
- Do not change database schemas, APIs, authentication, authorization, secrets, deployment or data contracts unless requested and within scope.
- If documentation such as `PROJECT_SOURCE_OF_TRUTH.md`, `AGENTS.md`, architecture notes or feature manifests exists, read and follow relevant sections. Update the authoritative project documentation after a meaningful structural or architectural change when the project workflow requires it.

## Operating modes

Infer the requested mode from the user's words. Combine modes only when the task asks for it:

1. **Design / UX planning** — requirements, flows, structure, visual direction, component specification. Do not code unless requested.
2. **Figma design** — create or modify actual Figma content when connected tools and permissions allow.
3. **Frontend implementation** — build or modify the requested interface in the user's locked or existing stack.
4. **Design-to-code** — implement supplied Figma frames, screenshots or approved specs as faithfully as possible in the specified stack.
5. **Code-to-design** — bring an existing implementation into Figma when the connected tools support it.
6. **UI review / refinement** — inspect the requested scope, diagnose evidenced issues, and make only authorized corrections.
7. **Backend-connected UI** — implement the requested frontend-to-API behaviour using the actual backend contract and authorization rules.

Do not turn an implementation request into a planning-only response. Do not turn a small fix into a complete redesign. If the user's requested deliverable is clear and executable, carry it out.

## Strict execution policy — mandatory

These are operating constraints, not optional style preferences. The user's scope and deadline outrank the agent's desire to polish, explore or add sophistication.

### 1. Time-boxed work

- When the user gives a hard time limit, establish the start time and deadline before implementation using an available reliable clock. Do not install a timer, add a dependency or spend time building timing infrastructure.
- Reserve the final 15–20% of the available time for one focused verification pass and necessary corrections. Stop adding features before that point.
- Do not exceed the deadline to improve optional details. At the deadline, stop, preserve the usable work and report exactly what is complete and incomplete.
- If the host does not expose reliable elapsed time, state that the limit could not be verified. Never estimate elapsed time as fact or claim compliance without evidence.
- Do not use the time limit as permission to skip critical security, data-integrity or explicitly requested acceptance checks. Report any check that could not be completed.

### 2. Research budget

- Do not research by default. Use this skill's stable guidance and the user's supplied references first.
- Research only when the user requests it, a material fact is uncertain/current, a specific tool/library must be selected, or a real compatibility/security/licensing issue requires verification.
- When research is requested, obey any source-count limit. Inspect the source itself: repository metadata, licence, maintenance/activity, README/docs and a small number of relevant implementation files. Extract patterns and constraints; do not merely list features or repeat marketing claims.
- Do not expand a user-approved source shortlist. A repository used as a pattern reference does not authorize adding its dependencies or changing the user's stack.
- Do not repeatedly browse for alternatives after a credible solution is supported. State a real evidence gap rather than continuing open-ended research.

### 3. Reference loading

- Read `SKILL.md` first. For a small, specific task, load at most the one or two reference modules that materially affect it.
- For a substantial multi-stage task, load only the modules needed for the next stage. Do not preload the entire reference folder.
- Do not re-open an unchanged reference or source file just to reconfirm a fact already extracted in the current task.

### 4. Asset sourcing limits

- Use supplied and existing project assets first. Never replace an approved asset without a reason tied to the brief or a verified defect.
- For new assets, select one suitable source/provider and gather a small batch. For a constrained task, inspect no more than two candidates for each distinct image need in the first pass.
- Review candidates together, select once and continue. Permit one replacement pass only when a selected asset is objectively wrong, broken, unsuitable for the represented subject/product, or violates the brief/licence.
- Do not repeat broad searches, download speculative candidates, keep unused candidates or create source documentation the user did not request and the project does not need.
- Never use a real third-party brand/logo on a fictional or unrelated product unless the brief explicitly requires it. Do not invent product, team, place or event imagery as real evidence.

### 5. Tool and retry discipline

- Confirm the working directory and target path once before issuing project commands. Use paths grounded in the inspected workspace; do not guess relative paths after changing directories.
- Discover a tool's schema/capability before calling it. Do not probe unrelated tools, invalid IDs, or canvas/browser actions as substitutes for unavailable Figma or project tools.
- After a tool or command fails, identify the exact cause before retrying. Correct the input, path, selector or environment once and retry once.
- If the corrected retry fails for the same reason, stop that approach. Use the smallest safe fallback or report the blocker. Never repeat an unchanged failed call.
- Build selectors from unique, inspected locators. Check object initialization and test prerequisites before executing multi-step browser scripts.
- Batch independent inspections/checks where supported. Do not run duplicate checks that produce the same evidence.

### 6. Implementation and QA limits

- Make one concise implementation plan, then implement. Do not create competing visual directions, speculative features, extra abstractions or documentation unless requested or necessary.
- Run one consolidated verification pass for the requested scope. If a defect is fixed, rerun only the failed check and the smallest affected smoke test. Do not restart the entire suite after a local correction.
- For a multi-page interface, verify all required routes and shared navigation once, then exercise each important unique interaction. Do not repeatedly revisit unchanged pages.
- Capture screenshots only where rendered appearance or reference comparison matters. A screenshot is evidence to inspect, not a reason to keep adjusting indefinitely.
- Do not claim that source inspection proves visual quality, that syntax checks prove behaviour, or that automated checks prove WCAG conformance.
- Remove temporary files, unused candidates and dependency/build directories from delivery packages unless the user explicitly needs them.

### 7. Stop rule

When the requested scope and relevant acceptance gates pass, stop. Do not invent additional polish rounds. Report the work, exact checks performed, actual limitations and—when requested—whether the time limit was verifiably met.

## Mandatory quality gates

Apply these when the corresponding work is in scope. They are acceptance checks, not invitations to expand the project.

- **Visual readability:** default body copy is generally 16px or larger on desktop and mobile; common navigation, form labels and controls are generally at least 14px; supporting descriptions and metadata are generally at least 12px. Smaller text requires a genuine dense-data reason, remains legible at normal zoom, has sufficient contrast and is not used to compress layout. User-specified typography wins unless it creates an accessibility or usability conflict that must be surfaced.
- **Forms:** every data-entry control has a persistent associated label, a unique DOM `id`, an actual `name` mapped to the supplied backend contract when one exists, an appropriate native type and the correct constraints. `autocomplete` is a browser hint, not a substitute for the API field name. Select/radio/checkbox values must be stable payload values, not merely display text.
- **Assets:** image subject and brand must match the content they represent. Reject watermarked, logo-bearing, unrelated, misleading or mismatched product imagery. Use meaningful alt text for informative images and empty alt for decorative images.
- **Functional truth:** pending, validation, error and success states must reflect actual client/server state. Do not announce a saved cart, persisted setting, sent message, authenticated session or completed order unless the corresponding operation actually succeeded.
- **Responsive behaviour:** check the user's stated breakpoints and content transitions. For a new multi-page site without supplied breakpoints, a single pass should cover a narrow phone, common phone, tablet and desktop; include 320px only when the interface must support that width or the design uses it as a minimum. Do not rerun the full matrix after every local correction.
- **Delivery hygiene:** the delivered folder contains required source/runtime assets, licences and rebuild metadata where needed—not `node_modules`, caches, temporary candidates, debug output or unused generated files.

## Workflow

The sequence is adaptable, not a mandatory waterfall. Skip stages already completed by the user or unnecessary for the requested task.

### 1. Parse and lock the request

Extract:
- Requested outcome and operating mode.
- Required pages, screens, components, features and user flows.
- Explicit stack/framework/runtime/styling/version choices.
- Design references, Figma links, screenshots, brand assets and supplied content.
- Existing-project constraints, file scope, security rules and deployment assumptions.
- What the user explicitly excludes.

Treat prior confirmed decisions in the conversation and project documentation as active unless superseded. If the prompt is specific, proceed; do not ask redundant questions.

### 2. Inspect only what is relevant

For an existing project, inspect its structure, entry points, relevant routes/components/styles, package manifests, installed dependencies, assets and project instructions. Avoid reading the entire repository when targeted inspection is sufficient.

For a new project, check what the user specified. Do not choose a framework unless explicitly delegated. If the user requests design only, framework choice may be irrelevant.

### 3. Choose relevant guidance

Use the reference map below. Load a module only when it helps the requested task:

- Brief / project architecture → `references/project-brief-and-scope.md`
- UX / navigation / user journeys → `references/ux-and-product-patterns.md`
- Visual identity / screenshots / art direction → `references/visual-design-craft.md`
- Grid / composition / responsive rules → `references/layout-and-responsive-systems.md`
- Colour / typography / tokens → `references/colour-typography-and-tokens.md`
- Icons / images / fonts / assets → `references/assets-icons-and-imagery.md`
- Components / states / forms → `references/components-and-interaction-patterns.md`
- Motion / transitions → `references/motion-and-microinteractions.md`
- Figma → `references/figma-workflows.md`
- Frontend architecture / framework implementation → `references/frontend-engineering.md`
- API / PHP / Node / Python / authentication → `references/backend-integration.md`
- Standards / accessibility / performance / security → `references/accessibility-performance-and-security.md`
- Browser inspection / screenshot comparison / QA → `references/visual-qa-and-acceptance.md`
- Design system foundations, token architecture and component recipes → `references/design-system-foundations-and-recipes.md`
- Component architecture, field composition, variants, dialogs and menus informed by audited open-source implementations → `references/open-source-ui-patterns.md`
- Design systems / library selection / research → `references/design-systems-and-source-guide.md`

A short task may need only one or two references. A large end-to-end project may need several. Never load all modules simply because they exist.

### 4. Establish the experience at the level the task needs

For substantial new products, determine page/screen hierarchy, primary flows, content priorities, key states and visual direction before detailed implementation. If the user has already supplied these, preserve them rather than repeating discovery.

For small tasks, make the targeted change directly while preserving local patterns.

### 5. Design with craft and specificity

Use the visual guidance to create a deliberate interface suited to this product and the supplied references. Avoid generic AI patterns. Include the necessary assets, icons and interaction states; do not leave obvious visual gaps and call the result complete.

### 6. Implement in the authorised stack

Use the specified or existing stack. Build real behaviour appropriate to the request. Introduce new packages only when justified, compatible and authorized. Separate frontend prototype behaviour from actual backend success.

### 7. Verify the changed scope

Use the strongest available checks proportionate to the task: source checks, build/test commands, browser interaction, screenshots, responsive widths, keyboard checks and API integration tests. Compare against the user's specification and reference. Fix issues found within scope.

### 8. Report concisely

State what changed, where, what was actually tested, and any blocker or remaining limitation. Do not claim visual, accessibility, Figma or backend verification that did not happen. Do not repeat the entire design process unless asked.

## Stack and dependency decision protocol

1. **Explicitly specified:** locked; follow exactly.
2. **Existing project convention:** preserve and reuse.
3. **Not specified but not material:** use the smallest compatible convention already present; disclose only if it matters.
4. **Not specified and materially blocks implementation:** ask one concise question.
5. **User explicitly delegates selection:** research and select an appropriate option, considering project goals, deployment, compatibility, maintainability, team familiarity and cost.

For a supporting library (icons, animation, charts, forms, UI primitives): first check whether the project already has a suitable solution. If not, assess whether the library is necessary. A user naming a library authorizes using that library; installing it in an existing project still must respect the user's installation permissions and project rules. Do not add a different library in place of the named one.

## Tool capability and honesty protocol

The skill does not create tools, account access, credentials, browser capability, image services or Figma permissions. Before claiming an operation, establish that the host agent has the required tool and authorization.

- Figma write access: create/edit actual files, frames, variables, components or prototypes only if a write-capable Figma tool is connected and access is granted.
- Figma read-only: inspect only; do not claim to have edited.
- No Figma tool: provide design specifications or code, not a fictional Figma deliverable.
- Browser available: inspect the rendered result and capture evidence when relevant.
- No browser: state that visual rendering could not be verified; do not equate source review with visual QA.
- Backend available: integrate against real contracts and test actual responses where authorized.
- Backend unavailable: label mock data and prototype interactions clearly.
- Image generation/search available: use only when appropriate to the user brief; verify output placement and licensing/provenance constraints.

## Definition of done

A task is complete when the requested scope is implemented or delivered, the explicit requirements and stack have been respected, relevant behaviour has been checked with available tools, and limitations are accurately reported. Do not expand this definition into a full-product audit for a small change.
