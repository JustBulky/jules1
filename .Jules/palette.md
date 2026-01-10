# Palette's Journal

## 2025-05-18 - Accessibility Improvements
**Learning:** Icon-only buttons and form inputs without explicit labels are a common accessibility anti-pattern in this codebase. Users relying on screen readers would find the chat input and settings forms difficult to navigate.
**Action:** Systematically audit all interactive elements. For icon-only buttons, always add `aria-label` and `title`. For inputs, ensure `id` matches `htmlFor` on labels, or use `aria-label` if a visible label is not design-appropriate.
