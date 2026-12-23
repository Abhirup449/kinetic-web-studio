#!/usr/bin/env python3
"""Zero-dependency stdio MCP server for Kinetic Web Studio.

Exposes design archetypes, CSS/Tailwind design tokens, scroll/WebGL motion
recipes, and anti-slop plan auditing inspired by Caler Edwards' showcase
playlist, Leonxlnx/taste-skill, anthropics/skills (frontend-design), and
MengTo/Skills.
"""

from __future__ import annotations

import json
import sys
from typing import Any

SERVER_INFO = {
    "name": "kinetic-web-studio-design",
    "version": "1.0.0",
}
PROTOCOL_VERSION = "2024-11-05"

ARCHETYPES: dict[str, dict[str, Any]] = {
    "kinetic-editorial-dark": {
        "name": "Kinetic Editorial Dark",
        "summary": (
            "Deep charcoal surfaces with a single razor-sharp neon or warm accent, "
            "oversized display typography, pinned scroll storytelling chapters, and "
            "kinetic split-text reveals."
        ),
        "best_for": [
            "Athlete / creator flagship sites",
            "Tech & gaming launches",
            "Interactive editorial features",
        ],
        "motion_budget": "high",
        "font_pairing": {
            "display": "'Syne', 'Space Grotesk', sans-serif",
            "body": "'Plus Jakarta Sans', 'DM Sans', sans-serif",
            "mono": "'JetBrains Mono', monospace",
            "google_fonts_url": (
                "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500"
                "&family=Plus+Jakarta+Sans:wght@400;500;600&family=Syne:wght@600;700;800&display=swap"
            ),
        },
        "palette": {
            "bg_primary": "#0A0A0C",
            "bg_elevated": "#131317",
            "text_primary": "#F4F4F0",
            "text_muted": "#9A9AA3",
            "border_hairline": "rgba(244, 244, 240, 0.12)",
            "accent_primary": "#D2FF00",
            "accent_contrast": "#0A0A0C",
        },
        "motion": {
            "ease_expo": "cubic-bezier(0.16, 1, 0.3, 1)",
            "ease_smooth": "cubic-bezier(0.22, 1, 0.36, 1)",
            "duration_reveal_ms": 750,
            "recommended_stack": ["GSAP + ScrollTrigger", "Lenis", "CSS View Transitions"],
        },
        "layout_signature": [
            "Full-bleed 100svh hero with oversized tight-tracked display headline",
            "Pinned horizontal or vertical storytelling bands with scroll-scrubbed progress",
            "Asymmetric 12-column editorial splits with 1px hairlines instead of heavy drop shadows",
        ],
    },
    "swiss-studio-minimal": {
        "name": "Swiss Studio Minimal",
        "summary": (
            "Warm archival paper background, stark ink typography, visible 1px grid "
            "hairlines, generous negative space, and surgical micro-interactions."
        ),
        "best_for": [
            "Design & architecture agencies",
            "B2B studio portfolios",
            "Minimalist product documentation & SaaS",
        ],
        "motion_budget": "restrained",
        "font_pairing": {
            "display": "'Instrument Serif', 'Playfair Display', Georgia, serif",
            "body": "'DM Sans', 'Inter', sans-serif",
            "mono": "'IBM Plex Mono', monospace",
            "google_fonts_url": (
                "https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600"
                "&family=IBM+Plex+Mono:wght@400;500&family=Instrument+Serif:ital@0;1&display=swap"
            ),
        },
        "palette": {
            "bg_primary": "#F5F3EE",
            "bg_elevated": "#ECE8DF",
            "text_primary": "#141413",
            "text_muted": "#5E5D59",
            "border_hairline": "rgba(20, 20, 19, 0.14)",
            "accent_primary": "#C94A29",
            "accent_contrast": "#F5F3EE",
        },
        "motion": {
            "ease_expo": "cubic-bezier(0.22, 1, 0.36, 1)",
            "ease_smooth": "cubic-bezier(0.25, 1, 0.5, 1)",
            "duration_reveal_ms": 550,
            "recommended_stack": ["CSS Scroll-Driven Animations", "Motion / spring hover", "View Transitions"],
        },
        "layout_signature": [
            "Strict 12-column baseline grid with explicit index numbers (01, 02, 03)",
            "Editorial serif headlines paired with crisp tabular sans metadata",
            "Proximity and hairline dividers instead of rounded card containers",
        ],
    },
    "webgl-fluid-hero": {
        "name": "WebGL Fluid & 3D Hero",
        "summary": (
            "Atmospheric dark-cosmos canvas anchored by a shader gradient mesh or "
            "interactive 3D centerpiece, floating glass navigation, and scroll-depth parallax."
        ),
        "best_for": [
            "AI / creative developer flagships",
            "Interactive brand campaigns",
            "Experiential product reveals",
        ],
        "motion_budget": "high",
        "font_pairing": {
            "display": "'Space Grotesk', sans-serif",
            "body": "'Manrope', sans-serif",
            "mono": "'JetBrains Mono', monospace",
            "google_fonts_url": (
                "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500"
                "&family=Manrope:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap"
            ),
        },
        "palette": {
            "bg_primary": "#06070B",
            "bg_elevated": "rgba(18, 21, 32, 0.72)",
            "text_primary": "#F5F7FF",
            "text_muted": "#959CB3",
            "border_hairline": "rgba(255, 255, 255, 0.12)",
            "accent_primary": "#6E7BFF",
            "accent_contrast": "#FFFFFF",
        },
        "motion": {
            "ease_expo": "cubic-bezier(0.16, 1, 0.3, 1)",
            "ease_smooth": "cubic-bezier(0.22, 1, 0.36, 1)",
            "duration_reveal_ms": 800,
            "recommended_stack": ["Three.js / OGL GLSL shader", "Lenis", "GSAP ScrollTrigger"],
        },
        "layout_signature": [
            "Interactive canvas capped at DPR <= 2 with clean fallback gradient",
            "Minimal floating pill header with backdrop blur and 1px specular border",
            "Contrast-checked foreground typography placed in calm negative-space zones",
        ],
    },
    "tactile-product-showcase": {
        "name": "Tactile Product Showcase",
        "summary": (
            "Linear/Apple-grade dark precision UI with subtle top-lit 1px borders, "
            "pointer-tracking spotlight cards, interactive feature demos, and crisp motion."
        ),
        "best_for": [
            "Developer tools & SaaS platforms",
            "Hardware & consumer software",
            "Pricing & interactive product tours",
        ],
        "motion_budget": "medium",
        "font_pairing": {
            "display": "'Geist', 'Plus Jakarta Sans', sans-serif",
            "body": "'Plus Jakarta Sans', sans-serif",
            "mono": "'Geist Mono', 'JetBrains Mono', monospace",
            "google_fonts_url": (
                "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500"
                "&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap"
            ),
        },
        "palette": {
            "bg_primary": "#09090B",
            "bg_elevated": "#111114",
            "text_primary": "#FAFAFA",
            "text_muted": "#A1A1AA",
            "border_hairline": "rgba(255, 255, 255, 0.09)",
            "accent_primary": "#38BDF8",
            "accent_contrast": "#09090B",
        },
        "motion": {
            "ease_expo": "cubic-bezier(0.16, 1, 0.3, 1)",
            "ease_smooth": "cubic-bezier(0.2, 0.8, 0.2, 1)",
            "duration_reveal_ms": 500,
            "recommended_stack": ["Tailwind CSS", "Motion (Framer Motion)", "CSS radial spotlight"],
        },
        "layout_signature": [
            "Asymmetric bento showcase (never 6 identical cards in a row)",
            "1px top-highlight border simulation for physical glass depth",
            "Live interactive state preview inside hero instead of static screenshot",
        ],
    },
    "brutalist-creative-portfolio": {
        "name": "Brutalist Creative Portfolio",
        "summary": (
            "Oversized condensed typography, stark contrast, broken-grid project rows "
            "with floating hover imagery, velocity-reactive marquee, and magnetic cursor."
        ),
        "best_for": [
            "Creative directors & frontend engineers",
            "Music / fashion / culture campaigns",
            "Agency case-study indexes",
        ],
        "motion_budget": "high",
        "font_pairing": {
            "display": "'Bebas Neue', 'Anton', sans-serif",
            "body": "'Space Mono', 'IBM Plex Mono', monospace",
            "mono": "'Space Mono', monospace",
            "google_fonts_url": (
                "https://fonts.googleapis.com/css2?family=Bebas+Neue&family=IBM+Plex+Mono:wght@400;500"
                "&family=Space+Mono:wght@400;700&display=swap"
            ),
        },
        "palette": {
            "bg_primary": "#101010",
            "bg_elevated": "#1A1A1A",
            "text_primary": "#F2EFE9",
            "text_muted": "#8E8C84",
            "border_hairline": "rgba(242, 239, 233, 0.22)",
            "accent_primary": "#FF3B1D",
            "accent_contrast": "#FFFFFF",
        },
        "motion": {
            "ease_expo": "cubic-bezier(0.83, 0, 0.17, 1)",
            "ease_smooth": "cubic-bezier(0.16, 1, 0.3, 1)",
            "duration_reveal_ms": 650,
            "recommended_stack": ["GSAP + ScrollTrigger", "Lenis", "Magnetic cursor"],
        },
        "layout_signature": [
            "Interactive project table rows revealing floating preview media on hover",
            "Full-bleed kinetic typography scale using clamp() across breakpoints",
            "Sharp 0px-2px border radii and visible structural rules",
        ],
    },
    "warm-organic-atelier": {
        "name": "Warm Organic Atelier",
        "summary": (
            "Natural linen/clay palette, sculpted serif headings, editorial photography "
            "crops with slow scale-settle transitions, and calm unhurried pacing."
        ),
        "best_for": [
            "Architecture, hospitality & furniture brands",
            "Wellness, food & craft ateliers",
            "Cultural exhibitions",
        ],
        "motion_budget": "restrained",
        "font_pairing": {
            "display": "'Cormorant Garamond', Georgia, serif",
            "body": "'Plus Jakarta Sans', sans-serif",
            "mono": "'IBM Plex Mono', monospace",
            "google_fonts_url": (
                "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500"
                "&family=IBM+Plex+Mono:wght@400&family=Plus+Jakarta+Sans:wght@400;500&display=swap"
            ),
        },
        "palette": {
            "bg_primary": "#EFECE6",
            "bg_elevated": "#E5E0D5",
            "text_primary": "#1F241D",
            "text_muted": "#62675E",
            "border_hairline": "rgba(31, 36, 29, 0.14)",
            "accent_primary": "#2D4A3E",
            "accent_contrast": "#EFECE6",
        },
        "motion": {
            "ease_expo": "cubic-bezier(0.22, 1, 0.36, 1)",
            "ease_smooth": "cubic-bezier(0.25, 1, 0.5, 1)",
            "duration_reveal_ms": 900,
            "recommended_stack": ["CSS Scroll-Driven Animations", "Image scale parallax", "View Transitions"],
        },
        "layout_signature": [
            "High-resolution real editorial photography (never generic abstract blobs)",
            "Offset 2-column lookbook pacing with generous vertical breathing room",
            "Calm scale-down image reveal (1.06 -> 1.0) on scroll entry",
        ],
    },
}

