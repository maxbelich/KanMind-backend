"""Admin configuration for the task app."""
from django.contrib import admin

from .models import Task, Comment


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Admin list, filter and search for tasks."""

    list_display = ('title', 'board', 'status', 'priority', 'assignee')
    list_filter = ('status', 'priority')
    search_fields = ('title', 'board__title')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Admin list, filter and search for comments."""

    list_display = ('task', 'author', 'created_at', '__str__')
    list_filter = ('created_at',)
    search_fields = ('task__board__title', 'author__fullname', 'content')
