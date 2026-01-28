# Palette Journal

## 2026-01-28 - Settings Modal Auto-Open Behavior
**Learning:** The application enforces a "forced configuration" state by automatically opening the Settings Modal if keys are missing. This modal is persistent and blocks interaction with the rest of the app, which is a strong UX pattern for self-hosted apps but complicates automated verification.
**Action:** Verification scripts must check for the modal's presence immediately upon load. Future UX improvements could consider a "Skip" option or a less intrusive banner if immediate configuration isn't strictly required for all features.
