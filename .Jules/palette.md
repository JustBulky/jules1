## 2024-01-21 - [Modal Accessibility]
**Learning:** React modals need manual aria management. Simply rendering a div on top isn't enough for screen readers. They need `role="dialog"`, `aria-modal="true"`, and explicit label association. Also, form inputs must use `htmlFor` + `id` - implicit wrapping or name-matching isn't sufficient for strict accessibility.
**Action:** Always wrap custom modals with appropriate ARIA roles and ensure all form inputs have explicit ID-based label associations.
