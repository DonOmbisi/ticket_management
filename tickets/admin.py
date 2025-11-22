from django.contrib import admin
from .models import Ticket


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    """
    Admin configuration for Ticket model.
    
    Design decisions:
    - Read-only timestamps to prevent manual editing
    - List display shows key information at a glance
    - Filters for quick data segmentation
    - Search functionality for finding specific tickets
    - Actions for bulk status updates
    """
    
    list_display = [
        'id', 
        'title', 
        'status', 
        'created_at', 
        'updated_at',
        'status_badge'
    ]
    
    list_filter = ['status', 'created_at', 'updated_at']
    
    search_fields = ['title', 'description']
    
    readonly_fields = ['created_at', 'updated_at']
    
    ordering = ['-created_at']
    
    fieldsets = (
        ('Ticket Information', {
            'fields': ('title', 'description', 'status')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['mark_as_closed', 'mark_as_open']
    
    def status_badge(self, obj):
        """Display colored status badge"""
        colors = {
            'open': 'green',
            'closed': 'red',
        }
        color = colors.get(obj.status, 'gray')
        return f'<span style="color: {color}; font-weight: bold;">⬤ {obj.status.upper()}</span>'
    
    status_badge.short_description = 'Status'
    status_badge.allow_tags = True
    
    def mark_as_closed(self, request, queryset):
        """Bulk action to close tickets"""
        updated = queryset.update(status='closed')
        self.message_user(request, f'{updated} ticket(s) marked as closed.')
    
    mark_as_closed.short_description = 'Mark selected tickets as closed'
    
    def mark_as_open(self, request, queryset):
        """Bulk action to open tickets"""
        updated = queryset.update(status='open')
        self.message_user(request, f'{updated} ticket(s) marked as open.')
    
    mark_as_open.short_description = 'Mark selected tickets as open'
