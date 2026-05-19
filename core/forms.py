from django import forms
from .models import BookingRequest


class BookingForm(forms.ModelForm):
    class Meta:
        model = BookingRequest
        fields = ['name', 'phone', 'email', 'route', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'required': True, 'placeholder': 'Ваше имя'}),
            'phone': forms.TextInput(attrs={'required': True, 'placeholder': '+41 79 000 00 00'}),
            'email': forms.EmailInput(attrs={'placeholder': 'you@example.com'}),
            'route': forms.TextInput(attrs={'required': True, 'placeholder': 'Откуда → Куда'}),
            'message': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Дополнительная информация (по желанию)'}),
        }