MOTION_RECIPES: dict[str, dict[str, Any]] = {
    "lenis-gsap-core": {
        "title": "Lenis + GSAP ScrollTrigger Synchronized Ticker",
        "dependencies": ["lenis", "gsap"],
        "notes": (
            "Sync Lenis smooth scroll with gsap.ticker so pinned/scrubbed ScrollTriggers "
            "never jitter. Automatically skips smooth scrolling under prefers-reduced-motion."
        ),
        "code": """import Lenis from 'lenis';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

export function initSmoothScroll() {
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (prefersReduced) return null;

  const lenis = new Lenis({
    duration: 1.15,
    easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
    smoothWheel: true,
  });

  lenis.on('scroll', ScrollTrigger.update);
  const tick = (time: number) => lenis.raf(time * 1000);
  gsap.ticker.add(tick);
  gsap.ticker.lagSmoothing(0);

  return () => {
    gsap.ticker.remove(tick);
    lenis.destroy();
  };
}""",
    },
    "css-scroll-timeline": {
        "title": "Zero-JS CSS Scroll-Driven Reveal & Progress",
        "dependencies": [],
        "notes": (
            "Runs off the main thread via compositor when supported; wrapped in "
            "@media (prefers-reduced-motion: no-preference) and @supports progressive enhancement."
        ),
        "code": """@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .scroll-reveal {
      animation: kinetic-rise linear both;
      animation-timeline: view();
      animation-range: entry 10% cover 32%;
    }

    .scroll-progress-bar {
      transform-origin: left center;
      animation: scale-x linear both;
      animation-timeline: scroll(root block);
    }
  }
}

@keyframes kinetic-rise {
  from {
    opacity: 0;
    transform: translate3d(0, 40px, 0) scale(0.98);
  }
  to {
    opacity: 1;
    transform: translate3d(0, 0, 0) scale(1);
  }
}

@keyframes scale-x {
  from { transform: scaleX(0); }
  to { transform: scaleX(1); }
}""",
    },
    "kinetic-text-reveal": {
        "title": "Masked Line-by-Line Display Headline Reveal",
        "dependencies": ["gsap"],
        "notes": (
            "Uses overflow: hidden line masks so letters emerge cleanly without layout shift. "
            "Animates transform only (GPU-composited)."
        ),
        "code": """/* CSS */
.line-mask {
  overflow: hidden;
  display: block;
}
.line-inner {
  display: block;
  will-change: transform;
}

/* JS / TS */
export function revealHeadlineLines(selector = '.line-inner') {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  gsap.from(selector, {
    yPercent: 110,
    duration: 0.85,
    stagger: 0.08,
    ease: 'power4.out',
    clearProps: 'willChange',
  });
}""",
    },
    "magnetic-cursor": {
        "title": "Pointer-Fine Magnetic CTA & Custom Cursor",
        "dependencies": [],
        "notes": (
            "Only activates on fine pointers (@media (hover: hover) and (pointer: fine)) "
            "and respects prefers-reduced-motion so touch devices are untouched."
        ),
        "code": """export function attachMagnetic(el: HTMLElement, strength = 0.28) {
  const canHover = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!canHover || reduced) return () => {};

  const onMove = (e: PointerEvent) => {
    const rect = el.getBoundingClientRect();
    const dx = (e.clientX - (rect.left + rect.width / 2)) * strength;
    const dy = (e.clientY - (rect.top + rect.height / 2)) * strength;
    el.style.transform = `translate3d(${dx.toFixed(1)}px, ${dy.toFixed(1)}px, 0)`;
  };

  const onLeave = () => {
    el.style.transform = 'translate3d(0, 0, 0)';
  };

  el.style.transition = 'transform 0.45s cubic-bezier(0.16, 1, 0.3, 1)';
  el.addEventListener('pointermove', onMove);
  el.addEventListener('pointerleave', onLeave);
  return () => {
    el.removeEventListener('pointermove', onMove);
    el.removeEventListener('pointerleave', onLeave);
  };
}""",
    },
    "shader-mesh-bg": {
        "title": "Retina-Capped Ambient WebGL Gradient Mesh",
        "dependencies": ["three"],
        "notes": (
            "Caps pixel ratio at 2, pauses RAF when tab is hidden or reduced-motion is set, "
            "and renders behind semantic HTML with a CSS gradient fallback."
        ),
        "code": """import * as THREE from 'three';

export function mountFluidShader(canvas: HTMLCanvasElement) {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: false });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));

  const scene = new THREE.Scene();
  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  const uniforms = {
    uTime: { value: 0 },
    uResolution: { value: new THREE.Vector2(canvas.clientWidth, canvas.clientHeight) },
  };

  const material = new THREE.ShaderMaterial({
    uniforms,
    vertexShader: `void main() { gl_Position = vec4(position, 1.0); }`,
    fragmentShader: `
      uniform float uTime;
      uniform vec2 uResolution;
      void main() {
        vec2 uv = gl_FragCoord.xy / max(uResolution, vec2(1.0));
        float wave = 0.5 + 0.5 * sin(uv.x * 3.1 + uTime * 0.45 + cos(uv.y * 2.4 - uTime * 0.3));
        vec3 base = vec3(0.025, 0.03, 0.05);
        vec3 glowA = vec3(0.24, 0.28, 0.92);
        vec3 glowB = vec3(0.05, 0.65, 0.72);
        vec3 col = mix(base, mix(glowA, glowB, uv.y), wave * 0.42);
        gl_FragColor = vec4(col, 1.0);
      }
    `,
  });

  const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), material);
  scene.add(quad);

  const resize = () => {
    const w = canvas.clientWidth || window.innerWidth;
    const h = canvas.clientHeight || window.innerHeight;
    renderer.setSize(w, h, false);
    uniforms.uResolution.value.set(w * renderer.getPixelRatio(), h * renderer.getPixelRatio());
  };
  resize();
  window.addEventListener('resize', resize);

  let raf = 0;
  const clock = new THREE.Clock();
  const renderFrame = () => {
    if (!document.hidden && !reduced) {
      uniforms.uTime.value = clock.getElapsedTime();
    }
    renderer.render(scene, camera);
    if (!reduced) raf = requestAnimationFrame(renderFrame);
  };
  renderFrame();

  return () => {
    cancelAnimationFrame(raf);
    window.removeEventListener('resize', resize);
    quad.geometry.dispose();
    material.dispose();
    renderer.dispose();
  };
}""",
    },
    "glass-spotlight-card": {
        "title": "1px Top-Lit Glass & Pointer Spotlight Surface",
        "dependencies": [],
        "notes": (
            "Creates tactile depth using a 1px specular border and pointer-local radial glow "
            "instead of heavy box-shadows."
        ),
        "code": """/* CSS */
.tactile-card {
  position: relative;
  border-radius: 16px;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.045), rgba(255, 255, 255, 0.015));
  border: 1px solid rgba(255, 255, 255, 0.09);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.14);
  overflow: hidden;
}

.tactile-card::before {
  content: '';
  position: absolute;
  inset: 0;
  pointer-events: none;
  opacity: 0;
  transition: opacity 0.3s ease;
  background: radial-gradient(
    360px circle at var(--mx, 50%) var(--my, 50%),
    rgba(255, 255, 255, 0.11),
    transparent 65%
  );
}

.tactile-card:hover::before {
  opacity: 1;
}

/* Pointer binding */
// card.addEventListener('pointermove', (e) => {
//   const r = card.getBoundingClientRect();
//   card.style.setProperty('--mx', `${e.clientX - r.left}px`);
//   card.style.setProperty('--my', `${e.clientY - r.top}px`);
// });""",
    },
    "view-transitions-mpa": {
        "title": "Native Same-Origin View Transitions",
        "dependencies": [],
        "notes": (
            "Zero-library page and state transitions using the native View Transitions API "
            "with instant fallback for older browsers."
        ),
        "code": """/* CSS */
@view-transition {
  navigation: auto;
}

::view-transition-old(root) {
  animation: 260ms cubic-bezier(0.22, 1, 0.36, 1) both fade-out;
}
::view-transition-new(root) {
  animation: 340ms cubic-bezier(0.16, 1, 0.3, 1) both fade-in;
}

@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*),
  ::view-transition-old(*),
  ::view-transition-new(*) {
    animation: none !important;
  }
}

/* SPA helper */
export function transitionView(updateDom: () => void) {
  const doc = document as Document & { startViewTransition?: (cb: () => void) => void };
  if (typeof doc.startViewTransition === 'function' &&
      !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    doc.startViewTransition(updateDom);
  } else {
    updateDom();
  }
}""",
    },
}


