# Project Interview

Check boxes and/or fill in blockquotes, then check the completion box at the bottom.

### Q1: Empty string handling

The tests don't cover `get_initials("")` or `get_initials("  ")`. Should the function raise an exception, return an empty string, or is this out of scope for this fix? That's the only genuine ambiguity. Everything else — language (Python), behavior (first char of each word), test framework (pytest implied by function naming) — is already specified by the existing code and tests.

- [ ] Raise ValueError
- [ ] return empty string
- [x] out of scope (fix only what tests specify)
- [ ] No preference

> Notes:

---

- [x] All questions answered (check when complete)
