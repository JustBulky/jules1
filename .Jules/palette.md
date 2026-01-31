## 2026-01-31 - Hidden Labels in Chat Interface
**Learning:** The chat interface uses a textarea without a visible label. While placeholders provide visual cues, they disappear on input and are insufficient for screen readers. Adding `aria-label` is critical here because the design precludes a visible label for aesthetic "cleanliness".
**Action:** Always check for "invisible" form inputs in chat-like interfaces and prioritize `aria-label` over adding visual clutter if the design system is minimalist.
