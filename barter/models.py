from django.db import models
from django.contrib.auth.models import User


class BarterRequest(models.Model):
    """
    BarterRequests table from design
    Fields: BarterRequest_ID (PK), Request_Date, Request_Status,
            Offered_ServiceID (FK), Requested_ServiceID (FK),
            Requester_UserID (FK), Receiver_UserID (FK), Update_at, Created_at
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    ]

    offered_service = models.ForeignKey(
        'listings.Service',
        on_delete=models.CASCADE,
        related_name='offered_barter_requests'
    )
    requested_service = models.ForeignKey(
        'listings.Service',
        on_delete=models.CASCADE,
        related_name='requested_barter_requests'
    )
    requester_user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sent_barter_requests'
    )
    receiver_user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='received_barter_requests'
    )
    request_date = models.DateTimeField(auto_now_add=True)
    request_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Request #{self.id}: {self.requester_user.username} -> {self.receiver_user.username}"

    class Meta:
        db_table = 'barter_requests'
        verbose_name = 'Barter Request'
        verbose_name_plural = 'Barter Requests'
        ordering = ['-created_at']


class Exchange(models.Model):
    """
    Exchange table from design
    Fields: ExchangeID (PK), Exchange_Date, Start_Date, Creation_Date,
            Completion_Date, Update_Date, Barter_RequestID (FK)
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('disputed', 'Disputed'),
    ]

    barter_request = models.OneToOneField(
        BarterRequest,
        on_delete=models.CASCADE,
        related_name='exchange'
    )
    exchange_date = models.DateTimeField(null=True, blank=True)
    start_date = models.DateTimeField(null=True, blank=True)
    completion_date = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    creation_date = models.DateTimeField(auto_now_add=True)
    update_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Exchange #{self.id} for Request #{self.barter_request.id}"

    class Meta:
        db_table = 'exchange'
        verbose_name = 'Exchange'
        verbose_name_plural = 'Exchanges'
        ordering = ['-creation_date']


class ExchangeHistory(models.Model):
    """
    ExchangeHistory table from design
    Fields: HistoryID (PK), Old_status, New_status, Change_reason,
            Status_Date, Exchange_ID (FK), Changed_By_UserID (FK)
    """
    exchange = models.ForeignKey(
        Exchange,
        on_delete=models.CASCADE,
        related_name='history'
    )
    old_status = models.CharField(max_length=50)
    new_status = models.CharField(max_length=50)
    change_reason = models.TextField(blank=True)
    status_date = models.DateTimeField(auto_now_add=True)
    changed_by_user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='exchange_history_changes'
    )

    def __str__(self):
        return f"Exchange #{self.exchange.id}: {self.old_status} -> {self.new_status}"

    class Meta:
        db_table = 'exchange_history'
        verbose_name = 'Exchange History'
        verbose_name_plural = 'Exchange Histories'
        ordering = ['-status_date']


class Message(models.Model):
    """
    Messages table from design
    Fields: message_ID (PK), User1_ID (FK), User2_ID (FK), Message_content
    """
    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sent_messages'
    )
    receiver = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='received_messages'
    )
    message_content = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.sender.username} to {self.receiver.username}"

    class Meta:
        db_table = 'messages'
        verbose_name = 'Message'
        verbose_name_plural = 'Messages'
        ordering = ['-created_at']


class Review(models.Model):
    """
    Reviews table from design
    Fields: Review_ID (PK), ExchangeID (FK, AK1), Reviewer_ID (FK, AK2),
            Reviewee_ID (FK, AK3), Star_Rating, Review_Text_Content
    """
    exchange = models.ForeignKey(
        Exchange,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    reviewer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reviews_given'
    )
    reviewee = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reviews_received'
    )
    star_rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    review_text_content = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.reviewer.username} for {self.reviewee.username} ({self.star_rating}★)"

    class Meta:
        db_table = 'reviews'
        verbose_name = 'Review'
        verbose_name_plural = 'Reviews'
        unique_together = ['exchange', 'reviewer', 'reviewee']
        ordering = ['-created_at']


