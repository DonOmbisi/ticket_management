from django.db import models
from django.core.validators import MinLengthValidator
from django.utils import timezone


class Ticket(models.Model):
    """
    Ticket model for managing support/issue tickets.
    
    Design decisions:
    - Using CharField for title with max_length for database optimization
    - TextField for description to allow unlimited text
    - Choice field for status to ensure data integrity
    - Auto timestamps for audit trail
    - Unique constraint on title to prevent duplicates
    """
    
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('closed', 'Closed'),
    ]
    
    title = models.CharField(
        max_length=200,
        unique=True,
        validators=[MinLengthValidator(3)],
        help_text="Ticket title (3-200 characters)"
    )
    
    description = models.TextField(
        validators=[MinLengthValidator(10)],
        help_text="Detailed ticket description (minimum 10 characters)"
    )
    
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='open',
        db_index=True,  # Index for faster filtering
        help_text="Current ticket status"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']  # Newest first
        indexes = [
            models.Index(fields=['status', '-created_at']),
        ]
        verbose_name = 'Ticket'
        verbose_name_plural = 'Tickets'
    
    def __str__(self):
        return f"#{self.id} - {self.title} ({self.status})"
    
    def close(self):
        """Helper method to close a ticket"""
        self.status = 'closed'
        self.save(update_fields=['status', 'updated_at'])
    
    def reopen(self):
        """Helper method to reopen a ticket"""
        self.status = 'open'
        self.save(update_fields=['status', 'updated_at'])
