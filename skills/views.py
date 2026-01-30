from django.shortcuts import render
from rest_framework import viewsets
from .models import Skill, SkillCategory, SkillLevel, SkillProficiency, UserSkills
from .serializers import (
    SkillSerializer, SkillCategorySerializer, SkillLevelSerializer, 
    SkillProficiencySerializer, UserSkillsSerializer
)


class SkillViewSet(viewsets.ModelViewSet):
    queryset = Skill.objects.select_related('category').all()
    serializer_class = SkillSerializer


class SkillCategoryViewSet(viewsets.ModelViewSet):
    queryset = SkillCategory.objects.all()
    serializer_class = SkillCategorySerializer


class SkillLevelViewSet(viewsets.ModelViewSet):
    queryset = SkillLevel.objects.all()
    serializer_class = SkillLevelSerializer


class SkillProficiencyViewSet(viewsets.ModelViewSet):
    queryset = SkillProficiency.objects.select_related('skill', 'level').all()
    serializer_class = SkillProficiencySerializer


class UserSkillsViewSet(viewsets.ModelViewSet):
    queryset = UserSkills.objects.select_related('user', 'skill', 'proficiency_level').all()
    serializer_class = UserSkillsSerializer
