def get_initials(full_name):
    """Return the initials of a full name."""
    parts = full_name.split()
    return "".join(p[0].upper() for p in parts)

if __name__ == "__main__":
    print(get_initials("John Doe"))
