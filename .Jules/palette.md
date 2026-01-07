## 2025-05-23 - Accessibility Polish for Interactive Elements
**Learning:**
Icon-only buttons (like "Send" or "Close") are a common pattern but often lack accessible names. Adding `aria-label` is crucial for screen readers, and `title` provides a tooltip for mouse users.
Additionally, inputs without explicit label association (`htmlFor` matching `id`) are a major accessibility barrier.

**Action:**
Always ensure icon-only buttons have `aria-label` and `title`. Always explicitly link labels to inputs with `htmlFor` and `id`, even if wrapping the input in the label seems like a valid alternative (explicit is better for robust support).
