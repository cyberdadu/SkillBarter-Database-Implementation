from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """
    Users table from design - extends Django's User model
    Fields: User_ID (PK), Full_name, Email, Role, Date_of_Creation, Location
    """
    ROLE_CHOICES = [
        ('user', 'User'),
        ('admin', 'Admin'),
        ('moderator', 'Moderator'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', primary_key=True)
    full_name = models.CharField(max_length=150, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    date_of_creation = models.DateTimeField(auto_now_add=True)
    location = models.CharField(max_length=200, blank=True)
    bio = models.TextField(blank=True)
    rating = models.FloatField(default=0.0)

    def __str__(self):
        return self.full_name or self.user.username

    class Meta:
        db_table = 'users'
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'


class UserCredentials(models.Model):
    """
    UserCredentials table from design
    Fields: Credentials (PK), User_ID (FK), Password_Hash, Google_OAuth, Apple_ID
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='credentials')
    password_hash = models.CharField(max_length=255, blank=True)
    google_oauth = models.CharField(max_length=255, blank=True, null=True)
    apple_id = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Credentials for {self.user.username}"

    class Meta:
        db_table = 'user_credentials'
        verbose_name = 'User Credentials'
        verbose_name_plural = 'User Credentials'


class UserPrivacySettings(models.Model):
    """
    UserPrivacySettings table from design
    Fields: PrivacySettings (PK), User_ID (FK), is_Profile_Visible, Show_Email, Show_Phone
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='privacy_settings')
    is_profile_visible = models.BooleanField(default=True)
    show_email = models.BooleanField(default=False)
    show_phone = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Privacy Settings for {self.user.username}"

    class Meta:
        db_table = 'user_privacy_settings'
        verbose_name = 'User Privacy Settings'
        verbose_name_plural = 'User Privacy Settings'


# Backward compatibility alias
Profile = UserProfile
