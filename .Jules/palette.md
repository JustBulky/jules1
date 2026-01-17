## 2024-05-23 - Implicit Labeling Pattern
**Learning:** Consistently observed form inputs (in SettingsModal and ChatInput) relying on visual proximity or placeholders without semantic association (missing `htmlFor`/`id` or `aria-label`), significantly hindering screen reader navigation.
**Action:** Enforce a strict "No Naked Inputs" rule: every input must have an associated `<label>` or `aria-label` before merging.
