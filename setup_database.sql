-- SkillBarter Database Setup Script
-- Run this in MySQL client, phpMyAdmin, or MySQL Workbench

CREATE DATABASE IF NOT EXISTS skillbarter 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

-- Verify the database was created
SHOW DATABASES LIKE 'skillbarter';

-- Optional: Create a dedicated user (recommended for production)
-- CREATE USER 'skillbarter_user'@'localhost' IDENTIFIED BY 'your_password';
-- GRANT ALL PRIVILEGES ON skillbarter.* TO 'skillbarter_user'@'localhost';
-- FLUSH PRIVILEGES;
