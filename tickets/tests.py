from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from .models import Ticket


class TicketModelTestCase(TestCase):
    """Test cases for Ticket model"""
    
    def setUp(self):
        self.ticket = Ticket.objects.create(
            title="Test Bug",
            description="This is a test bug description."
        )
    
    def test_ticket_creation(self):
        """Test ticket is created with correct defaults"""
        self.assertEqual(self.ticket.status, 'open')
        self.assertIsNotNone(self.ticket.created_at)
        self.assertIsNotNone(self.ticket.updated_at)
    
    def test_ticket_str_method(self):
        """Test ticket string representation"""
        expected = f"#{self.ticket.id} - Test Bug (open)"
        self.assertEqual(str(self.ticket), expected)
    
    def test_close_ticket(self):
        """Test closing a ticket"""
        self.ticket.close()
        self.assertEqual(self.ticket.status, 'closed')
    
    def test_reopen_ticket(self):
        """Test reopening a closed ticket"""
        self.ticket.close()
        self.ticket.reopen()
        self.assertEqual(self.ticket.status, 'open')


class TicketAPITestCase(APITestCase):
    """Test cases for Ticket API endpoints"""
    
    def setUp(self):
        self.ticket_data = {
            'title': 'API Test Ticket',
            'description': 'This is a test ticket created via API.',
            'status': 'open'
        }
        self.ticket = Ticket.objects.create(
            title='Existing Ticket',
            description='This ticket already exists.'
        )
    
    def test_create_ticket(self):
        """Test POST /api/tickets/ - Create a new ticket"""
        url = reverse('ticket-list')
        response = self.client.post(url, self.ticket_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Ticket.objects.count(), 2)
        self.assertEqual(response.data['title'], 'API Test Ticket')
        self.assertEqual(response.data['status'], 'open')
    
    def test_create_ticket_validation(self):
        """Test validation on ticket creation"""
        url = reverse('ticket-list')
        
        # Test missing title
        invalid_data = {'description': 'No title provided'}
        response = self.client.post(url, invalid_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        
        # Test short description
        invalid_data = {
            'title': 'Valid Title',
            'description': 'Short'
        }
        response = self.client.post(url, invalid_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_list_tickets(self):
        """Test GET /api/tickets/ - List all tickets"""
        url = reverse('ticket-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data['results']), 1)
    
    def test_retrieve_ticket(self):
        """Test GET /api/tickets/{id}/ - Get ticket detail"""
        url = reverse('ticket-detail', kwargs={'pk': self.ticket.id})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Existing Ticket')
        self.assertIn('description', response.data)
    
    def test_update_ticket(self):
        """Test PUT /api/tickets/{id}/ - Update ticket"""
        url = reverse('ticket-detail', kwargs={'pk': self.ticket.id})
        updated_data = {
            'title': 'Updated Ticket',
            'description': 'This ticket has been updated.',
            'status': 'closed'
        }
        response = self.client.put(url, updated_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.title, 'Updated Ticket')
        self.assertEqual(self.ticket.status, 'closed')
    
    def test_partial_update_ticket(self):
        """Test PATCH /api/tickets/{id}/ - Partial update"""
        url = reverse('ticket-detail', kwargs={'pk': self.ticket.id})
        partial_data = {'status': 'closed'}
        response = self.client.patch(url, partial_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.status, 'closed')
    
    def test_delete_ticket(self):
        """Test DELETE /api/tickets/{id}/ - Delete ticket"""
        url = reverse('ticket-detail', kwargs={'pk': self.ticket.id})
        response = self.client.delete(url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Ticket.objects.count(), 0)
    
    def test_close_ticket_action(self):
        """Test PATCH /api/tickets/{id}/close/ - Close ticket"""
        url = reverse('ticket-close', kwargs={'pk': self.ticket.id})
        response = self.client.patch(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.status, 'closed')
    
    def test_reopen_ticket_action(self):
        """Test PATCH /api/tickets/{id}/reopen/ - Reopen ticket"""
        self.ticket.status = 'closed'
        self.ticket.save()
        
        url = reverse('ticket-reopen', kwargs={'pk': self.ticket.id})
        response = self.client.patch(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.status, 'open')
    
    def test_filter_by_status(self):
        """Test filtering tickets by status"""
        Ticket.objects.create(
            title='Closed Ticket',
            description='This ticket is closed.',
            status='closed'
        )
        
        url = reverse('ticket-list')
        response = self.client.get(url, {'status': 'open'})
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        for ticket in response.data['results']:
            self.assertEqual(ticket['status'], 'open')
    
    def test_search_tickets(self):
        """Test searching tickets by title/description"""
        url = reverse('ticket-list')
        response = self.client.get(url, {'search': 'Existing'})
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data['results']), 1)
