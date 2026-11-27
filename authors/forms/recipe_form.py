from django import forms
from django.core.exceptions import ValidationError

from recipes.models import Recipe
from utils.strings import is_positive_number


class AuthorRecipeForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
    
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

        