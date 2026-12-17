# Accessibility, performance and frontend security

## 1. Target and scope

For web interfaces, use WCAG 2.2 AA as a baseline target unless the user specifies a stricter requirement. This guide is implementation guidance, not a conformance certificate. Native, mobile and embedded products may need additional platform-specific guidance.

## 2. Semantic structure

- Use landmarks, headings, lists, buttons, links, form controls and tables according to their meaning.
- Maintain logical heading order and meaningful page title.
- Use native HTML where it supplies the required semantics and behaviour.
- Add ARIA only when needed; incorrect ARIA can make a native control less accessible.
- Give controls accessible names. Associate labels, hints and validation errors.

## 3. Keyboard and focus

- All interactive features must be operable by keyboard unless the interaction genuinely requires another modality and has an equivalent.
- Maintain logical focus order and visible focus indicators.
- Avoid keyboard traps. Manage focus for dialogs and return it to the trigger on close.
- Support Escape where expected for dismissible overlays.
- Do not remove outlines without a visible replacement.
- Make hover-revealed information available on focus and touch; follow WCAG hover/focus content requirements.

## 4. Colour, text and reflow

- Check contrast on actual foreground/background combinations and states.
- Do not communicate status using colour alone.
- Support text resize and zoom without losing information or functionality.
- For typical vertically scrolling web content, support reflow at 320 CSS px without two-dimensional page scrolling, except where two-dimensional layout is essential.
- Preserve readable line lengths and avoid clipped content.
- Test text spacing overrides where feasible.

## 5. Target size and pointer interaction

WCAG 2.2 AA SC 2.5.8 sets a 24 × 24 CSS px minimum target-size criterion with exceptions. Larger controls and spacing are often better usability, but 44 × 44 px is not the WCAG AA minimum. Ensure adjacent small targets do not become difficult to distinguish or activate.

Do not rely on hover. Support touch and pointer cancellation. Drag-only interactions need a non-drag alternative where required.

## 6. Motion and flashing

Respect `prefers-reduced-motion`, remove unnecessary motion and avoid flashing content that can create risk. Motion must not hide or delay a state. Provide pause/stop controls for applicable auto-moving content. Don't use animation as the only feedback channel.

## 7. Forms, errors and status messages

- Use persistent labels and clear instructions.
- Programmatically associate field errors and hints.
- Announce important asynchronous status messages appropriately without overly frequent announcements.
- Move focus to an error summary only when useful and predictable.
- Preserve data on errors where possible.
- Confirm successful actions only after success is real.

## 8. Performance

- Avoid unnecessary libraries, polyfills and duplicated assets.
- Optimize images, fonts, scripts and CSS for actual use.
- Reserve media space to reduce layout shift.
- Load critical content promptly; defer noncritical work.
- Avoid long main-thread tasks and excessive DOM complexity.
- Prefer efficient animations and event handling.
- Measure with available browser tooling rather than claiming performance based on intuition.

## 9. Frontend security hygiene

- Never expose credentials, secrets or privileged API keys in client code.
- Treat user content, query strings, API responses, SVGs and imported HTML as untrusted.
- Avoid unsafe HTML insertion; sanitize when rich user content must be rendered.
- Do not build authorization solely by hiding UI controls.
- Use safe URL and link handling; apply rel attributes where appropriate for new windows.
- Avoid logging sensitive data.
- Follow the application's server-side CSRF, session, CORS and validation model.

## 10. Testing and honesty

Automated checks are useful but incomplete. Test keyboard, screen reader semantics where tools permit, zoom/reflow, contrast, reduced motion, mobile/touch, and relevant component states. State which tools and scenarios were actually used. Never claim WCAG conformance from a simple contrast calculation or automated scan alone.
