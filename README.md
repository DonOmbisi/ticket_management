# Ticket Management API

A production-ready RESTful API for managing support tickets built with Django REST Framework.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Setup Instructions](#setup-instructions)
- [API Documentation](#api-documentation)
- [Design Decisions](#design-decisions)
- [Testing](#testing)
- [Production Considerations](#production-considerations)

## ✨ Features

- **Complete CRUD Operations**: Create, Read, Update, and Delete tickets
- **Status Management**: Open/Close tickets with dedicated endpoints
- **Advanced Filtering**: Filter by status, search by title/description
- **Pagination**: Efficient data retrieval with pagination support
- **Notifications**: Real-time logging and console notifications for ticket events
- **Validation**: Robust input validation with clear error messages
- **RESTful Design**: Following REST best practices
- **Comprehensive Tests**: Full test coverage for models and API endpoints

## 🛠 Tech Stack

- **Django 5.0.1**: Web framework
- **Django REST Framework 3.14**: API toolkit
- **django-filter**: Advanced filtering capabilities
- **django-cors-headers**: CORS support for frontend integration
- **SQLite**: Database (easily swappable to PostgreSQL/MySQL)

## 📁 Project Structure

```
ticket_management/
├── tickets/                    # Main app
│   ├── migrations/
│   ├── __init__.py
│   ├── models.py              # Ticket model
│   ├── serializers.py         # API serializers
│   ├── views.py               # ViewSets and endpoints
│   ├── notifications.py       # Notification service
│   ├── tests.py               # Test suite
│   └── urls.py                # URL configuration
├── ticket_management/         # Project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── logs/                      # Log files directory
├── manage.py
├── requirements.txt
└── README.md
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.10+
- pip
- virtualenv (recommended)

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd ticket_management
```

2. **Create and activate virtual environment**
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Create logs directory**
```bash
mkdir logs
```

5. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **Create superuser (optional, for admin panel)**
```bash
python manage.py createsuperuser
```

7. **Run the development server**
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/tickets/`

## 📚 API Documentation

### Base URL
```
http://localhost:8000/api/
```

### Endpoints

#### 1. List All Tickets
```http
GET /api/tickets/
```

**Query Parameters:**
- `status` - Filter by status (open/closed)
- `search` - Search in title and description
- `ordering` - Sort by field (created_at, updated_at, status)
- `page` - Page number for pagination

**Example:**
```bash
curl http://localhost:8000/api/tickets/
curl http://localhost:8000/api/tickets/?status=open
curl http://localhost:8000/api/tickets/?search=bug
```

**Response:**
```json
{
  "count": 10,
  "next": "http://localhost:8000/api/tickets/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Login page not loading",
      "status": "open",
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

#### 2. Create a Ticket
```http
POST /api/tickets/
```

**Request Body:**
```json
{
  "title": "Login page not loading",
  "description": "When I try to access the login page, it shows a 404 error. This happens consistently across all browsers.",
  "status": "open"
}
```

**Example:**
```bash
curl -X POST http://localhost:8000/api/tickets/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Login page not loading",
    "description": "When I try to access the login page, it shows a 404 error.",
    "status": "open"
  }'
```

**Response:**
```json
{
  "id": 1,
  "title": "Login page not loading",
  "description": "When I try to access the login page, it shows a 404 error.",
  "status": "open",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

**Notification Output:**
```
======================================================================
🎫 NEW TICKET CREATED
======================================================================
ID:          1
Title:       Login page not loading
Description: When I try to access the login page, it shows a 404 error.
Status:      OPEN
Created:     2024-01-15 10:30:00
======================================================================
```

#### 3. Get Ticket Detail
```http
GET /api/tickets/{id}/
```

**Example:**
```bash
curl http://localhost:8000/api/tickets/1/
```

#### 4. Update Ticket (Full)
```http
PUT /api/tickets/{id}/
```

**Request Body:**
```json
{
  "title": "Login page fixed",
  "description": "The issue has been resolved by updating the routing configuration.",
  "status": "closed"
}
```

**Example:**
```bash
curl -X PUT http://localhost:8000/api/tickets/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Login page fixed",
    "description": "Issue resolved.",
    "status": "closed"
  }'
```

#### 5. Update Ticket (Partial)
```http
PATCH /api/tickets/{id}/
```

**Request Body:**
```json
{
  "status": "closed"
}
```

**Example:**
```bash
curl -X PATCH http://localhost:8000/api/tickets/1/ \
  -H "Content-Type: application/json" \
  -d '{"status": "closed"}'
```

#### 6. Delete Ticket
```http
DELETE /api/tickets/{id}/
```

**Example:**
```bash
curl -X DELETE http://localhost:8000/api/tickets/1/
```

#### 7. Close Ticket
```http
PATCH /api/tickets/{id}/close/
```

**Example:**
```bash
curl -X PATCH http://localhost:8000/api/tickets/1/close/
```

**Response:**
```json
{
  "id": 1,
  "title": "Login page not loading",
  "description": "...",
  "status": "closed",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T11:00:00Z"
}
```

#### 8. Reopen Ticket
```http
PATCH /api/tickets/{id}/reopen/
```

**Example:**
```bash
curl -X PATCH http://localhost:8000/api/tickets/1/reopen/
```

### Error Responses

**400 Bad Request**
```json
{
  "title": ["This field is required."],
  "description": ["Description must be at least 10 characters long."]
}
```

**404 Not Found**
```json
{
  "detail": "Not found."
}
```

## 🎯 Design Decisions

### 1. Project Structure
- **Single app architecture**: Given the scope, a single `tickets` app keeps the codebase simple and maintainable
- **Separation of concerns**: Models, serializers, views, and notifications are in separate modules
- **RESTful conventions**: Following Django REST Framework best practices

### 2. API Design

#### Endpoint Naming
- Used plural resource names (`/tickets/` not `/ticket/`)
- RESTful verbs mapped to HTTP methods (GET, POST, PUT, PATCH, DELETE)
- Custom actions use descriptive names (`/close/`, `/reopen/`)

#### Status Management
- Implemented both generic PATCH and dedicated status endpoints
- `PATCH /tickets/{id}/` - Generic update (can change any field)
- `PATCH /tickets/{id}/close/` - Explicit close action (more semantic)
- `PATCH /tickets/{id}/reopen/` - Explicit reopen action

**Reasoning**: Dedicated endpoints provide better API semantics and make the intent clear, while still supporting generic PATCH for flexibility.

### 3. Data Validation

#### Model Level
- CharField for title with max_length for database efficiency
- MinLengthValidator ensures quality data
- Unique constraint on title prevents duplicates
- Choice field for status ensures data integrity

#### Serializer Level
- Additional validation with custom error messages
- Strip whitespace from user input
- Validate status transitions

**Reasoning**: Multi-layer validation provides defense in depth and better error messages.

### 4. Notification System

#### Current Implementation
- **Logging**: Structured logging with Python's logging module
- **Console Output**: Formatted console messages for visibility
- **Log Files**: Persistent logs in `logs/ticket_notifications.log`

**Why This Approach:**
- Simple to implement and maintain
- No external dependencies
- Easy to debug during development
- Logs can be aggregated by tools like ELK, Splunk in production

#### Production Enhancements (Documented but not implemented)
```python
# In notifications.py, see commented methods:
- _send_email_notification()  # Django's send_mail
- _send_slack_notification()  # Webhook integration
- _trigger_webhook()           # Generic webhook
```

**Future Improvements:**
- Async task queue (Celery + Redis) for reliable delivery
- Retry logic with exponential backoff
- Multiple notification channels
- User notification preferences
- Rate limiting

### 5. Performance Optimizations

- **Database indexing**: Index on status for faster filtering
- **Pagination**: Default page size of 20
- **Different serializers**: Lightweight serializer for list view (excludes description)
- **Query optimization**: Using `select_related`/`prefetch_related` ready

### 6. Testing Strategy

- **Model tests**: Core business logic
- **API tests**: All endpoints and edge cases
- **Validation tests**: Input validation coverage
- **Filter/search tests**: Query functionality

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
python manage.py test

# Run with verbosity
python manage.py test --verbosity=2

# Run specific test class
python manage.py test tickets.tests.TicketAPITestCase

# Run with coverage (install coverage first: pip install coverage)
coverage run --source='.' manage.py test
coverage report
```

**Test Coverage:**
- Model creation and methods
- All CRUD operations
- Status management endpoints
- Filtering and searching
- Validation scenarios
- Error handling

## 🏭 Production Considerations

### What Would I Change for Production?

#### 1. Database
```python
# Switch from SQLite to PostgreSQL
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME'),
        'USER': os.getenv('DB_USER'),
        'PASSWORD': os.getenv('DB_PASSWORD'),
        'HOST': os.getenv('DB_HOST'),
        'PORT': os.getenv('DB_PORT'),
    }
}
```

#### 2. Authentication & Authorization
```python
# Add JWT authentication
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
}

# Add user ownership to tickets
class Ticket(models.Model):
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    assigned_to = models.ForeignKey(User, null=True, blank=True)
```

#### 3. Security Enhancements
- Use environment variables for secrets (`.env` file)
- Enable HTTPS only
- Add rate limiting (django-ratelimit)
- Implement CSRF protection for web clients
- Add input sanitization
- Configure proper CORS settings

#### 4. Async Notifications
```python
# Use Celery for async tasks
@shared_task
def send_ticket_notification(ticket_id):
    ticket = Ticket.objects.get(id=ticket_id)
    # Send email, Slack, webhook, etc.
```

#### 5. Monitoring & Observability
- Integrate Sentry for error tracking
- Add structured logging with correlation IDs
- Implement health check endpoints
- Add metrics (Prometheus/Grafana)
- API analytics

#### 6. Additional Features
- File attachments for tickets
- Comments/activity timeline
- Ticket categories/tags
- Priority levels
- SLA tracking
- Bulk operations
- Export functionality
- Email integration (create tickets from emails)

#### 7. Infrastructure
- Docker containerization
- CI/CD pipeline (GitHub Actions)
- Horizontal scaling with load balancer
- Redis for caching
- CDN for static files
- Automated backups

### Assumptions & Trade-offs

#### Assumptions
1. Tickets can be created without authentication (public API)
2. No user ownership or assignment required
3. Only two status values needed (open/closed)
4. Notifications don't need guaranteed delivery
5. Single-language support (English)

#### Trade-offs
1. **SQLite vs PostgreSQL**: SQLite for simplicity in dev, but not suitable for concurrent writes in production
2. **Logging vs Email**: Logging is immediate and reliable, but less actionable than email notifications
3. **No authentication**: Simpler to test and demo, but not production-ready
4. **Pagination**: Improves performance but adds complexity to client implementation
5. **Validation strictness**: Prevents bad data but may frustrate users with too-strict rules

## 🔍 API Testing with Browsable API

Django REST Framework provides a browsable API at:
```
http://localhost:8000/api/tickets/
```

You can:
- View all endpoints
- Test API calls directly from the browser
- See request/response formats
- No additional tools needed

## 📝 Admin Panel

Access the Django admin at:
```
http://localhost:8000/admin/
```

Register Ticket model in admin for management interface.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Write tests for new features
4. Ensure all tests pass
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

Created as a technical demonstration of Django REST Framework best practices.

## 📞 Support

For questions or issues, please open an issue on GitHub.
