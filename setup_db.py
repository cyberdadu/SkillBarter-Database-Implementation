"""
Setup script to create the MySQL database for SkillBarter
Run this before running migrations
"""
import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

# Database connection parameters
DB_HOST = os.getenv('DB_HOST', '127.0.0.1')
DB_PORT = int(os.getenv('DB_PORT', '3306'))
DB_USER = os.getenv('DB_USER', 'root')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')
DB_NAME = os.getenv('DB_NAME', 'skillbarter')

print(f"Connecting to MySQL at {DB_HOST}:{DB_PORT} as {DB_USER}...")

try:
    # Connect to MySQL server (without specifying database)
    connection = pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        charset='utf8mb4'
    )
    
    with connection.cursor() as cursor:
        # Create database if it doesn't exist
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print(f"✓ Database '{DB_NAME}' created successfully (or already exists)")
        
        # Show all databases
        cursor.execute("SHOW DATABASES LIKE %s", (DB_NAME,))
        result = cursor.fetchone()
        if result:
            print(f"✓ Confirmed: Database '{DB_NAME}' exists")
        
    connection.close()
    print("\n✓ Database setup complete!")
    print("\nNext steps:")
    print("  1. python manage.py makemigrations")
    print("  2. python manage.py migrate")
    print("  3. python manage.py createsuperuser")
    print("  4. python manage.py runserver")
    
except pymysql.err.OperationalError as e:
    print(f"\n✗ Error: {e}")
    print("\nPlease check:")
    print("  - MySQL server is running")
    print("  - Username and password in .env are correct")
    print(f"  - User '{DB_USER}' has permission to create databases")
except Exception as e:
    print(f"\n✗ Unexpected error: {e}")
