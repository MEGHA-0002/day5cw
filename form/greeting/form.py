from django import forms
from django.core.exceptions import ValidationError
import re

class LoginForm(forms.Form):
    email = forms.EmailField(label='Email', max_length=100)
    password = forms.CharField(label='Password', widget=forms.PasswordInput, min_length=6)

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email.endswith('@gmail.com'):
            raise ValidationError("Gmail addresses are not allowed.")
        return email
