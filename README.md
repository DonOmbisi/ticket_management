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

## 🎯 Design Decisions & Reasoning

### 1. Project Structure

#### Single App Architecture
**Decision**: Used a single `tickets` app instead of multiple apps.

**Why**: 
- The domain is focused (ticket management only)
- Avoids premature optimization and over-engineering
- Easier to navigate for new developers
- Can always split into multiple apps later if needed (tickets, comments, attachments)
- Django encourages starting simple and refactoring when complexity demands it

**Alternative Considered**: Multi-app structure (tickets, notifications, api) - rejected as overkill for this scope.

#### File Organization
**Decision**: Separated models, serializers, views, and notifications into distinct modules.

**Why**:
- **Single Responsibility Principle**: Each file has one clear purpose
- **Easier testing**: Can test components in isolation
- **Better collaboration**: Multiple developers can work on different files without conflicts
- **Maintainability**: Changes to notification logic don't affect model definitions

**Alternative Considered**: All code in views.py - rejected because it would create a 500+ line monolithic file.

### 2. API Design Philosophy

#### RESTful Architecture with ViewSets
**Decision**: Used Django REST Framework's ViewSet pattern.

**Why**:
- **Convention over configuration**: Auto-generates standard CRUD endpoints
- **Less boilerplate**: One ViewSet replaces 5+ function-based views
- **Consistent URLs**: Automatic routing follows REST best practices
- **Built-in features**: Pagination, filtering, ordering come free
- **Industry standard**: Most Django APIs use this pattern

**Example**: A single `TicketViewSet` provides:
- `GET /api/tickets/` - List
- `POST /api/tickets/` - Create
- `GET /api/tickets/1/` - Detail
- `PUT /api/tickets/1/` - Update
- `DELETE /api/tickets/1/` - Delete

**Alternative Considered**: Function-based views - rejected because they require more code and manual routing.

#### Endpoint Naming Conventions
**Decision**: Used plural resource names (`/tickets/` not `/ticket/`).

**Why**:
- **REST convention**: Collections are plural (tickets), items are singular by ID (/tickets/1/)
- **Intuitive**: Reading as "collection of tickets" vs "ticket number 1"
- **Consistency**: Matches most public APIs (GitHub, Stripe, Twitter)
- **DRF default**: Framework encourages this pattern

#### Dual Status Update Strategy
**Decision**: Implemented BOTH generic PATCH and dedicated status endpoints.

**Why**:
```python
# Generic approach - flexible but verbose
PATCH /api/tickets/1/
{"status": "closed"}

# Dedicated approach - semantic and clear
PATCH /api/tickets/1/close/
# No body needed
```

**Benefits**:
- **Semantic clarity**: `/close/` is self-documenting
- **Less error-prone**: No risk of typos ("closd", "Close", etc.)
- **Better validation**: Can add business logic (e.g., "can't close if unassigned")
- **API evolution**: Can add parameters later (e.g., close with reason)
- **Flexibility retained**: Generic PATCH still available for batch updates

**Real-world example**: GitHub uses similar patterns (`/issues/1/close`, `/issues/1/reopen`)

### 3. Model Design

#### Field Choices
**Decision**: CharField for title, TextField for description, Choice field for status.

**Why**:

**Title as CharField(max_length=200)**:
- Database optimization: VARCHAR is faster than TEXT for short strings
- Indexing: Can efficiently index for searches
- Validation: Enforces reasonable length limits
- UI/UX: Prevents 10,000 character titles breaking layouts

**Description as TextField**:
- Flexibility: No artificial limit on detail
- Use case: Bug descriptions may include stack traces, steps to reproduce
- Storage: Modern databases handle TEXT efficiently

**Status as Choice Field**:
- **Data integrity**: Only valid values allowed at database level
- **Performance**: Can index on status for fast filtering
- **No typos**: "open" vs "Open" vs "OPEN" all prevented
- **UI benefits**: Django admin auto-generates dropdown
- **Future-proof**: Easy to add new statuses (pending, in_progress, resolved)

**Alternative Considered**: Boolean `is_closed` - rejected because it's not extensible (what about "pending", "in_progress"?).

#### Timestamps (created_at, updated_at)
**Decision**: Auto-managed timestamp fields.

**Why**:
- **Audit trail**: Know when tickets were created/modified
- **Sorting**: Default to showing newest tickets first
- **Analytics**: Calculate average resolution time
- **Debugging**: "When did this ticket get closed?"
- **No manual management**: Django handles automatically

#### Unique Constraint on Title
**Decision**: Enforce unique titles across all tickets.

**Why**:
- **Prevents duplicates**: Users won't create "Login not working" 10 times
- **Better UX**: Forces users to check existing tickets
- **Cleaner data**: Easier to search and reference