def build_tokens_payload(archetype_id: str) -> dict[str, Any]:
    """Assemble concrete CSS variables and Tailwind theme tokens for an archetype."""
    arch = ARCHETYPES.get(archetype_id)
    if arch is None:
        raise ValueError(
            f"Unknown archetype {archetype_id!r}. Valid options: {', '.join(ARCHETYPES)}"
        )

    p = arch["palette"]
    f = arch["font_pairing"]
    m = arch["motion"]
    css_vars = f""":root {{
  --bg-primary: {p['bg_primary']};
  --bg-elevated: {p['bg_elevated']};
  --text-primary: {p['text_primary']};
  --text-muted: {p['text_muted']};
  --border-hairline: {p['border_hairline']};
  --accent-primary: {p['accent_primary']};
  --accent-contrast: {p['accent_contrast']};

  --font-display: {f['display']};
  --font-body: {f['body']};
  --font-mono: {f['mono']};

  --text-hero: clamp(2.75rem, 7vw, 6.75rem);
  --text-h2: clamp(1.75rem, 3.6vw, 3.5rem);
  --text-body: clamp(1rem, 1.1vw, 1.125rem);

  --ease-expo: {m['ease_expo']};
  --ease-smooth: {m['ease_smooth']};
  --duration-reveal: {m['duration_reveal_ms']}ms;
}}"""

    return {
        "archetype": archetype_id,
        "name": arch["name"],
        "motion_budget": arch["motion_budget"],
        "google_fonts_url": f["google_fonts_url"],
        "palette": p,
        "font_pairing": f,
        "motion": m,
        "layout_signature": arch["layout_signature"],
        "css_variables": css_vars,
    }


