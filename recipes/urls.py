from django.urls import path

from . import views

urlpatterns = [
    path('', views.RecipeListViewHome.as_view(), name="recipes-home"),
    path('recipes/category/<int:category_id>/', views.RecipeListViewCategory.as_view(), name="category"),
    path('recipes/search/', views.RecipeListViewSearch.as_view(), name="recipes-search"),
    path('recipes/<int:id>/', views.RecipeDetail.as_view(), name="recipes-recipe"),
    path('recipes/api/v1/', views.RecipeListViewHomeAPI.as_view(), name="recipes-home-api"),
    path('recipes/api/v1/<int:id>/', views.RecipeDetailAPI.as_view(), name="recipes-recipe-api"),
]