# Backend and API integration for frontend work

## 1. Scope and authority

Use this module only when the user asks for dynamic or backend-connected behaviour. A static prototype is not a backend integration. The user's selected backend and frontend stack remain locked.

Possible backends include PHP, Node.js, Python, Java, .NET, Go, Ruby, serverless functions and others. Do not assume one framework or hosting architecture.

## 2. Inspect the real integration contract

Before connecting UI, identify available and authoritative details:
- Base URL/environment configuration.
- Endpoint, HTTP method and payload.
- Response shape and error conventions.
- Authentication/session/token mechanism.
- Authorization and role/ownership checks.
- Validation rules and required fields.
- Pagination/filter/sort contract.
- Upload/download constraints.
- Rate limits, retries, idempotency and timeout rules where applicable.
- CORS, CSRF, cookie and deployment constraints.

Read the existing API client and server routes before inventing new endpoints. Never assume the UI is authorized to call an endpoint simply because it exists.

## 3. User-facing request lifecycle

Model each asynchronous operation explicitly:
1. Idle/ready.
2. Submitting/loading.
3. Success with actual confirmed data.
4. Validation failure with field-level guidance.
5. Authentication/authorization failure.
6. Network/server failure with recovery.
7. Empty/not found/stale state where applicable.

Disable or guard duplicate consequential submissions. Preserve input when recovery is possible. Do not optimistically show a persisted success without a safe reconciliation strategy.

## 4. Authentication and authorization

- Follow the existing authentication design; do not invent a new one.
- Keep secrets, private keys, DB credentials and privileged tokens on the server.
- Do not store long-lived sensitive tokens in unsafe browser storage.
- Respect HttpOnly, Secure, SameSite and CSRF controls where cookie sessions are used, according to the actual app architecture.
- Authentication (who the user is) is not authorization (what they may do).
- UI hiding is not access control. The backend must enforce permissions.
- Do not expose other users' records or infer roles from client-supplied values.
- Avoid logging passwords, tokens, payment details or sensitive personal data.

## 5. Form integration-readiness contract — mandatory when a backend/API is specified

Do this before styling or wiring a data-entry form. Inspect the existing route/controller/request schema/API client/OpenAPI spec or other authoritative contract. Do not invent endpoint names or payload fields.

For every submitted field, map and verify:

| Concern | Required implementation |
|---|---|
| Visible label | Persistent `<label for="field-id">` associated with the control. Placeholder is never the only label. |
| DOM identity | Unique stable `id`; IDs exist to associate labels, hints, errors and scripts. |
| Payload key | `name` matches the actual server form field or API property. Do not use `autocomplete` tokens or display labels as payload keys unless the contract says so. |
| Native type | Correct `type` (`email`, `tel`, `number`, `date`, `password`, `file`, etc.) and input purpose. |
| Browser hints | Appropriate `autocomplete`, `inputmode` and `enterkeyhint`; these do not define the payload schema. |
| Constraints | `required`, `min`, `max`, `step`, `minlength`, `maxlength`, `pattern`, `multiple` and file `accept` match the real contract. Client rules mirror, but never replace, server validation. |
| Select/radio | Each option has an explicit stable `value` matching an accepted enum/code. The displayed label may differ from the payload value. |
| Checkbox/multiselect | Define whether the contract expects a boolean, repeated values, an array or absence. Ensure unchecked values and empty selections serialize as the backend expects. |
| Grouped fields | Use `<fieldset>`/`<legend>` for related radio/checkbox groups where appropriate. Use names and nested shapes expected by the contract. |
| Help and errors | Associate helper/error text with the control using `aria-describedby`; set `aria-invalid="true"` only while invalid. Keep field-level errors next to the relevant field. |
| Form transport | Classic HTML form: use the real `action`, supported `method` and correct `enctype`. API submission: serialize to the actual endpoint/method/content type and follow the existing API client conventions. |
| Security | Preserve actual CSRF, session/cookie, authorization and upload rules. Never place secrets in frontend code. |

