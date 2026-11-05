from django.test import TestCase
from parameterized import parameterized

from authors.forms import RegisterForm


class AuthorRegisterFormUnitTest(TestCase):
    @parameterized.expand([
        ('username', 'Digite seu nome de usuário'),
        ('email', 'Digite seu e-mail'),
        ('first_name', 'Digite seu primeiro nome'),
        ('last_name', 'Digite seu último nome'),
        ('password', 'Digite sua senha'),
        ('password2', 'Confirme sua senha'),
    ])
    def test_field_placeholder(self, field, placeholder):
        form = RegisterForm()
        actual_placeholder = form[field].field.widget.attrs['placeholder']
        self.assertEqual(placeholder, actual_placeholder)

    @parameterized.expand([
        ('password', 'Sua senha não pode ser muito semelhante a suas outras informações pessoais.'),
        ('password2', 'Digite a mesma senha de antes, para verificação.'),
        ('email', 'Utilize um e-mail válido.'),
    ])
    def test_field_help_text(self, field, help_text):
        form = RegisterForm()
        actual_help_text = form[field].field.help_text
        self.assertEqual(help_text, actual_help_text)