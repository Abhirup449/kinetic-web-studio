---
name: kinetic-web-design
description: >-
  Architectural and visual craft guide for building Awwwards-grade, scroll-driven,
  editorial, and interactive websites (inspired by Caler Edwards' inspiration
  showcases, taste-skill, frontend-design, and MengTo/Skills). Use whenever
  creating, redesigning, or polishing any website, landing page, portfolio,
  marketing site, or interactive web UI.
---

# Kinetic Web Design

Build intentional, distinctive, motion-rich websites that feel custom art-directed rather than generated from boilerplate templates.

## Workflow

1. **Choose a Distinct Aesthetic Archetype First**
   - Call `list_design_archetypes` on the `kinetic-design` MCP server (from this plugin) to select **one** cohesive direction before writing any CSS or markup:
     - `kinetic-editorial-dark` (Lando Norris / bold dark kinetic storytelling)
     - `swiss-studio-minimal` (aino.agency / Bonjour Paris archival grid craft)
     - `webgl-fluid-hero` (interactive GLSL gradient mesh / 3D hero focal point)
     - `tactile-product-showcase` (Linear/Apple dark precision, 1px specular glass)
     - `brutalist-creative-portfolio` (broken-grid rows, oversized type, magnetic cursor)
     - `warm-organic-atelier` (Stykka / Lewa House natural surfaces & editorial crops)
   - Pull exact tokens, font pairings, and timing curves via `get_design_tokens`.
   - If designing product/app UI flows or sections, optionally query `mobbin_mobbin` (reading `mobbin` `best-practices` and `search` skills first) for real-world structural patterns.

2. **Check Modern Platform & Library Docs**
   - Consult `modern-web-guidance` for modern CSS (`animation-timeline`, View Transitions, `@starting-style`, `popover`, container queries, Core Web Vitals).
   - Use `context7_context7` when writing GSAP, Lenis, Three.js, Motion, or Tailwind v4 setups so APIs match current versions.

3. **Retrieve Concrete Motion & Visual Recipes**
   - Call `get_motion_recipe` for vetted, reduced-motion-safe implementations (`lenis-gsap-core`, `css-scroll-timeline`, `kinetic-text-reveal`, `magnetic-cursor`, `shader-mesh-bg`, `glass-spotlight-card`, `view-transitions-mpa`).
   - Read [scroll-and-motion.md](./references/scroll-and-motion.md) for scroll choreography and motion budgeting.
   - Read [webgl-and-visuals.md](./references/webgl-and-visuals.md) for shaders, 3D retina scaling, specular depth, and media sourcing.

4. **Run the Anti-Slop Audit Before & During Build**
   - Read [anti-slop-checklist.md](./references/anti-slop-checklist.md) and call `audit_website_plan` to catch generic 3-card clichés, missing `prefers-reduced-motion` guards, unbudgeted WebGL, or weak typographic hierarchy.
   - For multi-component React/TypeScript web apps, organize reusable UI primitives cleanly (Vite/Next.js + Tailwind + typed motion helpers) rather than monolithic single files.

5. **Verify Live in Browser (Desktop + Mobile)**
   - Serve the site locally and inspect rendered screenshots and interactive scroll states with the `browser` subagent (or Chrome DevTools MCP) at both desktop (`1440px`) and mobile (`390px`) widths.
   - Confirm contrast, zero horizontal overflow, crisp fonts, working keyboard focus states, and clean behavior when `prefers-reduced-motion: reduce` is enabled.
