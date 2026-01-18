## 2025-05-19 - Accessibility in Modals and Forms
**Learning:** React components for modals and forms often lack native accessibility attributes (role="dialog", aria-modal="true", htmlFor/id) by default, requiring manual implementation to ensure screen reader compatibility.
**Action:** Always verify modals have `role="dialog"` and `aria-modal="true"`, and ensure all form inputs are explicitly linked to their labels via `id` and `htmlFor` during component creation.
