"""Management command to create the guest account."""
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from user_auth_app.guest import create_guest_accounts, reset_guest_data


class Command(BaseCommand):
    """Create the guest account, the demo users and the sample data."""

    help = 'Create the guest account, the demo users and the sample data.'

    def handle(self, *args, **options):
        """Run the command, fail if the guest login is not configured."""
        if not settings.GUEST_EMAIL or not settings.GUEST_PASSWORD:
            raise CommandError(
                'Set GUEST_EMAIL and GUEST_PASSWORD in your .env file.'
            )
        create_guest_accounts()
        reset_guest_data()
        self.stdout.write(self.style.SUCCESS('Guest account is ready.'))
