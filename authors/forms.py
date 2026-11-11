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

    username = forms.CharField(
        required=True,
        error_messages={
            'required': 'Este campo é obrigatório.',
            'min_length': 'O nome de usuário deve ter pelo menos 4 caracteres.',
            'max_length': 'O nome de usuário deve ter no máximo 150 caracteres.',
        },
        label='Usuário',
        help_text='Obrigatório. 150 caracteres ou menos. Letras, dígitos e @/./+/-/_ apenas.',
        min_length=4, max_length=150,
    )

    first_name = forms.CharField(
        required=True,
        error_messages={
            'required': 'Este campo é obrigatório.',
        },
        label='Primeiro nome',
    )

    last_name = forms.CharField(
        required=True,
        error_messages={
            'required': 'Este campo é obrigatório.',
        },
        label='Último nome',
    )

    email = forms.EmailField(
        required=True,
        help_text='Utilize um e-mail válido.',
        error_messages={
            'required': 'Este campo é obrigatório.',
        },
        label='E-mail',
    )

    password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(),
        error_messages={
            'required': 'Este campo é obrigatório.',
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
            'required': 'Este campo é obrigatório.',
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
            "username": "Usuário",
            "last_name": "Último nome",
            "first_name": "Primeiro nome",
            "email": "E-mail",
            "password": "Senha",
            "password2": "Confirme sua senha"
        },

    def clean_email(self):
        email = self.cleaned_data.get('email', '')
        existing_email = User.objects.filter(email=email).exists()
        if existing_email:
            raise ValidationError('Este e-mail já está em uso.')
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password2 = cleaned_data.get('password2')

        if password != password2:
            raise ValidationError({
                'password': 'As senhas devem ser iguais.',
                'password2': 'As senhas devem ser iguais.',
            })
