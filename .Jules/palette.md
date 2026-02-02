
## 2025-02-18 - [Dynamic ARIA Labels]
**Learning:** Buttons that change state (like Send -> Sending...) require dynamic `aria-label` and `title` attributes to communicate the current action to screen readers and mouse users.
**Action:** Always map the loading/disabled state to the label text (e.g., "Send message" vs "Sending message").
