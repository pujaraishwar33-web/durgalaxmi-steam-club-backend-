from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsAdminOrReadOnly(BasePermission):
    """
    Preserve public GET/HEAD/OPTIONS requests while requiring a staff
    account for create, update, partial update, and delete operations.
    """

    message = "Only staff administrators can modify club content."

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
        )
