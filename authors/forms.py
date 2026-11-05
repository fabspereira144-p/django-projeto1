import re

from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


def add_attr(field, attr_name, attr_new_val):
    existing_attr = field.widget.attrs.get(attr_name, '')
    field.widget.attrs[attr_name] = f'{existing_attr} {attr_new_val}'.strip()

def add_placeholder(field, placeholder_val):
    add_attr(field, 'placeholder', placeholder_val)

def strong_password(password):
    regex = re.compile(r'^(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])(?=.*[!@#$%^&*()_+{}":;\',.<>/?]).{8,}$')

    if not regex.match(password):
        raise ValidationError((
            'A senha deve conter pelo menos uma letra maiúscula, uma letra minúscula, um número e um caractere especial.'
        ),
            code='invalid',
        )

class RegisterForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_placeholder(self.fields['username'], 'Digite seu nome de usuário')
        add_placeholder(self.fields['first_name'], 'Digite seu primeiro nome')
        add_placeholder(self.fields['last_name'], 'Digite seu último nome')
        add_placeholder(self.fields['email'], 'Digite seu e-mail')
        add_placeholder(self.fields['password'], 'Digite sua senha')
        add_placeholder(self.fields['password2'], 'Confirme sua senha')

    email = forms.EmailField(
        required=True,
        help_text='Utilize um e-mail válido.',
        error_messages={
            'required': 'Campo obrigatório',
        },
        label='E-mail',
    )

    password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(),
        error_messages={
            'required': 'Campo obrigatório',
        },
        help_text=(
            'Sua senha não pode ser muito semelhante a suas outras informações pessoais.'
        ),
        label='Senha',
        validators=[strong_password]
    )

    password2 = forms.CharField(
        required=True,
        widget=forms.PasswordInput(),
        label='Confirme sua senha',
        error_messages={
            'required': 'Campo obrigatório',
        },
        help_text=(
            'Digite a mesma senha de antes, para verificação.'
        ),
    )

    class Meta:
        model = User
        fields = (
            "first_name",
            "last_name",
            "username",
            "email",
            "password",
            "password2",
        )
        labels = {  
            "username": "Username",
            "last_name": "Last Name",
            "first_name": "First Name",
            "email": "E-mail",
            "password": "Password"
        },

    def clean_password(self):
        data = self.cleaned_data.get('password')

        if '123' in data:
            raise ValidationError(
                'Não utilize uma senha tão óbvia. %(value)s é uma péssima senha.',
                code='password_no_123',
                params={'value': '123'},
            )

        return data

    def clean_first_name(self):
        data = self.cleaned_data.get('first_name')

        if data.isnumeric():
            raise ValidationError(
                'O primeiro nome não pode conter números.',
                code='first_name_no_numeric',
            )

        return data

    def clean_last_name(self):
        data = self.cleaned_data.get('last_name')

        if data.isnumeric():
            raise ValidationError(
                'O último nome não pode conter números.',
                code='last_name_no_numeric',
            )

        return data

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password2 = cleaned_data.get('password2')

        if password != password2:
            raise ValidationError({
                'password': 'As senhas devem ser iguais.',
                'password2': 'As senhas devem ser iguais.',
            })
