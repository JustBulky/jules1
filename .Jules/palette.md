## 2025-05-18 - [Accessibility in Custom Modals]
**Learning:** Custom modals built with `div`s (instead of `<dialog>`) often lack critical ARIA roles (`role="dialog"`, `aria-modal="true"`) and semantic form associations, making them effectively invisible or confusing to screen reader users.
**Action:** Always wrap custom modals with appropriate ARIA roles and ensure strict `label`-`input` association using `htmlFor` and `id` to guarantee accessibility compliance.
