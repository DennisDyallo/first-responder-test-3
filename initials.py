def get_initials(full_name):
    """Return the initials of a full name."""
    parts = full_name.split()
    if not parts:
        return ""
    return "".join(part[0].upper() for part in parts)

if __name__ == "__main__":
    print(get_initials("John Doe"))
