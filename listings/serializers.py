from rest_framework import serializers
from .models import Listing, Service, ServiceSkill


class ServiceSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source='owner.username', read_only=True)
    
    class Meta:
        model = Service
        fields = ['id', 'owner', 'owner_name', 'service_title', 'service_description', 
                  'service_type', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class ServiceSkillSerializer(serializers.ModelSerializer):
    skill_name = serializers.CharField(source='skill.skill_name', read_only=True)
    
    class Meta:
        model = ServiceSkill
        fields = ['id', 'service', 'skill', 'skill_name', 'proficiency_level']


class ListingSerializer(serializers.ModelSerializer):
    creator_name = serializers.CharField(source='creator.username', read_only=True)
    
    class Meta:
        model = Listing
        fields = [
            'id', 'creator', 'creator_name', 'title', 'description',
            'offered_service', 'desired_service', 'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']
