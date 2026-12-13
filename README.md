# Premium UI/UX Engineering

This is a reusable Agent Skill for the design and frontend work behind websites and applications. It is meant to help an AI make better decisions about structure, visual direction, components and interactions before it starts writing code.

The aim is not to make every project look the same. A financial dashboard, a ministry website, an online store and a mobile product have different users and different needs. The skill is built around working that out first, then choosing a design approach that fits.

## What's in the repository

- **`SKILL.md`** — the main instructions and workflow.
- **`references/`** — focused notes on discovery, UX, layout, colour, typography, imagery, component states, motion, implementation, accessibility and source material.
- **`evals/`** — design briefs, a scoring rubric and regression cases for testing the skill.
- **`manifest.json` and `VALIDATION.md`** — package details and the checks performed for this version.

The motion guide records the 20 techniques shown in the supplied video. It explains possible uses and implementation considerations; it does not claim to reproduce the original creator's source code. The colour guide discusses the 60–30–10 idea as a useful heuristic, not a rule that every interface must follow.

## Use the skill

Download or clone this repository, then place the `premium-uiux-engineering` folder in a skills directory supported by your AI tool.

Common project-level locations include:

- **GitHub Copilot in VS Code:** `.github/skills/premium-uiux-engineering/`
- **OpenAI Codex:** `.agents/skills/premium-uiux-engineering/`

For personal installation, the supported directory differs by tool. Check the host application's current Agent Skills documentation before installing. Keep the whole folder together: `SKILL.md` refers to material in `references/`, and the evaluation files are useful when checking changes.

Once installed, ask the assistant to use `premium-uiux-engineering` when planning a new interface, improving an existing one, translating a design into code, or reviewing frontend quality. For an existing project, give it access to the codebase and ask it to inspect the current structure and conventions before making changes.

## Test it

Start with `evals/design-scenarios.md`, then score the result using `evals/evaluation-rubric.md`. For a useful comparison, run the same brief with and without the skill, keeping the model, tools and project constraints as consistent as possible. Record the environment and date. Check the rendered interface and working interactions; a written plan or source-code review alone cannot establish that the frontend works well.

## Notes

- Agent Skills support varies between host applications. A shared folder format does not guarantee that every AI tool can discover the skill or use its references and tools in the same way.
- Accessibility checks and automated tests are useful, but they do not replace usability testing with people who represent the intended users.
- Design-system documentation, package versions and APIs change. Recheck sources before relying on a library in a new project.

## Version

**1.0.0** — initial release.
