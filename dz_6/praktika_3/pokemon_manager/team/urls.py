from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.add_pokemon, name='add_pokemon'),
    path('remove/<str:name>/', views.remove_pokemon, name='remove_pokemon'),
    path('search/', views.search_pokemon, name='search_pokemon'),
    path('battle/', views.battle, name='battle'),
]
