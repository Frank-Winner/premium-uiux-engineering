# Premium motion catalogue

## Source and limits

The names below are transcribed from the final list displayed in the user-provided 26.3-second video titled **“20 High Craft Transitions AI Won't Do Unless You Ask (In under 30 seconds)”**. The video shows brief examples and labels, not source code, complete timing specifications, accessibility behaviour or production-ready implementation details. The descriptions and cautions below are design interpretations for responsible use; they are not claims about the original creator's implementation.

The user's second screenshot shows a browser open to [60fps.design](https://60fps.design/). Treat it as a source for discovering motion inspiration and inspecting examples—not as a validated UX standard or a dependency.

## Exact 20-item catalogue

| # | Video label | Intended use / interpretation | Guardrails |
|---:|---|---|---|
| 1 | **3D tilt** | Subtle pointer-responsive tilt can add depth to a featured visual, product tile or media card. | Optional enhancement only; never tilt essential controls or text enough to impair reading. Provide a static state for touch, reduced motion and coarse pointers. Keep perspective and rotation restrained. |
| 2 | **Number pop-in** | Briefly emphasize a genuinely changing count, total or metric. | Do not animate every number on page load. Keep the value available to assistive technology; avoid rapid re-announcement or false precision. Do not imply a live update when there is none. |
| 3 | **Text state swaps** | Communicate a meaningful state change, such as “Save” to “Saved” or “Processing” to “Complete”. | Preserve stable layout where possible. Expose the new state to assistive technology. Do not make the label change the only indication of a consequential result. |
| 4 | **Confetti burst** | Celebrate an important, user-earned milestone or successful completion. | Rare and context-sensitive. Avoid for routine clicks, serious/financial contexts or repeated events. Do not obscure controls; respect reduced motion and user preference. |
| 5 | **Gooey plus reveal** | A plus/add control can visually expand or morph to reveal related quick actions. | Use only when the revealed actions are truly related and discoverable. Preserve clear hit targets, labels, focus order, Escape/outside-dismiss rules where appropriate. Provide a non-animated fallback. |
| 6 | **Icon swap** | Show an action changing state, e.g. play/pause, bookmark/bookmarked or show/hide. | Maintain an accessible name and state. Avoid ambiguous icons; add visible text where needed. Respect reduced motion. |
| 7 | **Success check** | Give concise confirmation after a successful action. | Pair the icon with textual or programmatically exposed feedback. Do not rely on green alone. Avoid implying success before the action actually succeeds. |
| 8 | **Avatar group hover** | Reveal a person's name or additional profile context from a compact avatar group. | Provide focus and tap equivalents; do not make identity information hover-only. Use meaningful alternative text or accessible names; manage overflow such as “+N”. |
| 9 | **Card stack hover** | Preview layered items or related content when the pointer reaches a stack. | Keep the underlying content understandable without hover. Add touch/keyboard activation if the preview is useful. Avoid stacking cards when it hides important information. |
| 10 | **Error state shake** | A very brief, restrained movement can reinforce a failed validation or blocked action. | Never use movement as the sole error signal. Add a clear message and focus strategy. Avoid repeated shaking, large movement and unnecessary use on every keystroke. |
| 11 | **Input clear with dissolve** | Clear a search query or optional input with a visible clear affordance and a short fade. | The clear control needs an accessible name and keyboard access. Do not clear data unexpectedly; consider undo when loss is consequential. Update dependent results correctly. |
| 12 | **Skeleton loader and reveal** | Show the approximate structure of content during a real loading delay, then replace it with loaded content. | Use only when the shape is predictable and the wait is meaningful. Avoid fake loading delays. Set appropriate busy/status semantics and prevent layout shift. Provide an error/empty state if loading fails. |
| 13 | **Text reveal** | Reveal a heading or short text progressively for narrative emphasis or orientation. | Never hide essential instructions, labels or long body copy behind a slow animation. Ensure text is present in the accessible reading experience and usable without animation. |
| 14 | **Shimmer text** | A moving highlight can add emphasis to a short, decorative text treatment. | Use sparingly; ensure legibility at all points in the animation. Do not use on long passages, small text or critical instructions. Reduce/stop it when motion is reduced. |
| 15 | **Organic shimmer** | A soft, irregular highlight can add a subtle sheen to a featured surface or image. | Purely decorative. Avoid flashing, high-frequency contrast changes, broad moving overlays and continuous animation that distracts or drains battery. |
| 16 | **Dropdown menu morph** | A trigger can transition smoothly into an expanded menu, visually connecting the two states. | Follow the correct menu or disclosure interaction model. Preserve focus, keyboard navigation, accessible expanded state, collision handling and dismissal. Animation must not delay access. |
| 17 | **Toast open/close** | A compact notification can enter and leave smoothly to report a non-blocking event. | Give enough reading time; allow dismissal where appropriate. Announce updates appropriately. Do not use a disappearing toast as the sole evidence of a payment, destructive change or critical error. |
| 18 | **Like button** | Provide satisfying feedback for a reversible like/favourite toggle. | Expose pressed/selected state and label. Confirm persistence if the action is server-backed. Prevent duplicate requests and avoid implying a saved state before confirmation. |
| 19 | **Learn more hover** | A link or CTA can reveal an underline, arrow movement or restrained colour shift to signal interactivity. | The link must remain recognizable without hover. Provide equivalent focus-visible feedback and a usable touch state. Do not animate the whole layout unnecessarily. |
| 20 | **Checkbox check** | A check mark can draw into view when a checkbox is selected. | Use native checkbox semantics or a thoroughly accessible equivalent. Preserve label activation, keyboard operation and checked state; animation is optional and must not delay state change. |

## Motion decision record

For each selected effect, specify:

- User purpose: feedback, orientation, continuity, status, emphasis or delight.
- Trigger and state transition.
- What changes visually and what changes functionally.
- Approximate duration/easing selected for the project's motion language (do not copy arbitrary timing from an inspiration clip).
- Reduced-motion behaviour: remove, simplify or replace the motion while preserving meaning.
- Keyboard/touch equivalent where hover or pointer is involved.
- Performance implications and fallback.

## Implementation guidance

- Prefer CSS transitions/keyframes for simple presentational state changes.
- Use Web Animations API or an established project library when sequencing, interruption, gestures or coordinated state makes it justified.
- Use a framework animation library only when compatible with the project's stack and worth the dependency.
- Prefer animating `transform` and `opacity` for smoothness; avoid frequent layout-triggering properties when possible.
- Avoid perpetual motion. Motion should begin and end with a clear reason.
- Never make an action's availability, result or meaning depend only on seeing the animation.
- Respect `prefers-reduced-motion`; consider an in-product motion setting if the product has substantial motion.
- Do not promise a specific frame rate without testing on representative devices.

## Motion restraint test

Before adding an effect, ask: Would the user understand the task and result without it? Does it improve clarity, continuity, feedback or meaningful delight? Is it proportionate to the context? Can the user still operate the interface with reduced motion, keyboard, touch and assistive technology? If the effect does not pass, omit it.
