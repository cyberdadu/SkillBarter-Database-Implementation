# SkillBarter - System Implementation

This repository contains a Django 5 + DRF backend wired to MySQL for the SkillBarter project.

## Prerequisites
- Python 3.10+
- MySQL server running locally

## Setup Instructions

### 1. Configure Environment Variables
Copy `.env.example` to `.env` and update with your MySQL credentials:
```bash
cp .env.example .env
```

Edit `.env` and set your MySQL password:
```
DB_PASSWORD=your_mysql_root_password
```

**Important:** If your MySQL root user doesn't have a password, you should set one or create a dedicated database user.

### 2. Create MySQL Database
```sql
CREATE DATABASE skillbarter CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 3. Install Dependencies
```bash
python -m pip install -U pip
python -m pip install -r requirements.txt
```

### 3. Install Dependencies
```bash
python -m pip install -U pip
python -m pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (for admin panel)
```bash
python manage.py createsuperuser
```

### 6. Run Development Server
```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

The server will start at `http://127.0.0.1:8000/`

## API Endpoints
- **Profiles:** `GET/POST /api/profiles/`
- **Skills:** `GET/POST /api/skills/`
- **Listings:** `GET/POST /api/listings/`
- **Transactions:** `GET/POST /api/transactions/`
- **Admin Panel:** `http://127.0.0.1:8000/admin/`

## Troubleshooting

### MySQL Authentication Error
If you see "Access denied for user 'root'@'localhost'", ensure:
1. Your `.env` file has the correct `DB_PASSWORD`
2. MySQL server is running
3. The database `skillbarter` exists

### Static Files Warning
The `static/` and `templates/` directories are now created automatically during setup.
# SkillBarter-Database-Implementation
