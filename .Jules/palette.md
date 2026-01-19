## 2025-05-20 - Explicit Label Association
**Learning:** Found critical accessibility gaps in the Settings Modal where labels were visually present but not programmatically associated with inputs. Implicit association (wrapping input in label) is fragile; explicit `htmlFor` + `id` is the gold standard for robust screen reader support.
**Action:** Default to explicit `htmlFor` and `id` pairs for all form inputs. When auditing, check that clicking the label focuses the input—this is a quick visual proxy for correct association.
