# Motion and microinteractions

## 1. Motion purpose

Use motion only when it improves feedback, orientation, continuity, state comprehension or suitable delight. Motion is optional; product clarity must survive with it disabled.

For each effect specify: purpose, trigger, state change, visible response, duration/easing, interruption behaviour, reduced-motion fallback, input alternative and performance impact.

Prefer CSS transitions/keyframes for simple transitions. Use an existing animation package or a more capable API only when sequencing, gestures, layout transitions or orchestration justify it and the user's stack permits it.

Prefer transform and opacity for simple performant animation. Avoid large continuous movement, expensive blur/filter effects and animations that cause layout instability. Never promise a particular frame rate without measurement.

## 2. The user's exact 20-effect catalogue

The following labels were transcribed from the final list in the supplied video. The interpretations below are practical design guidance, not recovered source code or verified timings.

| # | Exact label | Suitable application | Guardrail |
|---:|---|---|---|
| 1 | 3D tilt | Optional product/media preview | Keep subtle; pointer enhancement only; static/touch/reduced-motion alternative. |
| 2 | Number pop-in | A genuinely updated metric or counter | Do not animate static figures or imply live data. |
| 3 | Text state swaps | Save, submit, processing or completion state | Change only when the underlying state changes; preserve accessible status. |
| 4 | Confetti burst | Rare, user-earned major milestone | Not for routine clicks or serious financial/administrative tasks; respect motion preference. |
| 5 | Gooey plus reveal | Related quick actions expanding from add control | Keep actions discoverable, labelled, keyboard-accessible and dismissible. |
| 6 | Icon swap | Play/pause, open/close, saved/unsaved | Keep accessible name/state clear; icon meaning must be recognizable. |
| 7 | Success check | Confirmation after real success | Pair with text/status; never show before server confirms. |
| 8 | Avatar group hover | Reveal profile/context from avatar cluster | Provide keyboard/touch alternative; do not hide identity information on hover alone. |
| 9 | Card stack hover | Preview layered or related content | Optional enhancement; underlying content remains understandable. |
| 10 | Error state shake | Optional restrained error emphasis | Never sole error cue; avoid repeated or aggressive shaking. |
| 11 | Input clear with dissolve | Clear search or optional field | Explicit accessible clear action; no unexpected data loss. |
| 12 | Skeleton loader and reveal | Real wait for predictable content shape | Never fake delay; prevent layout shift; provide error/empty states. |
| 13 | Text reveal | Short decorative/narrative emphasis | Essential instructions and long copy remain immediately available. |
| 14 | Shimmer text | Very short decorative emphasis | Keep readable throughout; stop/reduce when motion is reduced. |
| 15 | Organic shimmer | Subtle decorative surface highlight | Avoid continuous distracting motion, high contrast flashes and battery-heavy effects. |
| 16 | Dropdown menu morph | Visual transition into expanded menu | Preserve correct disclosure/menu semantics, focus and keyboard behaviour. |
| 17 | Toast open/close | Non-blocking transient notification | Not sole proof of consequential success; allow enough reading time. |
| 18 | Like button | Reversible like/favourite toggle | Expose pressed state; confirm persistence if server-backed. |
| 19 | Learn more hover | Underline/arrow/link feedback | Equivalent focus-visible state; link remains recognizable without hover. |
| 20 | Checkbox check | Check mark transition on selection | Preserve native checkbox semantics, label activation and immediate state. |

## 3. Reduced motion and input modalities

Respect `prefers-reduced-motion`. Remove or simplify nonessential movement, parallax, scaling, large spatial transitions and continuous effects while preserving state and feedback. Do not disable all transitions if a subtle non-motion alternative can remain useful. Avoid hover-only interactions; touch and keyboard users need equivalent access.

## 4. Motion timing

Do not hard-code a global duration copied from a video. Use the design system's timing tokens and the distance/complexity of the change. Short feedback often feels faster than large page transitions, but the correct timing must be checked in context. Ensure motion can be interrupted and does not delay action.

## 5. Motion review

Ask: Does this help the user understand what happened? Is it proportional? Does it work without hover? Does reduced motion preserve the task? Does it avoid distraction, flashing and layout shift? Can the underlying state be tested independently? If not, omit or redesign it.
