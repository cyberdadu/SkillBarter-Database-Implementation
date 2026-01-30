from django.contrib import admin
from .models import SkillCategory, Skill, SkillLevel, SkillProficiency, UserSkills


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'category_name', 'description']
    search_fields = ['category_name']
    ordering = ['category_name']


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['id', 'skill_name', 'category', 'description']
    list_filter = ['category']
    search_fields = ['skill_name', 'description']
    ordering = ['skill_name']


@admin.register(SkillLevel)
class SkillLevelAdmin(admin.ModelAdmin):
    list_display = ['id', 'level_name', 'description']
    ordering = ['id']


@admin.register(SkillProficiency)
class SkillProficiencyAdmin(admin.ModelAdmin):
    list_display = ['id', 'skill', 'level']
    list_filter = ['skill', 'level']


@admin.register(UserSkills)
class UserSkillsAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'skill', 'proficiency_level', 'created_at']
    list_filter = ['skill', 'proficiency_level']
    search_fields = ['user__username', 'skill__skill_name']
