from rest_framework import serializers
from .models import Skill, SkillCategory, SkillLevel, SkillProficiency, UserSkills


class SkillCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillCategory
        fields = ['id', 'category_name', 'description']


class SkillLevelSerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillLevel
        fields = ['id', 'level_name', 'description']


class SkillSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.category_name', read_only=True)
    
    class Meta:
        model = Skill
        fields = ['id', 'skill_name', 'description', 'category', 'category_name']


class SkillProficiencySerializer(serializers.ModelSerializer):
    skill_name = serializers.CharField(source='skill.skill_name', read_only=True)
    level_name = serializers.CharField(source='level.level_name', read_only=True)
    
    class Meta:
        model = SkillProficiency
        fields = ['id', 'skill', 'skill_name', 'level', 'level_name']


class UserSkillsSerializer(serializers.ModelSerializer):
    skill_name = serializers.CharField(source='skill.skill_name', read_only=True)
    level_name = serializers.CharField(source='proficiency_level.level_name', read_only=True)
    
    class Meta:
        model = UserSkills
        fields = ['id', 'user', 'skill', 'skill_name', 'proficiency_level', 'level_name', 'created_at']
        read_only_fields = ['created_at']
