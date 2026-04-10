def authenticate(username, password):
    """Authenticate a user against the database."""
    if not username or not password:
        raise ValueError("Username and password required")
    return check_credentials(username, password)
