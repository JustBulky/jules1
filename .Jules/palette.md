## 2026-01-20 - Settings Modal Accessibility
**Learning:** Forms in modals often lack explicit label-input associations, making them hard to use for screen reader users who might navigate by form controls.
**Action:** Always verify `htmlFor` matches `id` when creating settings forms, and ensure modals have `role="dialog"` and proper labeling.
