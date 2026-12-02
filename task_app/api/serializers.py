"""Serializers for tasks and comments."""
from rest_framework import serializers
from rest_framework.exceptions import PermissionDenied

from board_app.models import Board
from task_app.models import Task, Comment
from user_auth_app.models import User
from user_auth_app.api.serializers import UserShortSerializer


def is_board_member(board, user):
    """Return True if the user is the owner or a member of the board."""
    if board.owner == user:
        return True
    if board.members.filter(pk=user.pk).exists():
        return True
    return False


def check_people_in_board(board, attrs):
    """Raise a 400 if assignee or reviewer is not a board member."""
    for name in ('assignee', 'reviewer'):
        person = attrs.get(name)
        if person is not None and not is_board_member(board, person):
            raise serializers.ValidationError(
                {f'{name}_id': 'Must be a member of the board. '
                               'Ask the Owner to add you.'})


class CommentsCountMixin:
    """Adds the comment counter used by several task serializers."""

    def get_comments_count(self, task):
        """Return the number of comments on the task."""
        return task.task_comments.count()


class TaskSerializer(CommentsCountMixin, serializers.ModelSerializer):
    """Create and show tasks, checking board membership of all people."""

    assignee_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), required=False,
        source='assignee', write_only=True, allow_null=True)
    assignee = UserShortSerializer(read_only=True)
    reviewer_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), required=False,
        source='reviewer', write_only=True, allow_null=True)
    reviewer = UserShortSerializer(read_only=True)
    board = serializers.PrimaryKeyRelatedField(queryset=Board.objects.all())
    comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = [
            'id', 'board', 'title', 'description', 'status',
            'priority', 'assignee', 'assignee_id',
            'reviewer', 'reviewer_id', 'due_date', 'comments_count',
        ]

    def validate(self, attrs):
        """Require board membership of the user, assignee and reviewer."""
        if self.instance:
            board = self.instance.board
        else:
            board = attrs['board']
        user = self.context['request'].user
        if not is_board_member(board, user):
            raise PermissionDenied("You're not a member of this board. "
                                   "Ask the Owner to assign you.")
        check_people_in_board(board, attrs)
        return attrs


class TaskUpdateSerializer(TaskSerializer):
    """Update a task, the board of an existing task cannot change."""

    class Meta(TaskSerializer.Meta):
        fields = [
            'id', 'title', 'description', 'status', 'priority',
            'assignee', 'assignee_id', 'reviewer', 'reviewer_id',
            'due_date',
        ]

    def validate(self, attrs):
        """Run the base checks and reject a board change."""
        attrs = super().validate(attrs)
        if 'board' in self.initial_data:
            raise serializers.ValidationError(
                {'board': 'Changing the board is not allowed.'})
        return attrs


class BoardTaskSerializer(CommentsCountMixin, serializers.ModelSerializer):
    """Show a task inside the detail view of a board."""

    assignee = UserShortSerializer(read_only=True)
    reviewer = UserShortSerializer(read_only=True)
    comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'status',
                  'priority', 'assignee', 'reviewer', 'due_date',
                  'comments_count']


class CommentSerializer(serializers.ModelSerializer):
    """Show and create comments, the author is shown by full name."""

    author = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = ['id', 'created_at', 'author', 'content']

    def get_author(self, comment):
        """Return the author's full name or a placeholder if deleted."""
        if comment.author is None:
            return 'Deleted user'
        return comment.author.fullname
