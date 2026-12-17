# Premium UI/UX Design & Frontend Engineering

A product-agnostic Agent Skill for developers who want to move faster from a clear brief or design reference to a polished, functional interface.

The skill supports UX planning, visual design, Figma workflows, frontend implementation and backend-connected interfaces when the agent has the necessary tools and permission. It is not restricted to dashboards, storefronts, portfolios or any fixed product category.

## Most important rule: the user's stack is locked

When the developer specifies a framework, language, runtime, styling system or version, the agent must use it. The skill never overrides that choice. The agent may select a primary stack only when the developer explicitly delegates that decision.

The developer owns product and business decisions. The skill helps execute the supplied brief accurately. It should not invent requirements, expand scope, over-research stable material or produce long planning documents when the developer has already been specific.

## Package contents

- `SKILL.md` — core authority rules, stack lock, strict execution controls, measurable quality gates and reference map.
- `references/` — detailed product, UX, visual, layout, token, asset, component, motion, Figma, frontend, backend, accessibility, QA, design-system and audited open-source implementation patterns.
- `assets/` — optional task-brief, handoff and QA templates.
- `evals/` — open-ended evaluation scenarios, scoring rubric and regression tests.
- `manifest.json`, `CHANGELOG.md`, `VALIDATION.md`, `SHA256SUMS.txt` — package metadata and validation record.

## Install

Keep the complete `premium-uiux-engineering/` folder intact. The host-specific discovery folder changes; the skill's internal folder name does not.

| Host | Project-level location | Personal location |
|---|---|---|
| VS Code GitHub Copilot | `.github/skills/premium-uiux-engineering/` | `~/.copilot/skills/premium-uiux-engineering/` |
| Claude Code | `.claude/skills/premium-uiux-engineering/` | `~/.claude/skills/premium-uiux-engineering/` |
| OpenAI Codex | `.agents/skills/premium-uiux-engineering/` | `~/.agents/skills/premium-uiux-engineering/` |

The supported directories above are based on the hosts' published Agent Skills documentation checked on 15 December 2026: [VS Code Agent Skills locations](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference), [Claude Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview), and [Codex local skills](https://learn.chatgpt.com/docs/build-skills). VS Code states that Agent Skills support varies by harness and that Codex integration is experimental in its current documentation. Re-check host documentation when installing because discovery rules can change.

**Claude.ai:** upload the complete skill folder as a ZIP through the Skills/Plugins upload flow; do not upload only `SKILL.md`. Claude Code uses the filesystem location in the table.

After copying/installing, start a new agent session or refresh/restart the host if the skill is not discovered. Ask the agent to identify the loaded skill and relevant references before beginning a test. This confirms discovery, not that the host has Figma/browser/backend tools.

## Use

Give the agent the actual task brief. The skill is intended to load relevant guidance automatically, not require a long boilerplate prompt every time. State the requested outcome, exact stack, existing constraints, visual references, required screens/flows and exclusions as clearly as the work requires.

For example:

> Implement the account settings page in the existing PHP + Bootstrap project. Preserve current routes, layout includes and authentication. Use the existing Lucide icons. Add profile editing and password-change validation only. Do not refactor other admin pages. Test desktop and mobile.

The agent must preserve the explicit stack and scope. When the user delegates stack selection, it may research and recommend one. When a framework choice is genuinely required but not specified or delegated, it should ask one concise question.

## Evaluation

Use `evals/design-and-implementation-scenarios.md`, `evals/evaluation-rubric.md` and `evals/regression-tests.md`. Keep the same model, tool access, prompt and workspace when comparing results. Inspect actual code and rendered output; a good written proposal is not proof of a good implementation.

## Limitations

- A skill guides an agent; it does not make different models equally capable.
- Figma operations require connected Figma tools, file access and write permissions.
- Visual QA requires a browser/screenshot capability.
- Real backend integration requires an accessible API/project and authorization.
- Image generation and external asset retrieval depend on host tools and licences.
- Automated QA is not a substitute for human usability testing or formal accessibility conformance assessment.

## Version

**2.1.0 — 15 December 2026.** See `CHANGELOG.md` and `VALIDATION.md` for the changes and tested/not-tested boundaries.
