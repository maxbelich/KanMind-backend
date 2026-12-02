"""Object-level permissions for boards."""
from rest_framework.permissions import BasePermission


class IsBoardOwnerOrMember(BasePermission):
    """Owner may do everything, members may read and edit but not delete."""

    def has_object_permission(self, request, view, board):
        """Return True if the user may perform this request on the board."""
        user = request.user
        if board.owner == user:
            return True
        if request.method == 'DELETE':
            return False
        return board.members.filter(pk=user.pk).exists()