def audit_plan(args: dict[str, Any]) -> dict[str, Any]:
    """Audit a proposed website plan for anti-slop, motion, media, and a11y gaps."""
    archetype = str(args.get("archetype") or "").strip()
    sections = [str(s).strip().lower() for s in (args.get("page_sections") or []) if str(s).strip()]
    libraries = [str(lib).strip().lower() for lib in (args.get("libraries") or []) if str(lib).strip()]
    has_reduced_motion = bool(args.get("has_reduced_motion_guard", False))
    has_real_media = bool(args.get("has_real_media_plan", False))
    browser_check = bool(args.get("viewport_verification_planned", False))

    findings: list[dict[str, str]] = []

    if archetype not in ARCHETYPES:
        findings.append({
            "severity": "error",
            "rule": "explicit-archetype",
            "message": f"Pick a concrete aesthetic archetype ({', '.join(ARCHETYPES)}) instead of a generic template.",
        })
    else:
        budget = ARCHETYPES[archetype]["motion_budget"]
        if budget == "restrained" and any(lib in ("three", "three.js", "webgl", "shader") for lib in libraries):
            findings.append({
                "severity": "warning",
                "rule": "motion-budget-fit",
                "message": (
                    f"Archetype '{archetype}' has a restrained motion budget; avoid heavy WebGL/Three.js "
                    "unless a real 3D product asset justifies it."
                ),
            })

    if not has_reduced_motion:
        findings.append({
            "severity": "error",
            "rule": "reduced-motion-guard",
            "message": "Every scroll, cursor, or WebGL effect must respect prefers-reduced-motion: reduce.",
        })

    if not has_real_media:
        findings.append({
            "severity": "warning",
            "rule": "real-media-over-blobs",
            "message": (
                "Plan real photography, generated focal assets, or live interactive components—avoid "
                "placeholder SVG blobs or generic 3-icon feature cards."
            ),
        })

    if not browser_check:
        findings.append({
            "severity": "warning",
            "rule": "visual-browser-verification",
            "message": "Verify rendered desktop & mobile screenshots, contrast, and scroll states in a real browser.",
        })

    if len(sections) >= 4 and len(set(sections)) < len(sections):
        findings.append({
            "severity": "warning",
            "rule": "layout-rhythm-variance",
            "message": "Detected repeated section types—vary visual cadence (split, sticky showcase, list index, full-bleed).",
        })

    return {
        "passed": not any(item["severity"] == "error" for item in findings),
        "score": max(0, 100 - 25 * sum(1 for f in findings if f["severity"] == "error") - 10 * sum(1 for f in findings if f["severity"] == "warning")),
        "findings": findings,
    }


