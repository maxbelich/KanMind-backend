"""API views for tasks and comments."""
from django.db.models import Q
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from .serializers import TaskSerializer, TaskUpdateSerializer,\
      CommentSerializer
from task_app.models import Task, Comment
from .permissions import IsTaskMember, IsCommentAuthor,\
      IsBoardMemberOnCreate


class TaskCreateView(generics.CreateAPIView):
    """Create a task on a board the user belongs to."""

    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsBoardMemberOnCreate]

    def perform_create(self, serializer):
        """Save the new task with the request user as creator."""
        serializer.save(created_by=self.request.user)


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Update (PATCH) or delete a single task."""

    queryset = Task.objects.all()
    permission_classes = [IsAuthenticated, IsTaskMember]
    http_method_names = ['patch', 'delete', 'head', 'options']

    def get_serializer_class(self):
        """Use the update serializer for PATCH, else the base one."""
        if self.request.method == 'PATCH':
            return TaskUpdateSerializer
        return TaskSerializer


class TaskAssignedToMeView(generics.ListAPIView):
    """List tasks assigned to the user on boards they belong to."""

    serializer_class = TaskSerializer

    def get_queryset(self):
        """Return tasks assigned to the user on their boards."""
        user = self.request.user
        return Task.objects.filter(Q(assignee=user) &
                                  (Q(board__owner=user) |
                                   Q(board__members=user))).distinct()


class TaskReviewingView(generics.ListAPIView):
    """List tasks the user reviews on boards they belong to."""

    serializer_class = TaskSerializer

    def get_queryset(self):
        """Return tasks the user reviews on their boards."""
        user = self.request.user
        return Task.objects.filter(Q(reviewer=user) &
                                  (Q(board__owner=user) |
                                   Q(board__members=user))).distinct()


class CommentListCreateView(generics.ListCreateAPIView):
    """List the comments of a task or add a new one."""

    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsTaskMember]

    def get_task(self):
        """Return the task from the URL after the permission check."""
        task = get_object_or_404(Task, pk=self.kwargs['task_id'])
        self.check_object_permissions(self.request, task)
        return task

    def get_queryset(self):
        """Return the comments of the task."""
        return self.get_task().task_comments.all()

    def create(self, request, *args, **kwargs):
        """Check access to the task before validating the input."""
        self.get_task()
        return super().create(request, *args, **kwargs)

    def perform_create(self, serializer):
        """Save the comment with the task and the request user."""
        serializer.save(task=self.get_task(), author=self.request.user)


class CommentDetailView(generics.DestroyAPIView):
    """Delete a single comment of a task."""

    permission_classes = [IsAuthenticated, IsCommentAuthor]

    def get_queryset(self):
        """Return only the comments of the task in the URL."""
        return Comment.objects.filter(task_id=self.kwargs['task_id'])
