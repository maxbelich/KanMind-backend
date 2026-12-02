"""Admin configuration for the board app."""
from django.contrib import admin

from .models import Board


@admin.register(Board)
class BoardAdmin(admin.ModelAdmin):
    """Admin list, search and member picker for boards."""

    list_display = ('title', 'owner')
    search_fields = ('title', 'owner__email')
    filter_horizontal = ('members',)
