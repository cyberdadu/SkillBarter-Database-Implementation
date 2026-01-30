from django import forms
from .models import Listing, Service, ServiceSkill
from skills.models import Skill


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['service_title', 'service_description', 'service_type']
        widgets = {
            'service_title': forms.TextInput(attrs={
                'placeholder': 'e.g., Python Programming Lessons',
                'class': 'form-control'
            }),
            'service_description': forms.Textarea(attrs={
                'placeholder': 'Describe your service in detail...',
                'rows': 4,
                'class': 'form-control'
            }),
            'service_type': forms.Select(attrs={'class': 'form-control'}),
        }


class ServiceSkillForm(forms.ModelForm):
    class Meta:
        model = ServiceSkill
        fields = ['skill', 'proficiency_level']
        widgets = {
            'skill': forms.Select(attrs={'class': 'form-control'}),
            'proficiency_level': forms.Select(attrs={'class': 'form-control'}),
        }


class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ['title', 'description', 'offered_service', 'desired_service', 'status']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'e.g., Python Programming Tutor Needed',
                'class': 'form-control'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Describe what you\'re offering, your experience level, availability, etc.',
                'rows': 5,
                'class': 'form-control'
            }),
            'offered_service': forms.Select(attrs={'class': 'form-control'}),
            'desired_service': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
