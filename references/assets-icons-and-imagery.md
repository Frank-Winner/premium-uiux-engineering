# Assets, iconography, imagery and fonts

## 1. Asset decision order

Use this order unless the user directs otherwise:

1. Approved assets supplied by the user/client.
2. Existing assets already in the project or design library.
3. Already-installed, licensed icon/font/media libraries.
4. Original imagery generated for the brief when image generation is available and appropriate.
5. New assets from a trusted, appropriately licensed source.
6. Clearly labelled placeholders only when final assets are unavailable or the user expects a prototype.

Do not present a placeholder as a real product image, team photo, logo, certificate or finished illustration. Check that the image's subject and visible brand match the exact object/story it represents; reject unrelated logos, watermarks and misleading stock photos.

For constrained tasks, batch-select a small candidate set from one source/provider, inspect it together and stop after one selection pass. Allow only one replacement pass for a demonstrable mismatch or broken asset. Do not continue broad searches in pursuit of marginally better imagery.

## 2. Icon system

When icons are needed, use one coherent family unless the design requires a documented exception. Common options include:
- Lucide: restrained outline icons and consistent stroke language.
- Phosphor: flexible weights and expressive variants.
- Heroicons: compact outline/solid interface symbols.
- Tabler Icons: broad interface-oriented set.
- Material Symbols: suitable when using a Material-oriented language.

These are options, not defaults. Check the project's stack, existing package, exact import method, current documentation and licence. Don't load an entire icon font when tree-shakeable individual icons are available and appropriate.

Rules:
- Use a real icon for a known interface action/status where iconography is appropriate.
- Keep stroke/fill, size, optical weight and alignment consistent.
- Use text labels for ambiguous or high-consequence actions.
- Decorative icons should be hidden from assistive technology; meaningful icons need accessible names or adjacent text.
- Avoid Unicode symbols and emoji as substitutes for a coherent icon library in professional interfaces.
- Do not draw crude custom SVG icons when a suitable existing icon is available.
- Do not leave blank icon slots or broken glyphs and still call the interface complete.
- Never make icon-only controls without an accessible name and usable target.

## 3. Photography and illustration

Select media for a purpose: identify the product, show context, explain a process, communicate atmosphere or support content. Consider subject, crop, lighting, colour grading, viewpoint, composition, aspect ratio and focal point at each breakpoint.

Avoid generic business handshakes, unrelated stock photos, AI imagery with malformed details, fabricated product screenshots or visuals that imply false endorsements/clients. Do not imply an image depicts a real team or facility when it does not.

For illustrations, choose a coherent style (line, flat, geometric, 3D, collage, diagrammatic, hand-drawn) and use it consistently. Illustrations should carry meaning or support the art direction—not fill empty space randomly.

## 4. Image generation and sourcing

Use image generation only where the user's request or project context authorizes the creation of visual assets and the tool is available. Write prompts based on the actual brand and page composition. Consider image aspect ratio, focal position, negative space for text, crop safety and visual continuity across a set.

For retrieved imagery:
- Check usage rights, licence and source terms.
- Store local assets when appropriate; avoid fragile hotlinks unless the user wants remote hosting.
- Preserve source attribution/license information when required.
- Do not remove watermarks or imply rights that are not established.

## 5. SVG and raster asset handling

Use SVG for logos, icons and scalable illustrations when source quality and safety permit. Sanitize untrusted SVG; avoid inline scripts, event attributes, external references and unsafe embedded content. Use responsive dimensions and accessible labels as appropriate.

Use modern compressed raster formats where supported, provide sensible dimensions and avoid sending unnecessarily large images. Specify meaningful alt text for informative images; use empty alt for decorative imagery. Do not put essential copy inside images.

## 6. Fonts and licensing

Confirm source, embedding permission, licence, language coverage and weight availability. Prefer local/project-controlled files where required. A visually pleasing font that fails the project's licence or loading constraints is not an acceptable choice.

## 7. Asset acceptance checklist

- Does every asset have a clear purpose?
- Is the asset real, approved, generated or clearly labelled placeholder?
- Does its style fit the product and other assets?
- Are crop and focal point correct at each viewport?
- Are icon family and stroke weight consistent?
- Are alt text and decorative semantics correct?
- Are licence and source restrictions respected?
- Are files local/reliable and appropriately optimised where required?
