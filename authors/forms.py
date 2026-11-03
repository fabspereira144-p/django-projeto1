from django import forms
from django.contrib.auth.models import User


def add_attr(field, attr_name, attr_new_val):
    existing_attr = field.widget.attrs.get(attr_name, '')
    field.widget.attrs[attr_name] = f'{existing_attr} {attr_new_val}'.strip()

class RegisterForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_attr(self.fields['username'], 'placeholder', 'Digite seu nome de usuário'),
        add_attr(self.fields['first_name'], 'placeholder', 'Digite seu primeiro nome'),
        add_attr(self.fields['last_name'], 'placeholder', 'Digite seu último nome'),
        add_attr(self.fields['email'], 'placeholder', 'Digite seu e-mail'),

    password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Digite sua senha',
        }),
        error_messages={
            'required': 'Campo obrigatório',
        },
        help_text=(
            'Sua senha não pode ser muito semelhante a suas outras informações pessoais.'
        ),
        label='Senha',
    )

    password2 = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Confirme sua senha',
        }),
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
        )
        labels = {  # noqa: RUF012
            "username": "Username",
            "last_name": "Last Name",
            "first_name": "First Name",
            "email": "E-mail",
            "password": "Password"
        },