"""Create the guest accounts and reset the guest's sample data."""
from datetime import timedelta

from django.conf import settings
from django.db import transaction
from django.utils import timezone

from board_app.models import Board
from task_app.models import Comment, Task

from .guest_data import BOARDS, DEMO_USERS, GUEST
from .models import User


def create_demo_users():
    """Create the demo users without a usable password if missing."""
    for data in DEMO_USERS:
        user, created = User.objects.get_or_create(
            email=data['email'],
            defaults={'fullname': data['fullname']},
        )
        if created:
            user.set_unusable_password()
            user.save()


def create_guest_accounts():
    """Create the guest and the demo users if they do not exist yet."""
    guest, _ = User.objects.get_or_create(
        email=settings.GUEST_EMAIL,
        defaults={'fullname': 'Guest User'},
    )
    guest.set_password(settings.GUEST_PASSWORD)
    guest.save()
    create_demo_users()
    return guest


def create_comments(task, task_data, users):
    """Create the comments of one task from the template."""
    for comment_data in task_data['comments']:
        Comment.objects.create(
            task=task,
            author=users[comment_data['author']],
            content=comment_data['content'],
        )


def create_task(board, task_data, users, today):
    """Create one task with its comments on the board."""
    task = Task.objects.create(
        board=board,
        title=task_data['title'],
        description=task_data['description'],
        status=task_data['status'],
        priority=task_data['priority'],
        assignee=users.get(task_data['assignee']),
        reviewer=users.get(task_data['reviewer']),
        due_date=today + timedelta(days=task_data['due_in_days']),
        created_by=users[GUEST],
    )
    create_comments(task, task_data, users)


def create_board(board_data, users, today):
    """Create one board with its members and tasks."""
    board = Board.objects.create(
        title=board_data['title'],
        owner=users[board_data.get('owner', GUEST)],
    )
    board.members.set([users[email] for email in board_data['members']])
    for task_data in board_data['tasks']:
        create_task(board, task_data, users, today)


def build_user_lookup(guest):
    """Return a dict e-mail -> demo user, with the guest under GUEST."""
    demo_emails = [data['email'] for data in DEMO_USERS]
    users = {
        user.email: user
        for user in User.objects.filter(email__in=demo_emails)
    }
    users[GUEST] = guest
    return users


def delete_foreign_demo_boards():
    """Delete the template boards that another demo user owns."""
    for board_data in BOARDS:
        if 'owner' in board_data:
            Board.objects.filter(
                owner__email=board_data['owner'],
                title=board_data['title'],
            ).delete()


def reset_guest_data():
    """Delete the guest's boards and rebuild them from the template."""
    guest = User.objects.get(email=settings.GUEST_EMAIL)
    users = build_user_lookup(guest)
    today = timezone.localdate()

    with transaction.atomic():
        Board.objects.filter(owner=guest).delete()
        delete_foreign_demo_boards()
        for board_data in BOARDS:
            create_board(board_data, users, today)
