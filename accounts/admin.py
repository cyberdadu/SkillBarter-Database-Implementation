from django.contrib import admin
from .models import UserProfile, UserCredentials, UserPrivacySettings


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'full_name', 'role', 'location', 'rating', 'date_of_creation']
    list_filter = ['role', 'date_of_creation']
    search_fields = ['user__username', 'full_name', 'location']
    ordering = ['-date_of_creation']


@admin.register(UserCredentials)
class UserCredentialsAdmin(admin.ModelAdmin):
    list_display = ['user', 'google_oauth', 'apple_id', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username']


@admin.register(UserPrivacySettings)
class UserPrivacySettingsAdmin(admin.ModelAdmin):
    list_display = ['user', 'is_profile_visible', 'show_email', 'show_phone']
    list_filter = ['is_profile_visible', 'show_email', 'show_phone']
    search_fields = ['user__username']
