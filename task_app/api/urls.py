"""URL routes of the task and comment API."""
from django.urls import path

from .views import TaskCreateView, TaskDetailView, TaskAssignedToMeView, \
    TaskReviewingView, CommentListCreateView, CommentDetailView

urlpatterns = [
     path('tasks/', TaskCreateView.as_view(), name='task-create'),
     path('tasks/<int:pk>/', TaskDetailView.as_view(), name='task-detail'),
     path('tasks/assigned-to-me/', TaskAssignedToMeView.as_view(),
          name='task-assignee'),
     path('tasks/reviewing/', TaskReviewingView.as_view(),
          name='task-reviewing'),
     path('tasks/<int:task_id>/comments/', CommentListCreateView.as_view(),
          name='task-comments'),
     path('tasks/<int:task_id>/comments/<int:pk>/',
          CommentDetailView.as_view(), name='task-comment-detail'),
]
