def register_user(username, password):

    # BUG: no password strength check

    if username == "":
        return False

    print("User registered")

    return True