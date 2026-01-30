from django.db import models
from django.contrib.auth.models import User


class Service(models.Model):
    """
    Services table from design
    Fields: Service_ID (PK), Service_Title, Service_description, Service_Type, Owner_ID (FK)
    """
    SERVICE_TYPE_CHOICES = [
        ('offered', 'Offered'),
        ('requested', 'Requested'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='services')
    service_title = models.CharField(max_length=200)
    service_description = models.TextField()
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPE_CHOICES, default='offered')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.service_title} by {self.owner.username}"

    class Meta:
        db_table = 'services'
        verbose_name = 'Service'
        verbose_name_plural = 'Services'
        ordering = ['-created_at']


class ServiceSkill(models.Model):
    """
    SERVICESKILL table from design (junction table)
    Fields: ServiceID (PK, FK1), SkillID (PK, FK2), ProficiencyLevel
    Links services to required skills with proficiency level
    """
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='service_skills')
    skill = models.ForeignKey('skills.Skill', on_delete=models.CASCADE, related_name='service_skills')
    proficiency_level = models.ForeignKey(
        'skills.SkillLevel',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='service_skill_levels'
    )

    def __str__(self):
        return f"{self.service.service_title} - {self.skill.skill_name}"

    class Meta:
        db_table = 'service_skill'
        verbose_name = 'Service Skill'
        verbose_name_plural = 'Service Skills'
        unique_together = ['service', 'skill']


class Listing(models.Model):
    """
    Listing model - represents a barter listing
    """
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('closed', 'Closed'),
    ]

    creator = models.ForeignKey(User, on_delete=models.CASCADE, related_name='listings')
    title = models.CharField(max_length=200)
    description = models.TextField()
    offered_service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='offered_in_listings',
        null=True,
        blank=True
    )
    desired_service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='desired_in_listings',
        null=True,
        blank=True
    )
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='draft')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} ({self.creator.username})"

    class Meta:
        db_table = 'listings'
        verbose_name = 'Listing'
        verbose_name_plural = 'Listings'
        ordering = ['-created_at']
