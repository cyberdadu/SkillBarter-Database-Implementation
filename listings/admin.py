from django.contrib import admin
from .models import Service, ServiceSkill, Listing


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['id', 'service_title', 'owner', 'service_type', 'created_at']
    list_filter = ['service_type', 'created_at']
    search_fields = ['service_title', 'service_description', 'owner__username']
    ordering = ['-created_at']


@admin.register(ServiceSkill)
class ServiceSkillAdmin(admin.ModelAdmin):
    list_display = ['id', 'service', 'skill', 'proficiency_level']
    list_filter = ['skill', 'proficiency_level']


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'creator', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['title', 'description', 'creator__username']
    ordering = ['-created_at']
