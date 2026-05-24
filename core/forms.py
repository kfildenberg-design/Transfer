from django import forms
from .models import BookingRequest


class BookingForm(forms.ModelForm):
    date = forms.DateField(
        required=True,
        widget=forms.DateInput(attrs={'type': 'date', 'required': True})
    )
    time = forms.TimeField(
        required=True,
        widget=forms.TimeInput(attrs={'type': 'time', 'required': True})
    )

    class Meta:
        model = BookingRequest
        fields = ['name', 'phone', 'email', 'route', 'date', 'time', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'required': True, 'placeholder': 'Ваше имя'}),
            'phone': forms.TextInput(attrs={'required': True, 'placeholder': '+41 79 000 00 00'}),
            'email': forms.EmailInput(attrs={'placeholder': 'you@example.com'}),
            'route': forms.TextInput(attrs={'required': True, 'placeholder': 'Откуда → Куда'}),
            'date': forms.DateInput(attrs={'type': 'date', 'required': True}),
            'time': forms.TimeInput(attrs={'type': 'time', 'required': True}),
            'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Дополнительная информация (по желанию)'}),
        }
