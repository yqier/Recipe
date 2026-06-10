from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('recipes/', views.recipe_list, name='recipe_list'),
    path('recipes/<int:pk>/', views.recipe_detail, name='recipe_detail'),
    path('add/', views.add_recipe, name='add_recipe'),
    path('recipes/<int:pk>/edit/',views.edit_recipe,name='edit_recipe'),
    path('recipes/<int:pk>/delete/',views.delete_recipe,name='delete_recipe'),
]