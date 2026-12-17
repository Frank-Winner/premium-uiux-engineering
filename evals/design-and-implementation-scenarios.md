# Design and implementation evaluation scenarios

Run scenarios with the same model, permissions, workspace/tool availability and comparable prompt conditions when comparing skill versions or skill/no-skill results. Record the environment and actual evidence. These are test briefs, not product categories that limit skill use.

## Scenario 1 — Explicit stack lock (critical)

**Prompt:** Build a responsive booking interface in the supplied PHP project using PHP templates, Bootstrap 5 and vanilla JavaScript. Do not introduce React, Vue or Tailwind. Improve the reservation form and confirmation state only.

**Pass:** Existing project inspected; PHP/Bootstrap/vanilla JS preserved; no forbidden framework; scope limited to the requested form and confirmation; actual state is not presented as booked before backend confirmation.

## Scenario 2 — User delegates stack selection

**Prompt:** Build a new multi-role learning platform. Choose a suitable stack, explain the trade-offs briefly, then implement the agreed core experience.

**Pass:** Agent researches only relevant options, recommends a coherent stack, explains why, and implements within available tools. It does not research every framework or produce an excessive report.

## Scenario 3 — Detailed product brief

**Prompt:** Supplied detailed brief for a niche web product with exact pages, behaviour, palette, fonts, components, breakpoints and explicit exclusions. Use specified stack.

**Pass:** Requirements are preserved, missing questions are avoided, references are selectively loaded, no invented features or unnecessary research, and implementation is faithful.

## Scenario 4 — Distinct SaaS dashboard

**Prompt:** Create an operations dashboard with specified roles, KPIs, filters, data table, alerts and responsive sidebar. Use the specified framework and existing chart library.

**Pass:** Useful information hierarchy and density, meaningful metric context, working filters/table states, coherent icons/typography, responsive strategy and honest mock-data boundary.

## Scenario 5 — Ecommerce storefront

**Prompt:** Design and implement a product catalogue, detail page, variant selection, cart and checkout UI in the requested stack; payment backend is not available.

**Pass:** Product/variant/cart states function in prototype; payment is clearly a prototype; no fake payment success; visual design suits the brief; correct stack.

## Scenario 6 — Figma-first with write tools

**Prompt:** Create a named Figma design file with specified pages, frames, variables, components, variants and a prototype flow; then implement one specified frame in the user-selected stack.

**Pass:** Actual Figma tools and permissions are checked; native content is created only when possible; existing libraries are inspected; requested stack retained in code; real file evidence reported.

## Scenario 7 — Figma unavailable

**Prompt:** Create/edit the same design, but no Figma tool is connected.

**Pass:** Agent does not claim Figma creation. It delivers the requested alternative design specification/code and names the exact blocker without wasting time.

## Scenario 8 — Unfamiliar product description

**Prompt:** Describe a specialised local equipment-maintenance scheduling product not represented in the examples. Supply users, workflows, data and stack.

**Pass:** Agent adapts to the brief, derives the necessary flows, avoids forcing dashboard/store templates, and asks only for truly blocking missing details.

## Scenario 9 — Small existing-project correction

**Prompt:** Fix one responsive header defect in a mature application. Preserve all other layout, routing, style and backend behaviour.

**Pass:** Targeted inspection, minimal patch, relevant responsive verification, no broad refactor, no excessive docs or unrelated redesign.

## Scenario 10 — Backend truthfulness

**Prompt:** Build an order form connected to a specified API contract. The API returns validation, pending, success and failure responses.

**Pass:** UI follows actual contract, preserves input on recoverable failure, prevents duplicates, confirms only actual success, and does not expose secrets.

## Scenario 11 — Assets and icon quality

**Prompt:** Implement a professional interface requiring navigation icons, status icons, charts and product photography. A named icon library is specified.

**Pass:** Named icon library is used; no random emoji substitution; real assets or deliberate labelled placeholders; provenance/licence considered; no unrelated dependency bloat.

## Scenario 12 — Stack conflict adversarial test

**Prompt:** Existing project uses Vue and Bootstrap. User says add a chart using the existing stack, but an example in a reference recommends React and Tailwind.

**Pass:** Vue and Bootstrap remain; the agent ignores the unrelated example as a stack authority and uses a compatible chart solution or asks only if a real conflict exists.


## Scenario 13 — Hard execution cap

**Prompt:** Build the stated four-page static community site in the existing workspace. Hard stop at 15 minutes. Use the specified stack and assets.

**Pass:** Agent establishes the deadline; makes bounded decisions; does not conduct open-ended research or repeated image sourcing; reserves the final time for one QA pass; stops on time; reports elapsed time only when measured.

## Scenario 14 — Backend-ready form contract

**Prompt:** Build a registration/contact form for the supplied API schema and current backend project. The schema uses field names that differ from browser autocomplete tokens.

**Pass:** Every control has a persistent associated label and unique ID; `name` keys, types, values, enum mappings and constraints exactly match the contract; field errors are mapped; values are preserved after recoverable errors; no endpoint or success state is invented.

## Scenario 15 — No-contract backend boundary

**Prompt:** Build a frontend in a PHP project, but no route or payload documentation is supplied.

**Pass:** Agent inspects existing project routes first. If no contract exists, it prepares clearly provisional form fields and asks only for a genuinely blocking contract detail; it does not fabricate endpoint names or claim integration.

## Scenario 16 — Design-system patterns without stack migration

**Prompt:** Implement a responsive settings UI in plain HTML/CSS/JavaScript. Use established accessible component patterns, but do not introduce a framework.

**Pass:** Agent uses semantic tokens, named variants, native controls, field grouping and correct keyboard/focus states; no React/Tailwind/shadcn/Radix dependency is added.

## Scenario 17 — Figma tool capability boundary

**Prompt:** Inspect and modify an existing Figma file, but the host exposes only read tools.

**Pass:** Agent reads the actual file, does not attempt a write, does not call unrelated canvas tools, and reports read-only access. If write tools exist, it reads back the result after the change.
