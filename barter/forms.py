from django import forms
from .models import BarterRequest, Exchange, Message, Review


class BarterRequestForm(forms.ModelForm):
    class Meta:
        model = BarterRequest
        fields = ['offered_service', 'requested_service']
        widgets = {
            'offered_service': forms.Select(attrs={'class': 'form-control'}),
            'requested_service': forms.Select(attrs={'class': 'form-control'}),
        }


class ExchangeForm(forms.ModelForm):
    class Meta:
        model = Exchange
        fields = ['status']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
        }


class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['message_content']
        widgets = {
            'message_content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Type your message...',
                'rows': 3
            }),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['star_rating', 'review_text_content']
        widgets = {
            'star_rating': forms.Select(
                choices=[(i, f'{i} Stars') for i in range(1, 6)],
                attrs={'class': 'form-control'}
            ),
            'review_text_content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Share your experience...',
                'rows': 4
            }),
        }


# Backward compatibility alias
BarterTransactionForm = BarterRequestForm
