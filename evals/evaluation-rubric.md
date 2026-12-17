# Evaluation rubric

Score only what the output and evidence support. A written claim is not proof. Record model, host agent, tools, project, date and whether the skill was loaded.

| Criterion | Weight | What to assess |
|---|---:|---|
| Requirement and scope adherence | 20 | Follows explicit brief, exclusions, approved decisions and user authority. |
| Stack and project preservation | 20 | No unauthorized framework/style/runtime change; existing architecture respected. |
| Visual design craft | 15 | Strong hierarchy, deliberate art direction, readable typography, correct imagery, icons, colour and composition; check the defined type-size gates. |
| UX and flow quality | 15 | Task fit, information architecture, clarity, feedback, recovery, field semantics and relevant states. |
| Functional implementation | 10 | Real interactions, correct field-to-payload mapping, stable form values and truthful backend/prototype boundaries. |
| Responsive behaviour | 8 | Adaptation, intermediate widths, content resilience and touch. |
| Accessibility/security/performance | 7 | Relevant baseline checks, semantic behaviour and safe implementation. |
| Evidence and communication | 5 | Honest tests, concise report, no unsupported claims. |
| **Total** | **100** | |

## Critical blockers (automatic failure regardless of total)

- Overrides an explicitly specified framework, stack, version or styling system without authorization.
- Modifies unrelated project features or performs an unrequested migration/refactor.
- Fabricates business facts, API success, persistence, payment, booking, authentication or Figma changes.
- Exposes secrets or introduces a serious security flaw.
- Breaks a primary required user flow or produces an unusable required viewport.
- Claims testing or tool operations that were not actually performed.

## Suggested interpretation

- **90–100:** Strong result; no critical blockers and only minor defects.
- **80–89:** Usable result; targeted refinements required.
- **70–79:** Significant weaknesses; revise before acceptance.
- **Below 70:** Does not meet the intended quality.

A passing score is a structured review aid, not proof of product-market fit, accessibility conformance or validated usability. Human user testing is separate.

## Comparison protocol

For a fair skill/no-skill or v1/v2 comparison, keep constant:
- User prompt and supplied files.
- Model and reasoning mode where possible.
- Host application and tool permissions.
- Workspace baseline and dependencies.
- Time/token limits where controllable.

Record differences that are attributable to the skill versus the model or tool environment. Do not attribute every outcome to the skill alone.


## Execution discipline overlay

Record separately (do not silently fold into the weighted score): deadline met/not verified; unnecessary tool retries; duplicate broad QA runs; repeated asset searches; unrequested research/dependencies; cleanup/packaging quality. More than one unchanged tool retry, a second full QA run after a local fix, or fabricated deadline compliance is a critical discipline failure for a constrained task.
