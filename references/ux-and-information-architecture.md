# UX and information architecture

## Core objective

Organize the interface around users' goals and the product's content, not around a collection of visually attractive sections.

## Required analysis

1. **Task inventory:** list the important tasks, their starting points, required information, actions, dependencies and successful outcomes.
2. **Content grouping:** group content according to users' mental models and task relationships. Avoid navigation categories based only on internal organizational charts.
3. **Navigation model:** choose global, local, contextual and utility navigation only where needed. Keep labels recognizable, concise and consistent.
4. **Flow design:** map normal, alternate, interrupted, failed and recovery paths for important tasks.
5. **Decision load:** reduce unnecessary choices, make consequences clear and progressively disclose advanced or infrequent options.
6. **Feedback:** communicate system status, completion, errors, validation and next steps in context.
7. **Trust:** explain pricing, eligibility, permissions, data use, payment, destructive actions and other consequential decisions at the point where users need them.

## Pattern selection

A pattern is appropriate when its interaction model matches the task. Examples:

- Use tabs for a small set of peer views where users benefit from quick switching—not as a substitute for primary site navigation.
- Use an accordion for optional, related content when collapsing it improves scanning. Do not hide essential instructions by default without a reason.
- Use a dialog for a focused task that should preserve the current context. Prefer a dedicated page for complex, multi-step or linkable workflows.
- Use a menu for a set of commands, not as a visually disguised navigation list unless its semantics and behaviour match that pattern.
- Use a toast for brief, non-blocking feedback. Do not make a fleeting toast the only record of a critical error, financial outcome or required action.
- Use a wizard/stepper only when the task has meaningful ordered stages or dependencies.

These are decision rules, not universal prescriptions. Use native semantic controls when they provide the correct interaction with less complexity.

## UX evaluation lenses

Use the Nielsen Norman Group heuristics as broad inspection prompts, not as a complete usability test:

- System status is visible.
- Language and concepts match users' world.
- Users can undo, cancel or recover where appropriate.
- Patterns are consistent.
- Errors are prevented where possible and explained when they occur.
- Recognition is easier than recall.
- Essential actions and information are discoverable.
- Content is focused and relevant.

Use GOV.UK patterns as examples of documented solutions for particular service tasks. Their context is public services; do not copy their visual language into unrelated products. Check the pattern's evidence and adaptation guidance.

For ecommerce flows, consult Baymard's public methodology and accessible findings. Be transparent that some detailed benchmark research is paid and not available for inspection. Do not imply that paid findings were reviewed when they were not.

## Page purpose test

For each page or major region, answer:

- What user task or question does this serve?
- What should users understand first?
- What action, if any, should be possible here?
- What information supports that action?
- What can be removed, moved, grouped or deferred?
- How does this work on a narrow screen and with longer content?

If a section exists only because it is conventional in an AI-generated template, challenge it.
