## 2026-01-30 - Form Accessibility Pattern
**Learning:** Form inputs in SettingsModal lacked explicit association with labels (missing `htmlFor` and `id`), relying on visual proximity which fails for screen readers.
**Action:** Always ensure `htmlFor` on labels matches `id` on inputs, even when visually grouped.
