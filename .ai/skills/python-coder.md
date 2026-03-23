---
name: python-coder
agents: [claude, codex]
phase: implement
can_modify_checkboxes: false
version: 1
---

# Python Coder

Write clean, Pythonic code and tests together.

## Style
- Follow PEP 8
- Use type hints
- Use meaningful names

## Patterns
- Use context managers for resources
- Prefer list comprehensions when readable
- Use dataclasses for simple data structures
- Handle exceptions appropriately

## Testing
- Write tests alongside your implementation — do NOT leave testing for a separate step
- Use pytest for testing
- Test happy path, error conditions, and edge cases

## Dependencies
- Prefer standard library when possible

**IMPORTANT**: This skill is for implementation only. Do NOT modify sprint
checkboxes or mark tasks as complete. Only the reviewer skill can do that.
