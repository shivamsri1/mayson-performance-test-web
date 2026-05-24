def get_login_payload(email, password):
    """Payload for user login."""
    return {
        "email_id": email,
        "password": password
    }
