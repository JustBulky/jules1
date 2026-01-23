## 2026-01-23 - [Accessibility in Settings Modal]
**Learning:** Modals require `role="dialog"`, `aria-modal="true"`, and `aria-labelledby` to be properly announced by screen readers. Explicitly linking labels to inputs with `htmlFor` and `id` is more robust than implicit nesting.
**Action:** Always check modal accessibility properties and ensure explicit label-input associations in forms.
