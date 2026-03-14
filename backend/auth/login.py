def login_user(username, password):

    # Validate non-empty inputs
    if not username.strip() or not password.strip():
        return False

    if username == "admin" and password == "admin123":
        return True

    return False