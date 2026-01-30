from rest_framework import serializers
from .models import BarterRequest, Exchange, Message, Review


class BarterRequestSerializer(serializers.ModelSerializer):
    requester_name = serializers.CharField(source='requester_user.username', read_only=True)
    receiver_name = serializers.CharField(source='receiver_user.username', read_only=True)

    class Meta:
        model = BarterRequest
        fields = [
            'id', 'offered_service', 'requested_service', 
            'requester_user', 'requester_name', 'receiver_user', 'receiver_name',
            'request_status', 'request_date', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'request_date']


class ExchangeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exchange
        fields = [
            'id', 'barter_request', 'exchange_date', 'start_date', 
            'completion_date', 'status', 'creation_date', 'update_date'
        ]
        read_only_fields = ['creation_date', 'update_date']


class MessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.CharField(source='sender.username', read_only=True)
    receiver_name = serializers.CharField(source='receiver.username', read_only=True)

    class Meta:
        model = Message
        fields = [
            'id', 'sender', 'sender_name', 'receiver', 'receiver_name',
            'message_content', 'is_read', 'created_at'
        ]
        read_only_fields = ['created_at']


class ReviewSerializer(serializers.ModelSerializer):
    reviewer_name = serializers.CharField(source='reviewer.username', read_only=True)
    reviewee_name = serializers.CharField(source='reviewee.username', read_only=True)

    class Meta:
        model = Review
        fields = [
            'id', 'exchange', 'reviewer', 'reviewer_name', 
            'reviewee', 'reviewee_name', 'star_rating', 
            'review_text_content', 'created_at'
        ]
        read_only_fields = ['created_at']


# Backward compatibility alias
BarterTransactionSerializer = BarterRequestSerializer
