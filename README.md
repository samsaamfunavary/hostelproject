# Hostel Management System

A comprehensive FastAPI-based hostel management system with user authentication, room booking, and administrative features.

## Features

- **User Management**: User registration, authentication, and profile management
- **Hostel Management**: Create and manage hostels with room details
- **Room Booking**: Book rooms with check-in/check-out dates
- **Authentication**: JWT-based authentication with role-based access control
- **API Documentation**: Auto-generated OpenAPI/Swagger documentation

## Project Structure

```
hostelproject/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── api/                    # API routes
│   │   ├── __init__.py
│   │   ├── deps.py            # Dependencies (auth, database)
│   │   └── api_v1/
│   │       ├── __init__.py
│   │       ├── api.py         # Main API router
│   │       └── endpoints/     # API endpoints
│   │           ├── __init__.py
│   │           ├── auth.py    # Authentication endpoints
│   │           ├── users.py   # User management endpoints
│   │           └── hostels.py # Hostel and room endpoints
│   ├── core/                   # Core functionality
│   │   ├── __init__.py
│   │   ├── config.py          # Configuration settings
│   │   └── security.py        # Security utilities
│   ├── crud/                   # Database operations
│   │   ├── __init__.py
│   │   ├── base.py            # Base CRUD operations
│   │   ├── user.py            # User CRUD operations
│   │   └── hostel.py          # Hostel/room CRUD operations
│   ├── db/                     # Database configuration
│   │   ├── __init__.py
│   │   └── database.py        # Database connection
│   ├── models/                 # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── user.py            # User model
│   │   └── hostel.py          # Hostel and room models
│   ├── schemas/                # Pydantic schemas
│   │   ├── __init__.py
│   │   ├── user.py            # User schemas
│   │   └── hostel.py          # Hostel schemas
│   └── utils/                  # Utility functions
│       ├── __init__.py
│       └── email.py           # Email utilities
├── requirements.txt            # Python dependencies
├── .env                       # Environment variables
├── .gitignore                 # Git ignore file
└── README.md                  # Project documentation
```

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd hostelproject
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

## API Documentation

Once the application is running, you can access:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## API Endpoints

### Authentication
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/register` - User registration

### Users
- `GET /api/v1/users/me` - Get current user
- `PUT /api/v1/users/me` - Update current user
- `GET /api/v1/users/` - List all users (admin only)
- `GET /api/v1/users/{user_id}` - Get user by ID

### Hostels
- `GET /api/v1/hostels/` - List all hostels
- `POST /api/v1/hostels/` - Create hostel (admin only)
- `GET /api/v1/hostels/{hostel_id}` - Get hostel by ID
- `PUT /api/v1/hostels/{hostel_id}` - Update hostel (admin only)
- `DELETE /api/v1/hostels/{hostel_id}` - Delete hostel (admin only)

### Rooms
- `GET /api/v1/hostels/{hostel_id}/rooms` - List rooms in hostel
- `POST /api/v1/hostels/{hostel_id}/rooms` - Create room (admin only)

## Database Models

### User
- id, email, username, full_name, hashed_password
- is_active, is_superuser, created_at, updated_at

### Hostel
- id, name, address, description
- total_rooms, available_rooms, is_active
- created_at, updated_at

### Room
- id, room_number, room_type, capacity, price
- is_available, hostel_id, created_at, updated_at

### Booking
- id, user_id, room_id, check_in_date, check_out_date
- total_amount, status, created_at, updated_at

## Development

### Adding New Features

1. **Models**: Add new SQLAlchemy models in `app/models/`
2. **Schemas**: Add Pydantic schemas in `app/schemas/`
3. **CRUD**: Add database operations in `app/crud/`
4. **Endpoints**: Add API endpoints in `app/api/api_v1/endpoints/`
5. **Router**: Register new endpoints in `app/api/api_v1/api.py`

### Database Migrations

The project uses SQLAlchemy with Alembic for database migrations:

```bash
# Initialize Alembic (if not already done)
alembic init alembic

# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.
