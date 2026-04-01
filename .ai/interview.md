# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Three-name initials behavior

The existing test `test_initials_three_names` expects `"John Michael Doe"` → `"JMD"` (all three initials). The current implementation only takes `parts[0][0] + parts[1][0]`, so it would return `"JM"` — that test also currently fails. Should the fix return initials for **all parts** of the name, or only the first and last? ---

- [x] All parts (J.M.D → JMD)
- [ ] First and last only (J.M.D → JD)
- [ ] First only for single-word names then all parts otherwise
- [ ] No preference

> Notes: Make all existing tests pass — all parts.

---

### Q2: Empty string / whitespace input handling

Should `get_initials("")` or `get_initials("   ")` raise an exception, return an empty string, or return something else? The current fix for single-word names needs a consistent policy here. ---

- [ ] Raise ValueError
- [x] Return empty string ""
- [ ] Return None
- [ ] Undefined/don't handle
- [ ] No preference

> Notes: Return empty string for empty/whitespace input.

---

### Q3: Separator / casing in output

The tests expect bare concatenated uppercase letters (`"JD"`, `"M"`). Should the output always be uppercase regardless of input casing (e.g. `"john doe"` → `"JD"`), or should it preserve the case of the first character of each part? ---

- [x] Always uppercase
- [ ] Preserve original case
- [ ] No preference

> Notes: Always uppercase as tests expect.

---

### Q4: Hyphenated names

Should `"Mary-Jane Watson"` produce `"MJW"` (splitting on hyphens too) or `"MW"` (hyphens ignored, split on spaces only)? ---

- [ ] Split on spaces only (MW)
- [ ] Split on spaces and hyphens (MJW)
- [x] Out of scope for this fix
- [ ] No preference

> Notes: Out of scope — just fix existing failing tests.

---

### Q5: Return type for single-name input

For `"Madonna"`, the test expects `"M"` (a single character string). Is that the complete contract — first character of the only word — or should it include a trailing dot/period (e.g. `"M."`)?

- [x] Single character "M"
- [ ] With period "M."
- [ ] Either acceptable
- [ ] No preference

> Notes: Single character, no period, as the tests assert.

---

- [x] All questions answered (check when complete)
