from rest_framework import serializers
from .models import UserProfile


class ProfileSerializer(serializers.ModelSerializer):
    user_username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = UserProfile
        fields = ['user', 'user_username', 'full_name', 'bio', 'location', 'rating', 'role', 'date_of_creation']
        read_only_fields = ['date_of_creation']
