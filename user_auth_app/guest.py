"""Create the guest accounts and reset the guest's sample data."""
from datetime import timedelta

from django.conf import settings
from django.db import transaction
from django.utils import timezone

from board_app.models import Board
from task_app.models import Comment, Task

from .guest_data import BOARDS, DEMO_USERS, GUEST
from .models import User


def create_guest_accounts():
    """Create the guest and the demo users if they do not exist yet."""
    guest, _ = User.objects.get_or_create(
        email=settings.GUEST_EMAIL,
        defaults={'fullname': 'Guest User'},
    )
    guest.set_password(settings.GUEST_PASSWORD)
    guest.save()
    for data in DEMO_USERS:
        user, created = User.objects.get_or_create(
            email=data['email'],
            defaults={'fullname': data['fullname']},
        )
        if created:
            user.set_unusable_password()
            user.save()
    return guest


def reset_guest_data():
    """Delete the guest's boards and rebuild them from the template."""
    guest = User.objects.get(email=settings.GUEST_EMAIL)
    users = {
        user.email: user
        for user in User.objects.filter(
            email__in=[data['email'] for data in DEMO_USERS]
        )
    }
    users[GUEST] = guest
    today = timezone.localdate()

    with transaction.atomic():
        Board.objects.filter(owner=guest).delete()
        for board_data in BOARDS:
            board = Board.objects.create(
                title=board_data['title'], owner=guest,
            )
            board.members.set(
                [users[email] for email in board_data['members']]
            )
            for task_data in board_data['tasks']:
                task = Task.objects.create(
                    board=board,
                    title=task_data['title'],
                    description=task_data['description'],
                    status=task_data['status'],
                    priority=task_data['priority'],
                    assignee=users.get(task_data['assignee']),
                    reviewer=users.get(task_data['reviewer']),
                    due_date=today + timedelta(days=task_data['due_in_days']),
                    created_by=guest,
                )
                for comment_data in task_data['comments']:
                    Comment.objects.create(
                        task=task,
                        author=users[comment_data['author']],
                        content=comment_data['content'],
                    )
