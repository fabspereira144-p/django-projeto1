from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import redirect, render, reverse
from django.utils.decorators import method_decorator
from django.views import View

from authors.forms.recipe_form import AuthorRecipeForm
from recipes.models import Recipe


@method_decorator(
    login_required(login_url='authors:login', redirect_field_name='next'),
    name='dispatch'
)
class DashboardRecipe(View):
    def get_recipe(self, id=None):
        recipe = None

        if id is not None:
            recipe = Recipe.objects.filter(
                is_published=False,
                author=self.request.user,
                pk=id,
            ).first()
        
            if not recipe:
                raise Http404()
        
        return recipe

    def render_recipe(self, form):
        return render(self.request, 'authors/pages/dashboard_recipe.html', context={ # o self.request vem do View, que é a classe que estamos usando para criar a view.
            'form': form
        })

    def get(self, request, id=None):
        recipe = self.get_recipe(id)
        
        form = AuthorRecipeForm(
            instance = recipe,
        )

        return self.render_recipe(form)

    def post(self, request, id=None):
        recipe = self.get_recipe(id)
        
        form = AuthorRecipeForm(
            request.POST or None, # dados em forma de texto
            files=request.FILES or None, # dados em forma de arquivo
            instance = recipe,
        )
    
        if form.is_valid():
            recipe = form.save(commit=False)
    
            recipe.author = request.user
            recipe.preparation_steps_is_html = False
            recipe.is_published = False
    
            recipe.save()
            messages.success(request, 'Sua receita foi salva com sucesso.')
            return redirect(reverse('authors:dashboard_recipe_edit', args=(
                recipe.id,
                )))
    
        return self.render_recipe(form)

@method_decorator(
    login_required(login_url='authors:login', redirect_field_name='next'),
    name='dispatch'
)
class DashboardRecipeDelete(DashboardRecipe):
    def post(self, *args, **kwargs):
        recipe = self.get_recipe(self.request.POST.get('id')) # pega o valor do campo id enviado no corpo da requisição via POST (input hidden no formulário de delete)

        recipe.delete()
        messages.success(self.request, 'Sua receita foi deletada com sucesso.')
        return redirect(reverse('authors:dashboard'))