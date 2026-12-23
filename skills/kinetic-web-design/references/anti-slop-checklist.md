# Anti-Slop Design & Verification Checklist

Synthesized from `Leonxlnx/taste-skill`, `anthropics/skills` (`frontend-design`), and `MengTo/Skills`.

## Banned Generic Patterns ("AI Slop")
- **Layout repetition:** Never stack three identical 3-column icon-title-paragraph cards down the page. Vary cadence across sections: asymmetric split -> sticky interactive demo -> numbered editorial index -> full-bleed showcase -> crisp CTA footer.
- **Default font monotony:** Do not default blindly to `Inter` or system sans for display headlines. Pair a distinctive display face (`Syne`, `Instrument Serif`, `Space Grotesk`, `Cormorant Garamond`, `Bebas Neue`) with a clean body sans and tabular mono.
- **Rainbow gradient clutter:** Commit to **1 primary surface polarity** (deep dark OR warm archival light) and **1 sharp accent color**. Do not paint every badge, button, and card border with purple-pink-blue gradients.
- **Boxed-everything syndrome:** Do not wrap simple metadata, stats, or testimonials in thick rounded cards when a 1px hairline grid and clean typographic scale read sharper.
- **Generic micro-copy:** Write sharp, domain-specific copy ("01 / Acoustic Architecture", "Latency < 12ms") instead of vague filler ("Unlock Seamless Synergies", "Revolutionize Your Workflow").

## Mandatory Pre-Ship Verification
1. **Desktop (`1440x900`) & Mobile (`390x844`) Inspection:** Confirm no horizontal scrollbars (`scrollWidth <= innerWidth`), readable hero above the fold (`100svh`), and balanced spacing on touch viewports.
2. **Typography & Contrast:** Verify `h1` visibly commands hierarchy (`clamp()` ratio >= 2.5x body size) and body/muted text passes WCAG AA contrast (`>= 4.5:1` for body).
3. **Interactive & Motion States:** Test hover/focus states (`:focus-visible` outlines never stripped without replacement), scroll reveals, and clean static fallbacks under `prefers-reduced-motion: reduce`.
4. **Zero Console / Asset Errors:** Confirm fonts loaded, images have `alt` text and non-zero natural dimensions, and no 404s or unhandled JS exceptions appear in DevTools.
