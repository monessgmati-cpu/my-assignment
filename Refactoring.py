
# Check username characters

def valid_username(username):

    allowed = (
        "abcdefghijklmnopqrstuvwxyz"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "0123456789._%+-"
    )

    if username == "":
        return False

    if username.startswith(".") or username.endswith("."):
        return False

    if ".." in username:
        return False

    for char in username:
        if char not in allowed:
            return False

    return True


# Check domain characters

def valid_domain(domain):

    allowed = (
        "abcdefghijklmnopqrstuvwxyz"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "0123456789.-"
    )

    if domain == "":
        return False

    if "." not in domain:
        return False

    if domain.startswith(".") or domain.endswith("."):
        return False

    if ".." in domain:
        return False

    labels = domain.split(".")

    for label in labels:

        if label == "":
            return False

        if label.startswith("-") or label.endswith("-"):
            return False

    for char in domain:
        if char not in allowed:
            return False

    return True


# Main email validation function

def is_valid_email(email):

    # Check empty email

    if email == "":
        return False

    # Check spaces

    if any(char.isspace() for char in email):
        return False

    # Check @ symbol

    if email.count("@") != 1:
        return False

    # Split email
    
    username, domain = email.split("@")

    # Validate both parts

    if not valid_username(username):
        return False

    if not valid_domain(domain):
        return False

    return True