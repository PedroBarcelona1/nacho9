from django.urls import path
from . import views

urlpatterns = [
    path('', views.game_list, name='game_list'),
    path('create/', views.create_game, name='create_game'),
    path('<int:game_id>/', views.game_view, name='game_view'),
    path('<int:game_id>/delete/', views.delete_game, name='delete_game'),
]
