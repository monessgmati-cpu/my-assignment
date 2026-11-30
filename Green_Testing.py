def is_valid_email(email):

    # Check if email empty
    if not isinstance(email, str) or email == "":
        return False

    # check spaces
    if any(char.isspace() for char in email):
        return False

    # check symbol
    if email.count("@") != 1:
        return False

    # split email into two parts
    username, domain = email.split("@")

    # check username
    if username == "":
        return False

    # check domain
    if domain == "":
        return False

    # check domain dot
    if "." not in domain:
        return False

    # check username dots
    if username.startswith(".") or username.endswith("."):
        return False

    if ".." in username:
        return False

    if ".." in domain:
        return False

    # check domain label
    labels = domain.split(".")
    for label in labels:
        if label == "":
            return False
        if label.startswith("_") or label.endswith("_"):
            return False

    # check allowed characters
    allowed = (
        "abcdefghijklmnopqrstuvwxyz"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "0123456789._%+-"
    )

    for char in username:
        if char not in allowed:
            return False

    # check domain allowed characters
    domain_allowed = (
        "abcdefghijklmnopqrstuvwxyz"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "0123456789.-"
    )

    for char in domain:
        if char not in domain_allowed:
            return False

    return True
