from django.db import models
from django.contrib.auth.models import User


class SkillCategory(models.Model):
    """
    SKILLCATEGORY table from design
    Fields: CategoryID (PK), CategoryName, Description
    """
    category_name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.category_name

    class Meta:
        db_table = 'skill_category'
        verbose_name = 'Skill Category'
        verbose_name_plural = 'Skill Categories'
        ordering = ['category_name']


class Skill(models.Model):
    """
    SKILL table from design
    Fields: SkillID (PK), SkillName, Description, CategoryID (FK)
    """
    skill_name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    category = models.ForeignKey(
        SkillCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='skills'
    )

    def __str__(self):
        return self.skill_name

    class Meta:
        db_table = 'skill'
        verbose_name = 'Skill'
        verbose_name_plural = 'Skills'
        ordering = ['skill_name']


class SkillLevel(models.Model):
    """
    SKILLLEVEL table from design
    Fields: LevelID (PK), LevelName, Description
    """
    level_name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.level_name

    class Meta:
        db_table = 'skill_level'
        verbose_name = 'Skill Level'
        verbose_name_plural = 'Skill Levels'
        ordering = ['id']


class SkillProficiency(models.Model):
    """
    SKILLPROFICIENCY table from design (junction table)
    Fields: SkillID (PK, FK1), LevelID (PK, FK2)
    Defines which levels are applicable to which skills
    """
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='proficiencies')
    level = models.ForeignKey(SkillLevel, on_delete=models.CASCADE, related_name='skill_proficiencies')

    def __str__(self):
        return f"{self.skill.skill_name} - {self.level.level_name}"

    class Meta:
        db_table = 'skill_proficiency'
        verbose_name = 'Skill Proficiency'
        verbose_name_plural = 'Skill Proficiencies'
        unique_together = ['skill', 'level']


class UserSkills(models.Model):
    """
    UserSkills table from design
    Fields: UserID (PK, FK1), SkillID (PK, FK2)
    Links users to their skills
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_skills')
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='user_skills')
    proficiency_level = models.ForeignKey(
        SkillLevel,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='user_skill_levels'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        level = self.proficiency_level.level_name if self.proficiency_level else "No level"
        return f"{self.user.username} - {self.skill.skill_name} ({level})"

    class Meta:
        db_table = 'user_skills'
        verbose_name = 'User Skill'
        verbose_name_plural = 'User Skills'
        unique_together = ['user', 'skill']
