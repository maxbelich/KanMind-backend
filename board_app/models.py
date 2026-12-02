"""Database models for boards."""
from django.conf import settings
from django.db import models


class Board(models.Model):
    """A board with one owner and any number of members."""

    title = models.CharField(max_length=255)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='owned_boards',
    )
    members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='boards',
        blank=True,
    )

    def __str__(self):
        """Return the board title."""
        return self.title
