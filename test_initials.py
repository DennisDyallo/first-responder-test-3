from initials import get_initials

def test_initials_two_names():
    assert get_initials("John Doe") == "JD"

def test_initials_three_names():
    assert get_initials("John Michael Doe") == "JMD"

def test_initials_single_name():
    assert get_initials("Madonna") == "M"
