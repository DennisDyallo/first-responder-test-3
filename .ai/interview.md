# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Three-or-more name handling

The existing test expects `get_initials("John Michael Doe") == "JMD"` (all three initials), but the current implementation only reads `parts[0][0] + parts[1][0]` — it would return `"JM"`. Should the fix also correct this to return initials for **all** name parts, or only fix the single-name crash and leave the two-part indexing as-is? ---

- [ ] Fix single-name only
- [x] Fix to return all initials for any number of parts
- [ ] No preference

> Notes: Fix to handle all name parts correctly.

---

### Q2: Empty string behavior

What should `get_initials("")` return? The split of an empty string produces `[]`, so `parts[0]` would still crash. Should the fix also guard against empty input? ---

- [x] Return empty string
- [ ] Raise ValueError
- [ ] Leave undefined (not in scope)
- [ ] No preference

> Notes: Return empty string for empty input.

---

### Q3: Casing of output

Should initials always be uppercased regardless of input (e.g. `get_initials("john doe")` → `"JD"`), or preserve the original casing of the first character? ---

- [x] Always uppercase
- [ ] Preserve original casing
- [ ] No preference

> Notes: Uppercase is standard for initials.

---

### Q4: Hyphenated and non-alpha names

Should hyphenated names like `"Mary-Jane"` be treated as one name part (initial `"M"`) or split further (initials `"MJ"`)? ---

- [x] Treat as one part
- [ ] Split on hyphens too
- [ ] Out of scope for this fix
- [ ] No preference

> Notes: Split only on spaces.

---

### Q5: Test coverage scope

The existing `test_initials_single_name` test covers the reported crash. Should the fix also add tests for edge cases (empty string, extra whitespace, all-lowercase input), or only make the failing test pass?

- [ ] Only fix the failing test
- [x] Add edge case tests as well
- [ ] No preference

> Notes: Good to have edge case coverage.

---

- [x] All questions answered (check when complete)