**Trade-off**: Might be too strict for some use cases (disabled if titles like "Follow-up" are common).

### 4. Serializer Strategy

#### Multiple Serializers
**Decision**: Different serializers for list vs detail views.

**Why**:

```python
# List view - lightweight
{
  "id": 1,
  "title": "Bug in login",
  "status": "open"
  # No description - saves bandwidth
}

# Detail view - complete
{
  "id": 1,
  "title": "Bug in login",
  "description": "Full 500 word description...",
  "status": "open"
}
```

**Benefits**:
- **Performance**: Listing 100 tickets doesn't load 100 descriptions
- **Bandwidth**: Mobile users appreciate smaller payloads
- **Speed**: Faster JSON parsing on client
- **UX**: List views load instantly, details load on demand

**Real-world impact**: For 1000 tickets with 500 char descriptions = 500KB saved per request.

#### Validation Strategy
**Decision**: Multi-layer validation (database, model, serializer).

**Why**:

**Layer 1 - Database Constraints**:
```python
title = models.CharField(max_length=200, unique=True)
```
- Last line of defense
- Prevents bad data even from Django shell or migrations
- Database-level integrity

**Layer 2 - Model Validators**:
```python
validators=[MinLengthValidator(3)]
```
- Reusable across all interfaces (API, admin, forms)
- Consistent validation logic

**Layer 3 - Serializer Validation**:
```python
def validate_title(self, value):
    if len(value.strip()) < 3:
        raise ValidationError("Title too short")
```
- API-specific rules
- Custom error messages for better DX
- Can access request context (e.g., current user)

**Defense in depth**: Even if one layer fails, others catch invalid data.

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

### 12. Technology Choices

#### Django REST Framework over Flask/FastAPI
**Decision**: Built with Django REST Framework.

**Why**:

**DRF Advantages**:
- **Batteries included**: Admin, ORM, migrations, auth all built-in
- **ViewSets**: Less boilerplate than Flask routes
- **Serializers**: Data validation + transformation in one
- **Browsable API**: Auto-generated API documentation
- **Ecosystem**: Thousands of packages, proven at scale

**vs Flask**:
- Flask requires more setup (SQLAlchemy, Marshmallow, Flask-RESTful)
- More code for same functionality
- Less convention, more decisions

**vs FastAPI**:
- FastAPI excellent for microservices, but heavier learning curve
- Async not needed for this use case
- DRF has more mature ecosystem

**Decision Factors**:
- **Time to market**: DRF fastest path to production API
- **Maintainability**: Clear conventions, easy onboarding
- **Requirements fit**: CRUD API is DRF's sweet spot

#### SQLite for Development, PostgreSQL for Production
**Decision**: SQLite in development, documented PostgreSQL migration.

**Why SQLite in Dev**:
- **Zero configuration**: No database server to install
- **Portable**: db.sqlite3 file can be committed (for demos)
- **Fast setup**: `migrate` and you're running

**Why PostgreSQL in Production** (documented in README):
- **Concurrency**: Handles multiple concurrent writes
- **JSON fields**: Better JSON support for future features
- **Full-text search**: Superior search capabilities
- **Scalability**: Proven at massive scale
- **ACID guarantees**: Stronger consistency

**Migration path**:
```python
# Change 5 lines in settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        # ... connection settings
    }
}
```

#### JSON API over GraphQL
**Decision**: REST API with JSON, not GraphQL.

**Why**:
- **Simplicity**: CRUD operations are REST's strength
- **Caching**: HTTP caching works out of the box
- **Tooling**: curl, Postman, browser all work
- **Learning curve**: Most developers know REST

**When to use GraphQL** (documented):
- Complex nested relationships
- Mobile apps needing flexible queries
- Need to minimize requests

**For this use case**: REST is simpler and sufficient.

### 13. Code Quality & Maintainability

#### Type Hints (Future Enhancement)
**Decision**: No type hints in initial version, but structure supports them.

**Why**:
- **Scope**: Not required for assessment
- **Easy addition**: Can add later without refactoring
- **Python version**: Type hints optional in Python 3.10

**Production addition**:
```python
from typing import List, Optional

def notify_ticket_created(self, ticket: Ticket) -> None:
    ...

def get_queryset(self) -> QuerySet[Ticket]:
    ...
```

#### Docstrings & Comments
**Decision**: Extensive docstrings explaining "why", not just "what".

**Why**:
```python
# Bad comment - obvious
# This creates a ticket
ticket = Ticket.objects.create(...)

# Good docstring - explains reasoning
"""
Create ticket and send notification.

Design decision: Notification is sent after successful save
to ensure data integrity. If save fails, we don't want to
notify about a ticket that doesn't exist.
"""
```

