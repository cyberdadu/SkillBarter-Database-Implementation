from django.contrib import admin
from .models import (
    BarterRequest, Exchange, ExchangeHistory, Message, Review,
    EventType, Event, BarterRequestEvent, ExchangeEvent, MessageEvent, ReviewEvent,
    Notification, NotificationPreference, AuditLog
)


@admin.register(BarterRequest)
class BarterRequestAdmin(admin.ModelAdmin):
    list_display = ['id', 'requester_user', 'receiver_user', 'request_status', 'request_date']
    list_filter = ['request_status', 'request_date']
    search_fields = ['requester_user__username', 'receiver_user__username']
    ordering = ['-created_at']


@admin.register(Exchange)
class ExchangeAdmin(admin.ModelAdmin):
    list_display = ['id', 'barter_request', 'status', 'start_date', 'completion_date']
    list_filter = ['status', 'creation_date']
    ordering = ['-creation_date']


@admin.register(ExchangeHistory)
class ExchangeHistoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'exchange', 'old_status', 'new_status', 'changed_by_user', 'status_date']
    list_filter = ['old_status', 'new_status', 'status_date']
    ordering = ['-status_date']


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['id', 'sender', 'receiver', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['sender__username', 'receiver__username', 'message_content']
    ordering = ['-created_at']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['id', 'reviewer', 'reviewee', 'star_rating', 'exchange', 'created_at']
    list_filter = ['star_rating', 'created_at']
    search_fields = ['reviewer__username', 'reviewee__username']
    ordering = ['-created_at']


@admin.register(EventType)
class EventTypeAdmin(admin.ModelAdmin):
    list_display = ['event_type', 'description']
    search_fields = ['event_type']


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['id', 'event_type', 'receiver', 'created_at']
    list_filter = ['event_type', 'created_at']
    search_fields = ['receiver__username']
    ordering = ['-created_at']


@admin.register(BarterRequestEvent)
class BarterRequestEventAdmin(admin.ModelAdmin):
    list_display = ['event', 'barter_request']


@admin.register(ExchangeEvent)
class ExchangeEventAdmin(admin.ModelAdmin):
    list_display = ['event', 'exchange']


@admin.register(MessageEvent)
class MessageEventAdmin(admin.ModelAdmin):
    list_display = ['event', 'message']


@admin.register(ReviewEvent)
class ReviewEventAdmin(admin.ModelAdmin):
    list_display = ['event', 'review']


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['id', 'receiver', 'event', 'priority', 'delivery_status', 'is_seen_status', 'created_at']
    list_filter = ['priority', 'delivery_status', 'is_seen_status', 'created_at']
    search_fields = ['receiver__username']
    ordering = ['-created_at']


@admin.register(NotificationPreference)
class NotificationPreferenceAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'event_type', 'mute_status']
    list_filter = ['event_type', 'mute_status']
    search_fields = ['user__username']


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'action', 'ip_address', 'device_id', 'created_at']
    list_filter = ['action', 'created_at']
    search_fields = ['user__username', 'action', 'ip_address']
    ordering = ['-created_at']
