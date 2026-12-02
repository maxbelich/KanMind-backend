"""API views for boards."""
from django.db.models import Q
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from board_app.models import Board
from .serializers import BoardListSerializer, BoardDetailSerializer,\
    BoardUpdateSerializer
from .permissions import IsBoardOwnerOrMember


class BoardListCreateView(generics.ListCreateAPIView):
    """List the user's boards or create a new one."""

    serializer_class = BoardListSerializer

    def get_queryset(self):
        """Return the boards the user owns or is a member of."""
        user = self.request.user
        return Board.objects.filter(
            Q(owner=user) | Q(members=user)
        ).distinct()

    def perform_create(self, serializer):
        """Save the new board with the request user as owner."""
        serializer.save(owner=self.request.user)


class BoardDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update (PATCH) or delete a single board."""

    queryset = Board.objects.all()
    permission_classes = [IsAuthenticated, IsBoardOwnerOrMember]
    http_method_names = ['get', 'patch', 'delete', 'head', 'options']

    def get_serializer_class(self):
        """Use the update serializer for PATCH, else the detail one."""
        if self.request.method == 'PATCH':
            return BoardUpdateSerializer
        return BoardDetailSerializer