**Benefits**:
- **Onboarding**: New developers understand design rationale
- **Review**: Reviewers see thought process
- **Maintenance**: Future developers know why code exists

#### Import Organization
**Decision**: Grouped imports (stdlib, third-party, local).

**Why**:
```python
# Standard library
from datetime import datetime

# Third-party
from rest_framework import viewsets

# Local
from .models import Ticket
```

**Benefits**:
- **PEP 8 compliance**: Python standard
- **Readability**: Know where each import comes from
- **Dependency tracking**: Easily see external dependencies

### 14. Trade-offs & Compromises

#### Acknowledged Trade-offs

**1. Unique Title Constraint**
- ✅ **Pro**: Prevents duplicates
- ❌ **Con**: Might be too strict (can't have two "Follow-up" tickets)
- **Solution**: Could add `unique_together = ('title', 'created_by')` if we add users

**2. No Soft Deletes**
- ✅ **Pro**: Simpler code, true deletion
- ❌ **Con**: Can't recover accidentally deleted tickets
- **Solution**: Add `deleted_at` field in production for audit trail

**3. Synchronous Notifications**
- ✅ **Pro**: Simple, reliable, instant feedback
- ❌ **Con**: Blocks request if notification takes time
- **Solution**: Move to Celery for async in production

**4. No Rate Limiting**
- ✅ **Pro**: Easier testing, no configuration
- ❌ **Con**: Vulnerable to API abuse
- **Solution**: Add django-ratelimit in production

**5. No API Versioning**
- ✅ **Pro**: Simpler URLs
- ❌ **Con**: Breaking changes affect all clients
- **Solution**: Use `/api/v1/tickets/` when stability needed

**6. No File Attachments**
- ✅ **Pro**: Simpler model, no storage configuration
- ❌ **Con**: Users can't attach screenshots
- **Solution**: Add in v2 with FileField and cloud storage

#### Intentional Decisions vs Shortcuts

**Not Shortcuts** (Deliberate choices):
- Logging for notifications ✅
- SQLite for development ✅
- No authentication for demo ✅
- Single app structure ✅

**Would Change for Production**:
- Add authentication & authorization
- Switch to PostgreSQL
- Add async task queue (Celery)
- Implement rate limiting
- Add API versioning
- Soft deletes with audit log

### 15. Extensibility & Future Features

#### How to Add Common Features

**Adding Comments**:
```python
class Comment(models.Model):
    ticket = models.ForeignKey(Ticket, related_name='comments')
    text = models.TextField()
    created_by = models.ForeignKey(User)
    created_at = models.DateTimeField(auto_now_add=True)

# API: GET /api/tickets/1/comments/
```

**Adding Priority**:
```python
class Ticket(models.Model):
    PRIORITY_CHOICES = [('low', 'Low'), ('high', 'High')]
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='low')

# Filter: GET /api/tickets/?priority=high
```

**Adding Assignments**:
```python
class Ticket(models.Model):
    assigned_to = models.ForeignKey(User, null=True, blank=True)

# Custom action: PATCH /api/tickets/1/assign/
```

**Adding File Attachments**:
```python
class Attachment(models.Model):
    ticket = models.ForeignKey(Ticket, related_name='attachments')
    file = models.FileField(upload_to='ticket_attachments/')
    uploaded_by = models.ForeignKey(User)
```

**Architecture supports** these additions with minimal refactoring.

## 🤔 Design Philosophy Summary

### Core Principles Applied

1. **YAGNI (You Aren't Gonna Need It)**
   - Didn't build user authentication (not required)
   - Didn't add complex workflows (not needed yet)
   - Can add features when actually needed

2. **KISS (Keep It Simple, Stupid)**
   - Logging over complex notification infrastructure
   - SQLite over database server setup
   - REST over GraphQL for simple CRUD

3. **DRY (Don't Repeat Yourself)**
   - Reusable serializers
   - ViewSet handles all CRUD with minimal code
   - Notification service used across all operations

4. **Separation of Concerns**
   - Models: Data structure
   - Serializers: Validation & transformation
   - Views: HTTP handling
   - Notifications: Event communication

5. **Fail Fast with Clear Errors**
   - Validation at multiple layers
   - Descriptive error messages
   - Prevent bad data from entering system

6. **Production-Ready Foundation**
   - Every shortcut documented with production solution
   - Architecture supports scaling
   - Tests ensure reliability

### The "Why" Behind Every Choice

**Every decision balances**:
- ✅ Simplicity vs Features
- ✅ Performance vs Development Speed  
- ✅ Flexibility vs Constraints
- ✅ Current Needs vs Future Growth

**Goal**: Build something that works today but can grow tomorrow, without over-engineering for problems we don't have yet.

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
For questions or issues, please open an issue on GitHub.
