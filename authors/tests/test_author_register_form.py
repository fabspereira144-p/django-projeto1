from unittest import TestCase

from django.test import TestCase as DjangoTestCase
from django.urls import reverse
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
    def test_fields_placeholder(self, field, placeholder):
        form = RegisterForm()
        actual_placeholder = form[field].field.widget.attrs['placeholder']
        self.assertEqual(placeholder, actual_placeholder)

    @parameterized.expand([
        ('password', 'Sua senha não pode ser muito semelhante a suas outras informações pessoais.'),
        ('password2', 'Digite a mesma senha de antes, para verificação.'),
        ('email', 'Utilize um e-mail válido.'),
        ('username', 'Obrigatório. 150 caracteres ou menos. Letras, dígitos e @/./+/-/_ apenas.')
    ])
    def test_fields_help_text(self, field, help_text):
        form = RegisterForm()
        actual_help_text = form[field].field.help_text
        self.assertEqual(help_text, actual_help_text)

    @parameterized.expand([
        ('username', 'Usuário'),
        ('last_name', 'Último nome'),
        ('first_name', 'Primeiro nome'),
        ('email', 'E-mail'),
        ('password', 'Senha'),
        ('password2', 'Confirme sua senha')
    ])
    def test_fields_label(self, field, label):
        form = RegisterForm()
        actual_label = form[field].field.label
        self.assertEqual(label, actual_label)

class AuthorRegisterFormIntegrationTest(DjangoTestCase):
    def setUp(self, *args, **kwargs):
        self.form_data = {
            'username': 'my_user',
            'first_name': 'my_first_name',
            'last_name': 'my_last_name',
            'email': 'my_email@example.com',
            'password': 'Str0ngP@ssword',
            'password2': 'Str0ngP@ssword',
        }
        return super().setUp(*args, **kwargs)

    @parameterized.expand([
        ('username', 'Este campo é obrigatório.'), #tupla
        ('first_name', 'Este campo é obrigatório.'),
        ('last_name', 'Este campo é obrigatório.'),
        ('email', 'Este campo é obrigatório.'),
        ('password', 'Este campo é obrigatório.'),
        ('password2', 'Este campo é obrigatório.'),
    ])
    def test_fields_cannot_be_empty(self, field, error_message):
        self.form_data[field] = '' # pega o primeiro valor da tupla e atribui uma string vazia
        url = reverse('authors:create')
        response = self.client.post(url, data=self.form_data, follow=True) # o follow=True faz com que o client siga redirecionamentos, se houver
        self.assertIn(error_message, response.content.decode('utf-8'))

    def test_username_min_length_should_be_4(self):
        self.form_data['username'] = 'jo' # menos de 4 caracteres
        url = reverse('authors:create')
        response = self.client.post(url, data=self.form_data, follow=True)

        msg = 'O nome de usuário deve ter pelo menos 4 caracteres.'
        self.assertIn(msg, response.content.decode('utf-8'))
        
    def test_username_max_length_should_be_150(self):
        self.form_data['username'] = 'A' * 151 # mais de 150 caracteres
        url = reverse('authors:create')
        response = self.client.post(url, data=self.form_data, follow=True)

        msg = 'O nome de usuário deve ter no máximo 150 caracteres.'
        self.assertIn(msg, response.content.decode('utf-8'))

    def test_passwords_field_have_lower_upper_case_letters_numbers_and_special_characters(self):
        self.form_data['password'] = 'abc123' # não atende aos requisitos
        url = reverse('authors:create')
        response = self.client.post(url, data=self.form_data, follow=True)

        msg = 'A senha deve conter pelo menos uma letra maiúscula, uma letra minúscula, um número e um caractere especial.'
        self.assertIn(msg, response.content.decode('utf-8'))

    def test_passwords_must_match(self):
        self.form_data['password'] = 'Str0ngP@ssword'
        self.form_data['password2'] = 'OutraSenhaDiferente123'
        
        url = reverse('authors:create')
        response = self.client.post(url, data=self.form_data, follow=True)
        
        msg = 'As senhas devem ser iguais.'
        
        self.assertIn(msg, response.content.decode('utf-8'))

    def test_send_get_request_to_author_create_view_returns_404(self):
        url = reverse('authors:create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_email_already_exists(self):
        url = reverse('authors:create')
        self.client.post(url, data=self.form_data, follow=True) # cria o usuário

        response = self.client.post(url, data=self.form_data, follow=True) # tenta criar o mesmo usuário novamente

        msg = 'Este e-mail já está em uso.'
        self.assertIn(msg, response.content.decode('utf-8'))

    def test_author_created_can_login(self):
        url = reverse('authors:create')

        self.form_data.update({
            'username': 'my_user',
            'password': 'Str0ngP@ssword',
            'password2': 'Str0ngP@ssword',
        })

        self.client.post(url, data=self.form_data, follow=True)

        is_authenticated = self.client.login(
            username= 'my_user',
            password= 'Str0ngP@ssword',
        )

        self.assertTrue(is_authenticated)