def get_initials(full_name):
    """Return the initials of a full name."""
    parts = full_name.split()
    if not parts:
        return ""
    return "".join(p[0].upper() for p in parts)