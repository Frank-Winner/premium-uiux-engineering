# Figma design and handoff workflows

## Scope and capability boundary

This module guides an agent that has access to Figma. It does not itself grant Figma authentication, file access, edit permission, seat entitlement or MCP tools. Check actual connected capabilities before promising work.

Figma's MCP server can expose read/context tools and write tools. Writing to canvas may require the remote MCP server, edit access and an eligible seat/plan. Exact availability and tool names can change; verify current Figma documentation and the connected tool catalog before execution.

## 1. Capability discovery and tool discipline

Before an operation, inspect the host's available Figma tool catalog once and identify the specific read or write operation required. Confirm the target file key and read/write permission. Load any host-required Figma workflow instructions before invoking that operation.

- Use actual Figma file/design tools for Figma work. A generic canvas, drawing, browser or image tool is not a substitute for a Figma API operation.
- Do not guess tool names, arguments, frame IDs, component IDs or file keys. Do not make test calls with fabricated IDs.
- If a Figma call fails, inspect the exact error and correct its argument or permission issue once. If the required tool is unavailable or access is denied, stop that route and report the blocker; do not probe unrelated tools.
- After writing, read the resulting file/page/frame back with an available inspection tool. A successful write acknowledgement alone is not proof that the intended objects and hierarchy exist.

## 2. Capability states

- **Write-capable:** inspect the file and existing design system, then create/edit requested pages, frames, components, variables, styles, auto layout and prototypes.
- **Read-only:** inspect file content and extract context, but do not claim to have modified it.
- **Unavailable:** provide design specifications, a component inventory or frontend output as requested; clearly state that no Figma file was created.

Never fabricate a file URL, frame ID, component or completed edit.

## 3. Before editing an existing file

Inspect relevant pages, frames, components, variables, styles, libraries, naming conventions and existing prototypes. Identify the intended destination. Preserve existing IDs/names where the tools allow. Do not redesign unrelated frames. Reuse existing components and variables when they match the brief.

If the user specified exact frame names, page structure or dimensions, preserve them. If the reference is a screenshot, distinguish visible evidence from inferred responsive or interaction behaviour.

## 4. New Figma design workflow

For a sufficiently specified brief:
1. Create only the pages requested or useful to the agreed deliverable.
2. Establish foundations: colour variables, typography, spacing, radius, elevation and effects as needed.
3. Build reusable components only where repetition or variants justify them.
4. Use auto layout and responsive constraints rather than manually positioned elements when appropriate.
5. Create key page/screen frames at the specified sizes.
6. Create component variants for meaningful states, not every cosmetic possibility.
7. Add prototype connections only for requested or necessary user flows.
8. Check naming, hierarchy, alignment, overflow, responsive behaviour and component consistency.
9. Report actual pages/frames/components created and any incomplete areas.

Do not make a giant design system before the product's actual component needs are known. For a small landing page, a small set of foundations and components is enough.

## 5. Existing design-system preservation

Reuse the file's variables, text styles, components, libraries and conventions unless the user requests a new system or an existing one demonstrably prevents the requested result. Report conflicts before broad changes. Do not detach or replace many instances merely to make editing easier.

## 6. Screenshot and reference to Figma

- Recreate only what the user asks to reproduce.
- Inspect hierarchy, geometry, type, spacing, media, colours and alignment.
- Use real assets where supplied.
- If exact fonts, measurements, hidden states or responsive rules cannot be known from the screenshot, record them as unknown rather than inventing precision.
- Do not claim pixel-perfect recreation from a single static screenshot.

## 7. Figma-to-code

Read the actual design context, components, variables, constraints and assets. Map them to the user's specified frontend stack. If Figma's code context returns React/Tailwind examples but the user specified PHP/Bootstrap, Vue/CSS or another stack, translate the design intent into the user's stack; do not substitute the generated code stack.

Preserve design tokens and component relationships. Inspect exported assets and use approved sources. Avoid copying large base64 images or generated code blindly. Implement the actual responsive and interaction behaviour, not only the initial frame appearance.

## 8. Code-to-Figma

Use only when the connected Figma tools support importing the actual app/site or code. Verify destination file and permissions first. Distinguish editable design layers from code layers or Make artifacts. Do not claim a standard editable Design file if the operation created a different artifact type.

## 9. Prototype interaction

Model realistic flows and states. A prototype may simulate backend responses, but label it as a prototype. Do not represent a simulated purchase, payment, authentication or save as a real persisted operation.

## 10. Handoff

Include frame/page naming, responsive dimensions, component/variant mapping, variables/tokens, assets, interaction notes and unresolved questions proportional to the project. Do not generate handoff paperwork that the user did not ask for.
