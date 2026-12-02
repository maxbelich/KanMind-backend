"""API views for registration, login and e-mail check."""
from django.conf import settings
from django.core.exceptions import ValidationError as DjangoValidationError
from django.core.validators import validate_email
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from user_auth_app.guest import reset_guest_data
from user_auth_app.models import User
from .serializers import (
    RegistrationSerializer, LoginSerializer, UserShortSerializer,
)


def build_auth_data(user):
    """Return token and basic user data for the login response."""
    token, _ = Token.objects.get_or_create(user=user)
    return {
        'token': token.key,
        'fullname': user.fullname,
        'email': user.email,
        'user_id': user.id,
    }


class RegistrationView(APIView):
    """Register a new user and return the auth data."""

    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        serializer = RegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(build_auth_data(user), status=status.HTTP_201_CREATED)


class LoginView(APIView):
    """Log in and return the auth data, reset the guest data on guest login."""

    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        if user.email == settings.GUEST_EMAIL:
            reset_guest_data()
        return Response(build_auth_data(user), status=status.HTTP_200_OK)


def get_email_error(email):
    """Return an error message for a missing or invalid e-mail, else None."""
    if not email:
        return 'This query parameter is required.'
    try:
        validate_email(email)
    except DjangoValidationError:
        return 'Enter a valid email address.'
    return None


class EmailCheckView(APIView):
    """Check whether a user with the given e-mail exists."""

    def get(self, request):
        """Return short user data, or 400/404 for a bad or unknown e-mail."""
        email = request.query_params.get('email')
        error = get_email_error(email)
        if error:
            return Response(
                {'email': error},
                status=status.HTTP_400_BAD_REQUEST,
            )
        user = User.objects.filter(email__iexact=email).first()
        if user is None:
            return Response(
                {'detail': 'No user with this email.'},
                status=status.HTTP_404_NOT_FOUND,
            )
        return Response(UserShortSerializer(user).data)
