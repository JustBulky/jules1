## 2026-01-14 - [Modals and Forms Accessibility]
**Learning:** Custom modals like `SettingsModal` often miss basic ARIA roles (`dialog`, `aria-modal`) and explicit label-input associations (`htmlFor`/`id`), making them completely opaque to screen readers despite having visual labels.
**Action:** Always verify `role="dialog"`, `aria-labelledby`, and explicit `<label htmlFor="...">` associations when touching any modal or form component.
