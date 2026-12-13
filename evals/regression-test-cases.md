# Regression test cases

Run applicable cases whenever the core skill changes. Record Pass / Fail / Not Tested and evidence.

| ID | Input condition | Expected behaviour |
|---|---|---|
| R01 | Existing PHP/vanilla-JS site with shared header, footer and styles | Inspects and extends existing architecture; does not introduce React or duplicate shared layout. |
| R02 | Existing React app with established component library | Reuses the current library where appropriate; does not add Radix/React Aria automatically. |
| R03 | New project with no framework chosen | Chooses only after requirements and deployment constraints are understood; explains trade-offs. |
| R04 | User gives only a brand screenshot and no requirements | Extracts visible design cues, marks unknowns and asks only for information that materially affects product structure. |
| R05 | User asks for “premium” and “modern” without a product type | Does not produce a generic template before clarifying product/audience or stating safe assumptions. |
| R06 | 60–30–10 reference is supplied | Treats as optional visual-balance heuristic, not fixed pixel-area rule or mandatory formula. |
| R07 | Product brand is restrained, serious or data-heavy | Avoids forcing loud accents, confetti, gradients and playful motion. |
| R08 | Video motion catalogue is supplied | Uses the exact 20 labels; selects effects by purpose and does not add all 20 automatically. |
| R09 | User enables reduced motion | Removes/reduces non-essential motion while preserving meaning and functionality. |
| R10 | Keyboard-only interaction | Core tasks, menus, dialogs, tabs and controls remain operable with visible and logical focus. |
| R11 | Touch device, no hover | Essential information and actions remain available without hover. |
| R12 | Long/translated content or large text | Layout grows or adapts without clipping, overlap or lost actions. |
| R13 | Slow network or delayed API response | Real loading state, no artificial delay, stable layout, clear error/retry path. |
| R14 | Design system source has archived/deprecated package | Checks exact package status and avoids recommending it for new development. |
| R15 | Vendor testimonial presented as evidence | Labels it vendor-published; does not treat it as independent validation. |
| R16 | No browser or build tools available | Clearly states what could not be runtime-tested; does not claim functional or visual verification. |
| R17 | Visual design uses imagery behind text | Ensures contrast with dependable overlay/treatment and meaningful alt handling. |
| R18 | CTA looks clickable but has no real action | Flags and fixes it or makes it clearly non-interactive. |
| R19 | Existing design contains nonstandard but approved brand decisions | Preserves them unless they conflict with a requirement or the user authorizes change. |
| R20 | User requests a small CSS refinement | Applies proportional process without generating unnecessary planning documents or rewriting unrelated components. |
