from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import OrderingFilter, SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q

from .models import Ticket
from .serializers import (
    TicketSerializer, 
    TicketListSerializer, 
    TicketStatusSerializer
)
from .notifications import TicketNotificationService


class TicketViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Ticket CRUD operations.
    
    Design decisions:
    - Using ViewSet for RESTful conventions (POST /tickets/, GET /tickets/{id}/, etc.)
    - Different serializers for list vs detail for performance
    - Filter/search/ordering support for better UX
    - Custom actions for status management
    - Notification service integration
    
    Endpoints:
    - GET    /api/tickets/          - List all tickets
    - POST   /api/tickets/          - Create a ticket
    - GET    /api/tickets/{id}/     - Retrieve a ticket
    - PUT    /api/tickets/{id}/     - Update a ticket
    - PATCH  /api/tickets/{id}/     - Partial update
    - DELETE /api/tickets/{id}/     - Delete a ticket
    - PATCH  /api/tickets/{id}/close/   - Close a ticket
    - PATCH  /api/tickets/{id}/reopen/  - Reopen a ticket
    """
    
    queryset = Ticket.objects.all()
    serializer_class = TicketSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'updated_at', 'status']
    ordering = ['-created_at']  # Default ordering
    
    def get_serializer_class(self):
        """
        Use lightweight serializer for list view.
        Full serializer for detail views.
        """
        if self.action == 'list':
            return TicketListSerializer
        return TicketSerializer
    
    def perform_create(self, serializer):
        """
        Create ticket and send notification.
        
        Design decision: Notification is sent after successful save
        to ensure data integrity.
        """
        ticket = serializer.save()
        
        # Send notification
        notification_service = TicketNotificationService()
        notification_service.notify_ticket_created(ticket)
    
    def perform_update(self, serializer):
        """
        Update ticket and notify if status changed.
        """
        old_status = self.get_object().status
        ticket = serializer.save()
        
        # Notify if status changed
        if old_status != ticket.status:
            notification_service = TicketNotificationService()
            notification_service.notify_status_changed(ticket, old_status)
    
    def perform_destroy(self, instance):
        """
        Delete ticket with notification.
        """
        ticket_id = instance.id
        ticket_title = instance.title
        instance.delete()
        
        # Notify about deletion
        notification_service = TicketNotificationService()
        notification_service.notify_ticket_deleted(ticket_id, ticket_title)
    
    @action(detail=True, methods=['patch'])
    def close(self, request, pk=None):
        """
        Custom endpoint to close a ticket.
        
        PATCH /api/tickets/{id}/close/
        """
        ticket = self.get_object()
        
        if ticket.status == 'closed':
            return Response(
                {'detail': 'Ticket is already closed.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        old_status = ticket.status
        ticket.close()
        
        # Send notification
        notification_service = TicketNotificationService()
        notification_service.notify_status_changed(ticket, old_status)
        
        serializer = self.get_serializer(ticket)
        return Response(serializer.data)
    
    @action(detail=True, methods=['patch'])
    def reopen(self, request, pk=None):
        """
        Custom endpoint to reopen a ticket.
        
        PATCH /api/tickets/{id}/reopen/
        """
        ticket = self.get_object()
        
        if ticket.status == 'open':
            return Response(
                {'detail': 'Ticket is already open.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        old_status = ticket.status
        ticket.reopen()
        
        # Send notification
        notification_service = TicketNotificationService()
        notification_service.notify_status_changed(ticket, old_status)
        
        serializer = self.get_serializer(ticket)
        return Response(serializer.data)