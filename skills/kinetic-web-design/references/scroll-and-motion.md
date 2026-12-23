# Scroll Choreography & Motion Budgeting

Synthesized from Caler Edwards' scroll-driven showcases, `MengTo/Skills` (`gsap`, `animation-on-scroll`), `Leonxlnx/taste-skill`, and `modern-web-guidance`.

## 1. Match Motion Budget to the Domain
- **High-energy launches, creative portfolios, sports/entertainment:** Full Lenis inertial scroll + GSAP `ScrollTrigger` pinned chapters, masked line reveals, and kinetic typography.
- **Calm B2B studios, architecture, editorial blogs, physical products:** Restrained pacing—prefer native CSS `animation-timeline: view()`, View Transitions, and subtle `1.05 -> 1.0` image scale settles. Skip gratuitous WebGL particles.

## 2. Choreography Principles
- **One orchestrated entrance > 20 scattered fades:** In the hero, choreograph headline masks, primary media, and CTA within a single `0.8s` timeline (`stagger: 0.06–0.09s`, expo-out easing) instead of letting everything pop randomly.
- **Pin with purpose:** Only pin sections where the content *transforms* as the user scrolls (chapter progression, sticky interactive product demo, horizontal showcase track). Always verify unpin behavior on mobile (`<= 768px`)—fall back to clean vertical flow when horizontal pinning cramps narrow viewports.
- **GPU-composited properties only:** Animate `transform`, `opacity`, and `clip-path`. Never animate `top`, `left`, `width`, `height`, or `margin` inside scroll loops.
- **Synchronize Lenis + GSAP:** Hook `lenis.on('scroll', ScrollTrigger.update)` into `gsap.ticker` with `gsap.ticker.lagSmoothing(0)`. Use `get_motion_recipe("lenis-gsap-core")` for the canonical setup.
- **Lottie / Rive for vector craft:** Use lightweight Lottie or Rive state machines for signature draws, custom loaders, and icon micro-interactions instead of heavy GIFs or frame-by-frame PNG sequences.

## 3. Non-Negotiable Safety & Accessibility Rules
- Wrap **all** CSS animations in `@media (prefers-reduced-motion: no-preference)` or include an explicit `@media (prefers-reduced-motion: reduce)` reset.
- Gate **all** JS smooth-scrolling, magnetic cursors, and RAF loops on `!window.matchMedia('(prefers-reduced-motion: reduce)').matches`.
- Gate magnetic/custom cursor enhancements on `@media (hover: hover) and (pointer: fine)` so touchscreens never get stuck hover states or stray cursor nodes.
