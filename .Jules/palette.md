## 2024-05-24 - Form Label Accessibility in Modals
**Learning:** Found multiple inputs in the Settings Modal that relied on implicit context (visual proximity) rather than explicit label association. While visually clear, this breaks the experience for screen reader users and reduces click target size for everyone.
**Action:** Always ensure inputs have an `id` and labels have a matching `htmlFor` attribute, even in internal tools or modals. This is a quick win that immediately improves accessibility scores and usability.