class EventType(models.Model):
    """
    Event type table from design
    Fields: Event_type (PK)
    """
    event_type = models.CharField(max_length=50, primary_key=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.event_type

    class Meta:
        db_table = 'event_type'
        verbose_name = 'Event Type'
        verbose_name_plural = 'Event Types'


class Event(models.Model):
    """
    Events table from design
    Fields: Event_ID (PK), Event_type(discriminator) (FK), Receiver_ID (FK)
    """
    event_type = models.ForeignKey(
        EventType,
        on_delete=models.CASCADE,
        related_name='events'
    )
    receiver = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='events'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Event {self.event_type} for {self.receiver.username}"

    class Meta:
        db_table = 'events'
        verbose_name = 'Event'
        verbose_name_plural = 'Events'
        ordering = ['-created_at']


class BarterRequestEvent(models.Model):
    """
    BarterRequestEvents junction table from design
    Fields: Event_ID (PK, FK1), BarterRequest_ID (FK)
    """
    event = models.OneToOneField(
        Event,
        on_delete=models.CASCADE,
        primary_key=True,
        related_name='barter_request_event'
    )
    barter_request = models.ForeignKey(
        BarterRequest,
        on_delete=models.CASCADE,
        related_name='events'
    )

    def __str__(self):
        return f"BarterRequest Event #{self.event.id}"

    class Meta:
        db_table = 'barter_request_events'
        verbose_name = 'Barter Request Event'
        verbose_name_plural = 'Barter Request Events'


class ExchangeEvent(models.Model):
    """
    ExchangeEvents junction table from design
    Fields: Event_ID (PK, FK1), Exchange_ID (FK)
    """
    event = models.OneToOneField(
        Event,
        on_delete=models.CASCADE,
        primary_key=True,
        related_name='exchange_event'
    )
    exchange = models.ForeignKey(
        Exchange,
        on_delete=models.CASCADE,
        related_name='events'
    )

    def __str__(self):
        return f"Exchange Event #{self.event.id}"

    class Meta:
        db_table = 'exchange_events'
        verbose_name = 'Exchange Event'
        verbose_name_plural = 'Exchange Events'


class MessageEvent(models.Model):
    """
    MessageEvents junction table from design
    Fields: Event_ID (PK, FK1), message_ID (FK)
    """
    event = models.OneToOneField(
        Event,
        on_delete=models.CASCADE,
        primary_key=True,
        related_name='message_event'
    )
    message = models.ForeignKey(
        Message,
        on_delete=models.CASCADE,
        related_name='events'
    )

    def __str__(self):
        return f"Message Event #{self.event.id}"

    class Meta:
        db_table = 'message_events'
        verbose_name = 'Message Event'
        verbose_name_plural = 'Message Events'


class ReviewEvent(models.Model):
    """
    ReviewEvents junction table from design
    Fields: Event_ID (PK, FK1), Review_ID (FK)
    """
    event = models.OneToOneField(
        Event,
        on_delete=models.CASCADE,
        primary_key=True,
        related_name='review_event'
    )
    review = models.ForeignKey(
        Review,
        on_delete=models.CASCADE,
        related_name='events'
    )

    def __str__(self):
        return f"Review Event #{self.event.id}"

    class Meta:
        db_table = 'review_events'
        verbose_name = 'Review Event'
        verbose_name_plural = 'Review Events'


class Notification(models.Model):
    """
    Notifications table from design
    Fields: Notification_ID (PK), Receiver_ID (FK), Event_ID (FK),
            Priority, Delivery_status, Is_seen_status, Created_at
    """
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]

    DELIVERY_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('delivered', 'Delivered'),
        ('failed', 'Failed'),
    ]

    receiver = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    delivery_status = models.CharField(max_length=20, choices=DELIVERY_STATUS_CHOICES, default='pending')
    is_seen_status = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.receiver.username}"

    class Meta:
        db_table = 'notifications'
        verbose_name = 'Notification'
        verbose_name_plural = 'Notifications'
        ordering = ['-created_at']


class NotificationPreference(models.Model):
    """
    Notification Preference table from design
    Fields: User_ID (PK, FK1), Event_type (PK, FK2), Mute_status
    """
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notification_preferences'
    )
    event_type = models.ForeignKey(
        EventType,
        on_delete=models.CASCADE,
        related_name='user_preferences'
    )
    mute_status = models.BooleanField(default=False)

    def __str__(self):
        status = "Muted" if self.mute_status else "Enabled"
        return f"{self.user.username} - {self.event_type} ({status})"

    class Meta:
        db_table = 'notification_preference'
        verbose_name = 'Notification Preference'
        verbose_name_plural = 'Notification Preferences'
        unique_together = ['user', 'event_type']


class AuditLog(models.Model):
    """
    auditlog table from design
    Fields: Action_ID (PK), User_ID (FK), Action, IP_Address, Device_ID, Created_at
    """
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='audit_logs'
    )
    action = models.CharField(max_length=200)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    device_id = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.action} by {self.user.username if self.user else 'Unknown'}"

    class Meta:
        db_table = 'audit_log'
        verbose_name = 'Audit Log'
        verbose_name_plural = 'Audit Logs'
        ordering = ['-created_at']


# Backward compatibility alias
BarterTransaction = BarterRequest
