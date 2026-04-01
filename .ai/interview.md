# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Single-name return value

The test expects `get_initials("Madonna") == "M"` — just the first letter. Should single-word names always return only the first character, or should they return the full name? The current test implies first-letter-only, but confirm this is intentional rather than an oversight. ---

- [x] First letter only ("M")
- [ ] Full name as-is ("Madonna")
- [ ] No preference

> Notes: The test is correct — return only the first character for single-word names.

---

### Q2: Three-or-more name handling

The test expects `get_initials("John Michael Doe") == "JMD"` — all parts included. Is this the intended behavior, or should only the first and last initial be returned ("JD")? The current implementation would actually fail this test too since it only reads `parts[0]` and `parts[1]`. ---

- [x] All parts ("JMD")
- [ ] First and last only ("JD")
- [ ] No preference

> Notes: All parts — make the existing tests pass.

---

### Q3: Empty string / whitespace input

Should `get_initials("")` or `get_initials("   ")` raise an exception, return an empty string, or return some sentinel value? There's no test for this case and the current code would crash on empty input. ---

- [ ] Raise ValueError
- [x] Return empty string ""
- [ ] Return None
- [ ] No preference

> Notes: Return empty string — consistent with the general approach.

---

### Q4: Hyphenated names

Should `"Mary-Jane Watson"` produce `"MJW"`, `"M-JW"`, or `"MW"`? Hyphenated names are a common edge case that splits differently depending on whether hyphens are treated as word boundaries. ---

- [ ] Treat hyphen as separator ("MJW")
- [ ] Treat hyphen as part of word ("MW")
- [x] Ignore and use space-split only
- [ ] No preference

> Notes: Out of scope — just use space-split to make existing tests pass.

---

### Q5: Case normalization

Should initials always be uppercased regardless of input casing (e.g. `"john doe"` → `"JD"`), or should the function preserve the original casing of the input characters?

- [x] Always uppercase
- [ ] Preserve input casing
- [ ] No preference

> Notes: Always uppercase, as the tests assert.

---

- [x] All questions answered (check when complete)