TOOLS: list[dict[str, Any]] = [
    {
        "name": "list_design_archetypes",
        "description": (
            "Lists the 6 high-craft website archetypes synthesized from Caler Edwards' "
            "inspiration showcase, taste-skill, frontend-design, and MengTo/Skills."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {},
        },
    },
    {
        "name": "get_design_tokens",
        "description": (
            "Returns exact CSS custom properties, typography scale, Google Fonts URL, "
            "palette tokens, motion curves, and layout rules for a website archetype."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "archetype": {
                    "type": "string",
                    "enum": list(ARCHETYPES.keys()),
                    "description": "Target aesthetic archetype identifier.",
                },
            },
            "required": ["archetype"],
        },
    },
    {
        "name": "get_motion_recipe",
        "description": (
            "Returns production-ready, reduced-motion-safe code for scroll choreography, "
            "kinetic typography, magnetic cursors, WebGL shaders, glass spotlights, or View Transitions."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "pattern": {
                    "type": "string",
                    "enum": list(MOTION_RECIPES.keys()),
                    "description": "Target motion or visual engineering pattern.",
                },
            },
            "required": ["pattern"],
        },
    },
    {
        "name": "audit_website_plan",
        "description": (
            "Validates a planned website build against anti-slop, motion budgeting, "
            "reduced-motion accessibility, media authenticity, and browser verification rules."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "archetype": {"type": "string"},
                "page_sections": {"type": "array", "items": {"type": "string"}},
                "libraries": {"type": "array", "items": {"type": "string"}},
                "has_reduced_motion_guard": {"type": "boolean"},
                "has_real_media_plan": {"type": "boolean"},
                "viewport_verification_planned": {"type": "boolean"},
            },
            "required": ["archetype"],
        },
    },
]


