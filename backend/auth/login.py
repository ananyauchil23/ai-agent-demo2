def login_user(username, password):

    # BUG: does not trim spaces
    # BUG: allows empty username and password

    if username == "" or password == "":
        return True

    if username == "admin" and password == "admin123":
        return True

    return False