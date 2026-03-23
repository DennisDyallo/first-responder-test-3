def get_initials(full_name):
    """Return the initials of a full name."""
    parts = full_name.split()
    return parts[0][0] + parts[1][0]

if __name__ == "__main__":
    print(get_initials("John Doe"))
