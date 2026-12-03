from collections import defaultdict

from django import forms
from django.core.exceptions import ValidationError

from recipes.models import Recipe
from utils.strings import is_positive_number


class AuthorRecipeForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self._my_errors = defaultdict(list)
    
    class Meta: 
        model = Recipe
        fields = 'title', 'description', 'preparation_time', 'preparation_time_unit', 'servings', 'servings_unit', 'preparation_steps', 'cover'
        labels = {  # noqa: RUF012
            'title': 'Título',
            'description': 'Descrição',
            'preparation_time': 'Tempo de preparo',
            'preparation_time_unit': 'Unidade de tempo',
            'servings': 'Rendimento',
            'servings_unit': 'Unidade de rendimento',
            'preparation_steps': 'Modo de preparo',
            'cover': 'Imagem',
        }
        widgets = {  # noqa: RUF012
            'cover': forms.FileInput(
                attrs={
                    'class': 'span-2'
                },
            ),
            'preparation_steps': forms.Textarea(
                attrs={
                    'class': 'span-2'
                },
            ),
            'servings_unit': forms.Select(
                choices=(
                    ('Porções', 'Porções'),
                    ('Pessoas', 'Pessoas'),
                    ('Unidades', 'Unidades'),
                )
            ),
            'preparation_time_unit': forms.Select(
                choices=(
                    ('Minutos', 'Minutos'),
                    ('Horas', 'Horas'),
                )
            ),
        }

    def clean(self, *args, **kwargs):
        super_clean = super().clean(*args, **kwargs)
        cleaned_data = self.cleaned_data

        title = cleaned_data.get('title', '')
        description = cleaned_data.get('description', '')

        if title == description:
            self._my_errors['title'].append('O título não pode ser igual a descrição.')
            self._my_errors['description'].append('A descrição não pode ser igual ao título.')

        if self._my_errors:
            raise ValidationError(self._my_errors)

        return super_clean

    def clean_title(self):
        title = self.cleaned_data.get('title', '')

        if len(title) < 5:
            self._my_errors['title'].append('O título precisa ter pelo menos 5 caracteres.')

        return title
    
    def clean_preparation_time(self):
        preparation_time = self.cleaned_data.get('preparation_time', '')

        if not is_positive_number(preparation_time):
            self._my_errors['preparation_time'].append('O tempo de preparo precisa ser um número positivo.')

        return preparation_time

    def clean_servings(self):
        servings = self.cleaned_data.get('servings', '')

        if not is_positive_number(servings):
            self._my_errors['servings'].append('O rendimento precisa ser um número positivo.')

        return servings

    def clean_description(self):
        description = self.cleaned_data.get('description', '')

        if len(description.strip()) < 10:
            self._my_errors['description'].append('A descrição precisa ter pelo menos 10 caracteres.')

        return description

    def clean_preparation_steps(self):
        preparation_steps = self.cleaned_data.get('preparation_steps', '')

        if len(preparation_steps.strip()) < 20:
            self._my_errors['preparation_steps'].append('O modo de preparo precisa ter pelo menos 20 caracteres.')

        return preparation_steps