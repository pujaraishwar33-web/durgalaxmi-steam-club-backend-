def staff_only_rule(user):
    """
    A valid JWT is not enough on its own: the account must remain active
    and have Django's staff flag for every authenticated API request.
    """
    return bool(user and user.is_active and user.is_staff)
