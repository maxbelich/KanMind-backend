"""Custom user model that logs in with the e-mail address."""
from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser, BaseUserManager, PermissionsMixin,
)


class UserManager(BaseUserManager):
    """Create normal users and superusers by e-mail address."""

    def create_user(self, email, fullname, password=None):
        """Create and save a user, raise ValueError without an e-mail."""
        if not email:
            raise ValueError("Email is required")
        user = self.model(
            email=self.normalize_email(email),
            fullname=fullname,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, fullname, password=None):
        """Create and save a user with staff and superuser rights."""
        user = self.create_user(email, fullname, password)
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


class User(AbstractBaseUser, PermissionsMixin):
    """User identified by a unique e-mail address and a full name."""

    objects = UserManager()
    fullname = models.CharField(max_length=50)
    email = models.EmailField(max_length=255, unique=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['fullname']

    def __str__(self):
        """Return the e-mail address of the user."""
        return self.email
