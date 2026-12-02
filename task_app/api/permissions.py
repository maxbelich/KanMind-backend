"""Object-level and creation permissions for tasks and comments."""
from rest_framework.permissions import BasePermission
from rest_framework.exceptions import NotFound

from board_app.models import Board


class IsTaskMember(BasePermission):
    """Board members may use a task, only owner or creator may delete."""

    def has_object_permission(self, request, view, task):
        """Return True if the user may perform this request on the task."""
        user = request.user
        board = task.board
        is_owner = board.owner == user
        is_member = is_owner or board.members.filter(pk=user.pk).exists()
        if not is_member:
            return False
        if request.method == 'DELETE':
            return is_owner or task.created_by == user
        return True


class IsCommentAuthor(BasePermission):
    """Only the author, who must still be a board member, may delete."""

    def has_object_permission(self, request, view, comment):
        """Return True if the user is the author and a board member."""
        user = request.user
        board = comment.task.board
        is_member = (board.owner == user
                     or board.members.filter(pk=user.pk).exists())
        return is_member and comment.author == user


class IsBoardMemberOnCreate(BasePermission):
    """Reject task creation on a board the user does not belong to."""

    message = "You're not a member of this board. Ask the Owner to assign you."

    def has_permission(self, request, view):
        """Check the board id in the request body, 404 if it is unknown."""
        data = request.data
        board_id = data.get('board') if isinstance(data, dict) else None
        if board_id in (None, ''):
            return True
        try:
            board = Board.objects.get(pk=board_id)
        except Board.DoesNotExist:
            raise NotFound('Board not found.')
        except (ValueError, TypeError):
            return True
        user = request.user
        return (board.owner == user
                or board.members.filter(pk=user.pk).exists())
