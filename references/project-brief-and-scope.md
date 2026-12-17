# Project brief, constraints and scope control

## Purpose

Turn the developer's instructions into an executable contract. The agent must not assume responsibility for product decisions the developer has not delegated.

## 1. Parse the brief literally

Extract these items when supplied:

- Product purpose and audience.
- Exact deliverables: pages, screens, sections, components, flows, routes and states.
- Required visual references, brand rules, copy, media, icons and assets.
- Required technologies and versions.
- Existing codebase, architecture, deployment, data, API and authentication constraints.
- Accessibility, browser, device, performance and security requirements.
- Explicit exclusions and boundaries.
- Acceptance criteria and requested verification.

Do not turn examples into requirements unless the user says they are required. Preserve exact page and feature names where the user supplied them.

## 2. Instruction precedence

Resolve instructions in this order:

1. Higher-priority platform/system/developer safety and tool rules.
2. Current explicit user instructions.
3. Earlier user decisions that have not been superseded.
4. Project source-of-truth documentation and architecture constraints.
5. Existing code conventions and installed dependencies.
6. This skill's general recommendations.

If two active user requirements conflict, do not choose silently. Explain the conflict and ask for the smallest decision necessary. A current instruction may supersede an earlier instruction when that is clear.

## 3. Scope lock

Create an internal short checklist of requested work and explicit exclusions. Do not add:

- New pages, modules, features, roles, integrations or admin panels.
- A new design system or component library when the user asked for a targeted patch.
- Refactors unrelated to the requested outcome.
- Analytics, cookies, chat, notifications, search, filters or settings without a reason in the brief.
- Content, policy, legal wording, prices, testimonials, credentials or data not supplied or verified.

A necessary technical adjustment may be made only when it is directly required for the requested task, is within scope and does not violate a locked constraint. Explain material side effects.

## 4. How to handle missing information

Classify missing details:

- **Blocking:** cannot complete the requested task safely or correctly without it. Ask one direct question.
- **Material but deferrable:** identify it as pending; proceed with independent work.
- **Minor and reversible:** follow existing conventions or use a minimal neutral default. Do not create a long assumptions list for trivial details.
- **Business/legal/security fact:** never invent it. Use an explicit placeholder or ask for verified information.

Do not ask for details that are already in the conversation, files, project documentation or supplied reference.

## 5. Existing project inspection

Inspect the smallest relevant set of files first:

1. Project instructions and source-of-truth docs.
2. Package/composer/requirements manifests and runtime constraints.
3. Relevant entry point, route, component, style and script.
4. Existing shared layout, tokens and asset conventions.
5. Tests and neighbouring implementation patterns.

Expand inspection only when the first pass reveals a dependency. Never assume the repository is empty because a top-level listing is incomplete.

## 6. Design/build brief template

Use this template only when a brief is needed; do not force users to fill a form if their prompt already provides the information.

```text
Product and purpose:
Target users:
Required pages/screens:
Required flows and interactions:
Visual direction / references:
Brand assets and content:
Exact stack and versions:
Existing project constraints:
Backend/API requirements:
Responsive/accessibility requirements:
Explicit exclusions:
Acceptance criteria:
Requested deliverable and verification:
```

## 7. Completion note

For a substantial task, report briefly:

- Completed scope.
- Important files/areas changed.
- Actual checks performed.
- Unimplemented items and why.

For a small patch, a short direct summary is enough. Do not produce a full handoff document unless asked.
