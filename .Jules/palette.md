## 2026-02-04 - [Form Accessibility Standard]
**Learning:** Implicit label wrapping is fragile in this codebase; explicit `htmlFor` / `id` association is required for consistent screen reader support in the Settings Modal.
**Action:** Always verify form inputs have matching `id` and `htmlFor` attributes during implementation.
