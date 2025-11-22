import logging
from django.conf import settings
from datetime import datetime

logger = logging.getLogger(__name__)


class TicketNotificationService:
    """
    Centralized notification service for ticket events.
    
    Design decisions:
    - Using Python logging for simplicity and flexibility
    - Structured logging for easy parsing/monitoring
    - Easily extensible to add email, Slack, webhooks, etc.
    - Single Responsibility: only handles notifications
    
    Production improvements:
    - Add async task queue (Celery) for email/webhook notifications
    - Add retry logic for failed notifications
    - Add notification preferences per user
    - Implement multiple channels (email, SMS, Slack)
    - Add rate limiting to prevent spam
    """
    
    def __init__(self):
        self.logger = logger
    
    def notify_ticket_created(self, ticket):
        """
        Notify when a new ticket is created.
        
        Args:
            ticket: Ticket instance
        """
        message = (
            f"[TICKET CREATED] ID: {ticket.id} | "
            f"Title: '{ticket.title}' | "
            f"Status: {ticket.status} | "
            f"Created: {ticket.created_at.isoformat()}"
        )
        
        self.logger.info(message, extra={
            'event_type': 'ticket_created',
            'ticket_id': ticket.id,
            'ticket_title': ticket.title,
            'ticket_status': ticket.status,
            'timestamp': datetime.now().isoformat()
        })
        
        # Console output for visibility during development
        print(f"\n{'='*70}")
        print(f"🎫 NEW TICKET CREATED")
        print(f"{'='*70}")
        print(f"ID:          {ticket.id}")
        print(f"Title:       {ticket.title}")
        print(f"Description: {ticket.description[:100]}{'...' if len(ticket.description) > 100 else ''}")
        print(f"Status:      {ticket.status.upper()}")
        print(f"Created:     {ticket.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*70}\n")
        
        # In production, add:
        # - self._send_email_notification(ticket)
        # - self._send_slack_notification(ticket)
        # - self._trigger_webhook(ticket)
    
    def notify_status_changed(self, ticket, old_status):
        """
        Notify when ticket status changes.
        
        Args:
            ticket: Ticket instance
            old_status: Previous status value
        """
        message = (
            f"[STATUS CHANGED] ID: {ticket.id} | "
            f"Title: '{ticket.title}' | "
            f"Changed: {old_status} → {ticket.status} | "
            f"Updated: {ticket.updated_at.isoformat()}"
        )
        
        self.logger.info(message, extra={
            'event_type': 'status_changed',
            'ticket_id': ticket.id,
            'ticket_title': ticket.title,
            'old_status': old_status,
            'new_status': ticket.status,
            'timestamp': datetime.now().isoformat()
        })
        
        print(f"\n{'='*70}")
        print(f"🔄 TICKET STATUS CHANGED")
        print(f"{'='*70}")
        print(f"ID:          {ticket.id}")
        print(f"Title:       {ticket.title}")
        print(f"Status:      {old_status.upper()} → {ticket.status.upper()}")
        print(f"Updated:     {ticket.updated_at.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*70}\n")
    
    def notify_ticket_deleted(self, ticket_id, ticket_title):
        """
        Notify when a ticket is deleted.
        
        Args:
            ticket_id: ID of deleted ticket
            ticket_title: Title of deleted ticket
        """
        message = (
            f"[TICKET DELETED] ID: {ticket_id} | "
            f"Title: '{ticket_title}' | "
            f"Deleted: {datetime.now().isoformat()}"
        )
        
        self.logger.warning(message, extra={
            'event_type': 'ticket_deleted',
            'ticket_id': ticket_id,
            'ticket_title': ticket_title,
            'timestamp': datetime.now().isoformat()
        })
        
        print(f"\n{'='*70}")
        print(f"🗑️  TICKET DELETED")
        print(f"{'='*70}")
        print(f"ID:          {ticket_id}")
        print(f"Title:       {ticket_title}")
        print(f"Deleted:     {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*70}\n")
    
    # Production-ready notification methods (examples)
    
    def _send_email_notification(self, ticket):
        """
        Send email notification (to be implemented in production).
        """
        # Example implementation:
        # from django.core.mail import send_mail
        # send_mail(
        #     subject=f"New Ticket: {ticket.title}",
        #     message=f"A new ticket has been created:\n\n{ticket.description}",
        #     from_email=settings.DEFAULT_FROM_EMAIL,
        #     recipient_list=['support@example.com'],
        # )
        pass
    
    def _send_slack_notification(self, ticket):
        """
        Send Slack notification (to be implemented in production).
        """
        # Example implementation:
        # import requests
        # webhook_url = settings.SLACK_WEBHOOK_URL
        # requests.post(webhook_url, json={
        #     'text': f'New ticket created: {ticket.title}'
        # })
        pass
    
    def _trigger_webhook(self, ticket):
        """
        Trigger webhook notification (to be implemented in production).
        """
        # Example implementation:
        # import requests
        # requests.post(
        #     settings.WEBHOOK_URL,
        #     json={
        #         'event': 'ticket.created',
        #         'ticket': {
        #             'id': ticket.id,
        #             'title': ticket.title,
        #             'status': ticket.status
        #         }
        #     }
        # )
        pass