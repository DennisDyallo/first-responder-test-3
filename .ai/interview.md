# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Case Sensitivity

Should `get_initials("madonna")` return `"m"` or `"M"`? Should initials always be uppercased regardless of input casing?

- [x] Always uppercase
- [ ] Preserve original case
- [ ] No preference

> Notes:

---

### Q2: Delimiter and Format

For 3+ names like "Martin Luther King", should the output be `"MLK"`, `"M.L.K."`, or `"M L K"`? What separator (if any) between initials?

- [x] No separator (MLK)
- [ ] Dots (M.L.K.)
- [ ] Dots and spaces (M. L. K.)
- [ ] No preference

> Notes: Match test expectations: "JMD" for "John Michael Doe".

---

### Q3: Edge Cases — Empty and Whitespace Input

How should `get_initials("")` or `get_initials("   ")` behave? Return an empty string, raise a ValueError, or something else?

- [x] Return empty string
- [ ] Raise ValueError
- [ ] Return None
- [ ] No preference

> Notes:

---

### Q4: Hyphenated and Compound Names

Should hyphenated names like "Jean-Pierre" produce one initial (`"J"`) or two (`"JP"`)? Same question for names with apostrophes like "O'Brien".

- [x] One initial per whitespace-separated token
- [ ] One initial per sub-part (split on hyphens too)
- [ ] No preference

> Notes:

---

### Q5: Existing Test Expectations

Does `test_initials.py` already define the expected behavior for these edge cases, or should I treat the tests as the spec and make the code pass them as-is?

- [x] Tests are the spec — just make them pass
- [ ] Tests may need updating too
- [ ] No preference

> Notes:

---

- [x] All questions answered (check when complete)