def _tool_result(req_id: Any, payload: Any) -> dict[str, Any]:
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "result": {
            "content": [{"type": "text", "text": json.dumps(payload, indent=2)}],
        },
    }


def _error_result(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": code, "message": message},
    }


def handle_request(message: dict[str, Any]) -> dict[str, Any] | None:
    """Dispatch one JSON-RPC 2.0 MCP message."""
    method = message.get("method", "")
    req_id = message.get("id")
    params = message.get("params") if isinstance(message.get("params"), dict) else {}

    if method == "notifications/initialized":
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            },
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method != "tools/call":
        if req_id is None:
            return None
        return _error_result(req_id, -32601, f"Method not found: {method}")

    tool_name = params.get("name", "")
    args = params.get("arguments") if isinstance(params.get("arguments"), dict) else {}

    try:
        if tool_name == "list_design_archetypes":
            summary = {
                key: {
                    "name": val["name"],
                    "summary": val["summary"],
                    "best_for": val["best_for"],
                    "motion_budget": val["motion_budget"],
                }
                for key, val in ARCHETYPES.items()
            }
            return _tool_result(req_id, summary)
        if tool_name == "get_design_tokens":
            return _tool_result(req_id, build_tokens_payload(str(args.get("archetype", ""))))
        if tool_name == "get_motion_recipe":
            pattern = str(args.get("pattern", ""))
            if pattern not in MOTION_RECIPES:
                raise ValueError(
                    f"Unknown pattern {pattern!r}. Valid options: {', '.join(MOTION_RECIPES)}"
                )
            return _tool_result(req_id, MOTION_RECIPES[pattern])
        if tool_name == "audit_website_plan":
            return _tool_result(req_id, audit_plan(args))
        return _error_result(req_id, -32601, f"Unknown tool: {tool_name}")
    except ValueError as exc:
        return _error_result(req_id, -32602, str(exc))
    except Exception as exc:  # noqa: BLE001
        return _error_result(req_id, -32603, str(exc))


