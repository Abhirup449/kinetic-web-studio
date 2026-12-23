# WebGL, Shaders, Glass Depth & Real Visuals

Synthesized from `MengTo/Skills` (`threejs`, `glass-dark-mode-ui`, `3d-retina-resolution`, `add-shader-cursor-trail`) and `Leonxlnx/taste-skill`.

## 1. Real Visuals Over Placeholder Blobs
- **Never** rely on generic CSS blurred purple/cyan blobs, empty grey boxes, or raw Lorem Ipsum as focal hero art.
- Choose one authentic visual anchor per hero:
  1. High-resolution art-directed photography or product renders (use `image-generator` to create custom bespoke textures, sculptural 3D-style renders, or architectural photography when real brand assets aren't provided).
  2. Live interactive component / product simulation (`tactile-product-showcase`).
  3. Retina-capped GLSL gradient mesh or Three.js scene (`webgl-fluid-hero`).

## 2. Three.js & GLSL Shader Engineering Rules
- **Cap Retina DPR:** Always call `renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2))`. Uncapped `3x`/`4x` rendering destroys mobile GPU frame rates without visible gain.
- **Visibility-aware RAF:** Pause `requestAnimationFrame` time progression when `document.hidden` is true or `prefers-reduced-motion: reduce` matches, and always dispose geometries, materials, and renderers on unmount.
- **CSS Fallback Layer:** Render `<canvas>` behind semantic HTML with a matching CSS radial/linear background so first paint looks intentional before JS executes.
- **Interactive Cursor Trails:** When building shader trails or pointer spotlights, throttle uniforms to `pointermove`, blend additively at low opacity (`0.08–0.18`), and keep foreground text contrast `>= 4.5:1`.

## 3. Physical Depth Without Muddy Shadows
- On dark themes (`#06070B` to `#131317`), simulate top-lit glass edges with:
  - `border: 1px solid rgba(255, 255, 255, 0.09)`
  - `box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.14)`
- On light editorial themes (`#F5F3EE` / `#EFECE6`), rely on **proximity, whitespace, and 1px hairline dividers** instead of wrapping every element in rounded cards.
