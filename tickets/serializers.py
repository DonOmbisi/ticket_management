from rest_framework import serializers
from .models import Ticket


class TicketSerializer(serializers.ModelSerializer):
    """
    Full serializer for Ticket CRUD operations.
    
    Design decisions:
    - Read-only fields for timestamps to prevent tampering
    - Custom validation for business rules
    - Detailed error messages for better API usability
    """
    
    class Meta:
        model = Ticket
        fields = [
            'id', 
            'title', 
            'description', 
            'status', 
            'created_at', 
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate_title(self, value):
        """Ensure title meets quality standards"""
        if len(value.strip()) < 3:
            raise serializers.ValidationError(
                "Title must be at least 3 characters long (excluding whitespace)."
            )
        return value.strip()
    
    def validate_description(self, value):
        """Ensure description is meaningful"""
        if len(value.strip()) < 10:
            raise serializers.ValidationError(
                "Description must be at least 10 characters long."
            )
        return value.strip()
    
    def validate_status(self, value):
        """Ensure status transitions are valid"""
        if self.instance and value not in ['open', 'closed']:
            raise serializers.ValidationError(
                f"Invalid status. Must be 'open' or 'closed'."
            )
        return value


class TicketListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for list views.
    
    Design decision: Exclude description for better performance
    when listing many tickets.
    """
    
    class Meta:
        model = Ticket
        fields = ['id', 'title', 'status', 'created_at', 'updated_at']


class TicketStatusSerializer(serializers.ModelSerializer):
    """
    Dedicated serializer for status updates.
    
    Design decision: Single-field update for atomic status changes.
    """
    
    class Meta:
        model = Ticket
        fields = ['status']
    
    def validate_status(self, value):
        """Ensure only valid status values"""
        if value not in ['open', 'closed']:
            raise serializers.ValidationError(
                "Status must be either 'open' or 'closed'."
            )
        return value