The form's `name` is a data-contract key, not merely a styling hook. A good `id` and label do not make a form API-ready if the submitted names and values do not match the backend.

### Minimal field mapping example

Assume the verified API expects `first_name`, `email_address` and a `country_code` enum (`NG` or `US`). The visible labels, DOM IDs, payload keys and browser hints have different jobs:

```html
<label for="first-name">First name</label>
<input id="first-name" name="first_name" type="text"
       autocomplete="given-name" required>

<label for="email-address">Email address</label>
<input id="email-address" name="email_address" type="email"
       autocomplete="email" required>

<label for="country-code">Country</label>
<select id="country-code" name="country_code" required>
  <option value="">Choose a country</option>
  <option value="NG">Nigeria</option>
  <option value="US">United States</option>
</select>
```

Here, `id` joins the label to the control; `name` is the submitted API/form key; `autocomplete` tells the browser the kind of information expected; and `value` is the stable enum sent to the server. Do not replace `first_name` with `given-name` merely because `given-name` is the autocomplete token. Do not send `United States` when the contract expects `US`.

### Contract availability rules

- If routes/controllers/schemas are present, inspect and use them. Do not create a parallel payload schema.
- If the user names only a backend technology (for example PHP or Node) but provides no API contract and no backend files are accessible, do not fabricate endpoints, key names or enums. Build the interface with clearly marked proposed field keys only when useful, and report that the mapping remains provisional—not integrated.
- If a complete API contract is supplied, map fields to it exactly. Keep frontend IDs independent when the API naming convention differs.
- If the request is a static prototype, keep useful labels, IDs, names, input types and stable option values so the form can be wired later, but do not imply actual submission or invent a future endpoint.

### File operations

For files, match the server contract's field name, accepted formats, maximum size, multiplicity and transport. Show selected filename/status, handle progress/failure, and never trust client MIME type as a security check. Use `multipart/form-data` for browser form uploads when required; do not manually set the multipart boundary for `fetch` FormData.

### Form verification

Before calling a backend form ready, verify:
1. Every submitted control has the expected `name` and serialized value.
2. Labels, IDs, groups, autocomplete and input types are correct.
3. Select/checkbox/file values match the server schema.
4. Invalid responses map to the right fields and preserve user-entered values.
5. Pending/success/failure states reflect actual request outcomes and duplicate submission is controlled.

## 6. Payments and high-consequence actions

Never fabricate payment success, order completion, booking confirmation, money movement or destructive-operation success. Confirm only from authoritative server/provider response. Respect idempotency, duplicate prevention and explicit confirmation. Do not expose payment secrets or handle card data outside the approved provider flow.

## 7. PHP-specific considerations

When integrating a PHP backend:
- Follow the existing routing/template/session/PDO conventions.
- Keep server-side validation and authorization authoritative.
- Use parameterized queries in server code; never assemble SQL from untrusted input.
- Use CSRF protection for state-changing requests where the application architecture requires it.
- Preserve existing session and remember-me policies.
- Do not introduce a separate Node runtime/build process unless the user explicitly requested it or the existing project already uses one.

## 8. Node.js-specific considerations

Follow the chosen Node framework, middleware, validation, error handler, session/token and logging conventions. Do not add a second server framework or duplicate middleware. Keep environment secrets outside source control and client bundles.

## 9. Python-specific considerations

Follow the selected Python framework's route, schema, dependency, authentication and error conventions. Do not assume Flask, Django or FastAPI unless specified or explicitly delegated. Keep service/database access on the server side.

## 10. API abstraction and types

Use the project's established fetch/client layer. Avoid duplicating request logic in components. Define request/response shapes using the language's existing type/schema approach. Map server errors to user-safe messages without discarding diagnostic context from secure server logs.

## 11. Prototype boundary

When no backend is supplied or accessible:
- Use clearly named mock data only where needed to demonstrate the interface.
- Label the implementation as a prototype.
- Do not claim persistence, authentication, payment, email delivery or server submission.
- Keep the boundary easy to replace with the real contract later.
