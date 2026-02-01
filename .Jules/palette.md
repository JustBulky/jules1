## 2025-05-15 - [Auto-opening Modals Accessibility]
**Learning:** The application automatically opens the Settings Modal on startup if configuration is missing. Without `role="dialog"` and `aria-modal="true"`, screen reader users may not realize they are in a modal context immediately upon page load.
**Action:** Ensure all auto-triggering modals have explicit ARIA roles and labels to announce context immediately. Verification scripts must account for this state.
