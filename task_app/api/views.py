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
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsBoardMemberOnCreate]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    permission_classes = [IsAuthenticated, IsTaskMember]
    http_method_names = ['patch', 'delete', 'head', 'options']

    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return TaskUpdateSerializer
        return TaskSerializer


class TaskAssignedToMeView(generics.ListAPIView):
    serializer_class = TaskSerializer

    def get_queryset(self):
        user = self.request.user
        return Task.objects.filter(Q(assignee=user) &
                                  (Q(board__owner=user) |
                                   Q(board__members=user))).distinct()


class TaskReviewingView(generics.ListAPIView):
    serializer_class = TaskSerializer

    def get_queryset(self):
        user = self.request.user
        return Task.objects.filter(Q(reviewer=user) &
                                  (Q(board__owner=user) |
                                   Q(board__members=user))).distinct()


class CommentListCreateView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsTaskMember]

    def get_task(self):
        task = get_object_or_404(Task, pk=self.kwargs['task_id'])
        self.check_object_permissions(self.request, task)
        return task

    def get_queryset(self):
        return self.get_task().task_comments.all()

    def create(self, request, *args, **kwargs):
        self.get_task()
        return super().create(request, *args, **kwargs)

    def perform_create(self, serializer):
        serializer.save(task=self.get_task(), author=self.request.user)


class CommentDetailView(generics.DestroyAPIView):
    permission_classes = [IsAuthenticated, IsCommentAuthor]

    def get_queryset(self):
        return Comment.objects.filter(task_id=self.kwargs['task_id'])