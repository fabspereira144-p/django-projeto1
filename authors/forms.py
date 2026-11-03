from django import forms
from django.contrib.auth.models import User


class RegisterForm(forms.ModelForm):
    class Meta:
        model = User
        fields = (
            "first_name",
            "last_name",
            "username",
            "email",
            "password",
        )
        labels = { 
            "username": "Username",
            "last_name": "Last Name",
            "first_name": "First Name",
            "email": "E-mail",
            "password": "Password"
        },
        help_texts = {
            'email': 'Digite um e-mail válido',
        },
        error_messages = {
            'username': {
                'required': 'Campo obrigatório',
                'max-length': 'Máximo de 150 caracteres',
            }
        },
        widgets = {  # noqa: RUF012
            'password': forms.PasswordInput(attrs={
                'placeholder': 'Digite sua senha',
            }),
            'first_name': forms.TextInput(attrs={
                'placeholder': 'Digite seu primeiro nome',
            })
        }