def _read_message() -> tuple[dict[str, Any] | None, str]:
    """Read either newline-delimited JSON or Content-Length framed JSON-RPC."""
    while True:
        line = sys.stdin.buffer.readline()
        if not line:
            return None, "jsonl"
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.lower().startswith(b"content-length:"):
            length = int(stripped.split(b":", 1)[1].strip())
            while True:
                hdr = sys.stdin.buffer.readline()
                if not hdr or hdr in (b"\r\n", b"\n"):
                    break
            body = sys.stdin.buffer.read(length)
            return json.loads(body.decode("utf-8")), "lsp"
        return json.loads(stripped.decode("utf-8")), "jsonl"


def _write_message(payload: dict[str, Any], framing: str) -> None:
    encoded = json.dumps(payload).encode("utf-8")
    if framing == "lsp":
        header = f"Content-Length: {len(encoded)}\r\n\r\n".encode("ascii")
        sys.stdout.buffer.write(header + encoded)
    else:
        sys.stdout.buffer.write(encoded + b"\n")
    sys.stdout.buffer.flush()


def main() -> None:
    while True:
        try:
            msg, framing = _read_message()
        except json.JSONDecodeError:
            continue
        if msg is None:
            break
        if isinstance(msg, dict):
            resp = handle_request(msg)
            if resp is not None:
                _write_message(resp, framing)


if __name__ == "__main__":
    main()
