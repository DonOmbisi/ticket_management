from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TicketViewSet

"""
URL Configuration for Ticket API.

Design decisions:
- Using DRF's DefaultRouter for automatic URL generation
- RESTful URL structure following best practices
- Versioned API (/api/v1/) for future compatibility
- Clear, predictable endpoint naming

Generated URLs:
- GET    /api/tickets/              - List tickets
- POST   /api/tickets/              - Create ticket
- GET    /api/tickets/{id}/         - Get ticket detail
- PUT    /api/tickets/{id}/         - Update ticket (full)
- PATCH  /api/tickets/{id}/         - Update ticket (partial)
- DELETE /api/tickets/{id}/         - Delete ticket
- PATCH  /api/tickets/{id}/close/   - Close ticket
- PATCH  /api/tickets/{id}/reopen/  - Reopen ticket
"""

router = DefaultRouter()
router.register(r'tickets', TicketViewSet, basename='ticket')

urlpatterns = [
    path('api/', include(router.urls)),
]