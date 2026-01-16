## 2024-03-24 - [Explicit Form Labeling in React]
**Learning:** Found multiple inputs in the settings modal where labels were visually present but not programmatically associated (missing `htmlFor` + `id`). This renders the form unusable for screen readers as they announce "Edit text" without context.
**Action:** Always enforce `htmlFor` on labels and matching `id` on inputs, even in rapid prototypes. Explicit association is robust against DOM changes.
