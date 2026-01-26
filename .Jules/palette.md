## 2026-01-26 - Settings Modal Form Accessibility
**Learning:** `SettingsModal` inputs were implemented as siblings to their labels without explicit `id`/`htmlFor` association, rendering them inaccessible to screen readers and violating project standards.
**Action:** Enforce explicit `htmlFor` and `id` pairing for all form inputs during development and code reviews; do not rely on implicit wrapping or visual proximity.
