# SkillBarter - System Implementation Documentation

## Project Overview
SkillBarter is a skill exchange platform built with Django 5.0 and MySQL, implementing a complete RESTful API for managing user profiles, skills, listings, and barter transactions.

## Technology Stack
- **Backend Framework:** Django 5.0.2
- **API Framework:** Django REST Framework 3.14.0
- **Database:** MySQL (via PyMySQL 1.1.1)
- **Environment Management:** python-dotenv 1.0.0
- **Authentication:** Django built-in + Session authentication (JWT-ready)

## System Architecture

### Database Schema
The system implements 4 core models with proper relationships:

1. **Profile** (accounts app)
   - OneToOne with Django User
   - Fields: display_name, bio, location, rating
   - ManyToMany relationship with Skills

2. **Skill** (skills app)
   - Fields: name (unique), category, description
   - Used by Profiles and Listings

3. **Listing** (listings app)
   - ForeignKey to Profile (creator)
   - ForeignKey to Skill (offered_skill)
   - ForeignKey to Skill (desired_skill)
   - Status choices: draft, active, closed

4. **BarterTransaction** (barter app)
   - ForeignKey to Listing
   - ForeignKey to Profile (requester)
   - ForeignKey to Profile (accepter, nullable)
   - Status lifecycle: requested → accepted → ongoing → completed/cancelled

### API Endpoints

#### Base URL: `http://127.0.0.1:8000/api/`

| Endpoint | Methods | Description |
|----------|---------|-------------|
| `/api/profiles/` | GET, POST | List all profiles or create new |
| `/api/profiles/{id}/` | GET, PUT, PATCH, DELETE | Retrieve, update, or delete profile |
| `/api/skills/` | GET, POST | List all skills or create new |
| `/api/skills/{id}/` | GET, PUT, PATCH, DELETE | Retrieve, update, or delete skill |
| `/api/listings/` | GET, POST | List all listings or create new |
| `/api/listings/{id}/` | GET, PUT, PATCH, DELETE | Retrieve, update, or delete listing |
| `/api/transactions/` | GET, POST | List all transactions or create new |
| `/api/transactions/{id}/` | GET, PUT, PATCH, DELETE | Retrieve, update, or delete transaction |

### Sample API Responses

#### GET /api/profiles/1/
```json
{
  "id": 1,
  "user": 2,
  "user_username": "alice_dev",
  "display_name": "Alice Johnson",
  "bio": "Full-stack developer with 5 years experience. Love teaching Python!",
  "location": "San Francisco, CA",
  "rating": 4.8,
  "skills": [1, 2, 7],
  "created_at": "2026-01-28T02:07:30.123456Z"
}
```

#### GET /api/listings/1/
```json
{
  "id": 1,
  "creator": 1,
  "creator_name": "Alice Johnson",
  "title": "Python Tutoring for Beginners",
  "description": "I can teach you Python programming from scratch...",
  "offered_skill": 1,
  "offered_skill_name": "Python Programming",
  "desired_skill": 3,
  "desired_skill_name": "Graphic Design",
  "status": "active",
  "created_at": "2026-01-28T02:07:30.456789Z",
  "updated_at": "2026-01-28T02:07:30.456789Z"
}
```

## Features Implemented

### Core Features
- ✅ User registration and authentication system
- ✅ Profile management with skill associations
- ✅ Skill catalog with categories
- ✅ Listing creation with offered/desired skills
- ✅ Transaction lifecycle management
- ✅ RESTful API with full CRUD operations
- ✅ Django Admin interface for management
- ✅ Optimized database queries with select_related/prefetch_related

### Additional Features
- ✅ Environment-based configuration (.env support)
- ✅ Seed data script for demo/testing
- ✅ Responsive home page with statistics
- ✅ API testing script
- ✅ Comprehensive error handling
- ✅ Database setup automation

## Setup and Installation

### Prerequisites
- Python 3.10 or higher
- MySQL Server 5.7+ or 8.0+
- Git (optional)

### Installation Steps

1. **Install Dependencies**
   ```bash
   python -m pip install -r requirements.txt
   ```

2. **Configure Environment**
   - Copy `.env.example` to `.env`
   - Update `DB_PASSWORD` with your MySQL root password

3. **Create Database**
   ```bash
   python setup_db.py
   ```

