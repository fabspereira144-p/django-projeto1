from django.contrib import admin

from .models import Category, Recipe


class CategotyAdmin(admin.ModelAdmin):
    ...


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = 'id', 'title', 'created_at', 'author', 'is_published',
    list_display_links = 'title', 'created_at',
    search_fields = 'id', 'title', 'description', 'slug', 'preparation_steps',
    list_filter = 'is_published', 'author', 'category', 'preparation_steps_is_html',
    list_per_page = 10
    list_editable = 'is_published',
    ordering = '-id',
    prepopulated_fields = {  # noqa: RUF012
        'slug': ('title', )
    }

admin.site.register(Category, CategotyAdmin)