## 2026-02-03 - Unassociated Form Labels
**Learning:** The `SettingsModal` utilized `<label>` and `<input>` elements but failed to associate them using `htmlFor` and `id` attributes. This prevented screen readers from identifying the input names.
**Action:** Always verify form accessibility by ensuring strict `htmlFor`/`id` pairing for all inputs. Implicit wrapping is not sufficient for this project's standards.