4. **Run Migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create Superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Load Sample Data** (Optional)
   ```bash
   python seed_data.py
   ```

7. **Start Development Server**
   ```bash
   python manage.py runserver
   ```

## Testing

### Manual Testing
1. Access home page: `http://127.0.0.1:8000/`
2. Access admin panel: `http://127.0.0.1:8000/admin/`
3. Test API endpoints: `http://127.0.0.1:8000/api/`

### Automated API Testing
```bash
python test_api.py
```

### Test Accounts
All test accounts use password: `password123`
- **alice_dev** - Python & JavaScript developer
- **bob_designer** - Graphic designer
- **carol_writer** - Content writer
- **david_video** - Video editor
- **emma_analyst** - Data analyst

## Project Structure
```
SkillBarter/
├── accounts/           # User profiles and authentication
│   ├── models.py      # Profile model
│   ├── serializers.py # Profile API serializer
│   ├── views.py       # Profile viewset
│   └── admin.py       # Admin configuration
├── skills/            # Skill management
│   ├── models.py      # Skill model
│   ├── serializers.py
│   ├── views.py
│   └── admin.py
├── listings/          # Listing management
│   ├── models.py      # Listing model
│   ├── serializers.py
│   ├── views.py
│   └── admin.py
├── barter/            # Transaction management
│   ├── models.py      # BarterTransaction model
│   ├── serializers.py
│   ├── views.py
│   └── admin.py
├── skillbarter/       # Project configuration
│   ├── settings.py    # Django settings
│   ├── urls.py        # URL routing
│   └── __init__.py    # PyMySQL setup
├── templates/         # HTML templates
│   └── home.html      # Home page
├── static/            # Static files
├── manage.py          # Django management script
├── setup_db.py        # Database creation script
├── seed_data.py       # Sample data loader
├── test_api.py        # API testing script
├── requirements.txt   # Python dependencies
├── .env               # Environment variables
└── README.md          # Setup instructions
```

## Configuration

### Environment Variables (.env)
```env
DB_NAME=skillbarter
DB_USER=root
DB_PASSWORD=your_password
DB_HOST=127.0.0.1
DB_PORT=3306
SECRET_KEY=django-secret-key
DEBUG=True
```

### Database Configuration
- **Engine:** MySQL
- **Character Set:** utf8mb4
- **Collation:** utf8mb4_unicode_ci
- **Connection:** PyMySQL driver

## Future Enhancements

### Recommended Features
1. **JWT Authentication** - Token-based API auth
2. **CORS Configuration** - For frontend integration
3. **Filtering & Pagination** - Enhanced API queries
4. **Search Functionality** - Search skills and listings
5. **Rating System** - User and transaction ratings
6. **Messaging** - In-app communication
7. **Notifications** - Email/push notifications
8. **File Uploads** - Profile pictures, portfolios
9. **API Documentation** - Swagger/OpenAPI integration
10. **Unit Tests** - Comprehensive test coverage

## Security Considerations
- ✅ Environment variables for sensitive data
- ✅ .gitignore configured for secrets
- ✅ CSRF protection enabled
- ✅ Password validation
- ⚠️ TODO: Add rate limiting
- ⚠️ TODO: Add JWT authentication
- ⚠️ TODO: Configure HTTPS for production

## Performance Optimizations
- ✅ Database query optimization (select_related, prefetch_related)
- ✅ Proper indexing on foreign keys
- ✅ Efficient serializer fields
- ⚠️ TODO: Add caching layer (Redis)
- ⚠️ TODO: Add pagination for list endpoints

## Troubleshooting

### Common Issues

**Issue: MySQL connection error**
- Verify MySQL is running
- Check credentials in `.env`
- Run `python setup_db.py` to create database

**Issue: Migration errors**
- Delete migration files (except `__init__.py`)
- Run `python manage.py makemigrations` again
- Ensure database exists and is accessible

**Issue: Static files not loading**
- Run `python manage.py collectstatic`
- Check `STATIC_ROOT` in settings.py

## Credits
- **Project:** SkillBarter
- **Course:** SE-DBMS Project
- **Institution:** AIU
- **Academic Year:** 2026
- **Framework:** Django 5.0.2
- **Database:** MySQL 8.0

## License
This is an academic project for educational purposes.
