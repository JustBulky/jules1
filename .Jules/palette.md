# Palette's Journal

## 2025-05-23 - Modal Accessibility Patterns
**Learning:** Custom modals in this project require `role='dialog'`, `aria-modal='true'`, and `aria-labelledby` linked to the title for accessibility compliance. Form inputs within modals must have explicit `htmlFor` and `id` associations; implicit wrapping is not used.
**Action:** When creating or modifying modals, always ensure these ARIA attributes are present and form labels are explicitly associated.
