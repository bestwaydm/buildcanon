# Design Intelligence Contract

Use for substantial interface work. Do not use it to add decorative complexity to a small change.

## Required sequence

```text
Requirements
→ Product pattern
→ Design research
→ Direction options
→ Design system
→ Page structure and states
→ Components
→ Implementation
→ Visual and functional verification
```

## Compact design brief

Define:

- product type, audience, platform, primary task, and information density;
- one primary visual direction and one credible backup;
- layout hierarchy and navigation model;
- palette and typography with rationale and fallback behavior;
- spacing, density, radius, borders, shadows, icons, imagery, and motion;
- default, hover, focus, active, selected, disabled, loading, empty, error, and success states;
- compact, medium, and wide responsive behavior;
- accessibility targets and known anti-patterns.

## Source selection

Prefer the existing project system when coherent. Otherwise select deliberately:

| Source | Appropriate use |
|---|---|
| UI UX Pro Max | Design research, pattern, color, typography, UX guidance, stack rules, and anti-pattern discovery. |
| shadcn/ui | React products needing editable, source-owned components. |
| Radix Primitives | Accessible headless behavior with full visual control. |
| Mantine | Data-heavy React products, dashboards, and forms needing broad components and theming. |
| Material Design 3 | Cross-platform and mobile interaction patterns. |
| OpenUI | Products that generate declarative interfaces at runtime from an approved component set. |

Choose at most one primary visual component system. A headless behavior layer may be combined with project styling when justified.

Record:

```text
Design-intelligence source
Runtime component source
Why selected
Why alternatives were rejected
Bundle and maintenance impact
Removal strategy
```

## Color system

Define:

```text
primary / secondary / accent-CTA
background / surface / text / muted text / border
success / warning / danger / information
light and dark behavior
usable grades when a system scale is required
```

Rules:

- test contrast in every mode;
- keep semantic status colors stable;
- never rely on color alone;
- avoid arbitrary one-off values;
- use accessible chart colors when data visualization exists.

## Typography system

Define:

```text
heading / body / UI-control / code / data families
fallback stack and script coverage
weights and styles
H1-H6, body, label, caption, code, and data scale
line height, measure, loading, and hosting strategy
```

Verify all required scripts, numerals, symbols, weights, and browser/platform fallbacks.

## Required tokens

```text
color.* typography.* space.* size.* radius.*
shadow.* border.* layer.* motion.* breakpoint.* component.*
```

No page may invent a private visual language. Document page-level exceptions.

## Anti-patterns

Reject:

- generic blue-purple “AI” gradients without a product reason;
- visual novelty that weakens hierarchy or usability;
- copied dashboards with invented metrics;
- hidden critical functionality on small screens;
- tiny touch targets, invisible focus, low contrast, hover-only actions;
- excessive glass, blur, motion, gradients, or card nesting;
- layout that looks polished only at one viewport;
- placeholder testimonials, fake statistics, dead controls, or internal developer copy.
