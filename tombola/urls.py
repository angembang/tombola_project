from django.urls import path
from . import views

urlpatterns = [
    path('', views.tombola_list, name='tombola_list'),
    path('register/', views.user_register, name='user_register'),
    path('buy/<int:tombola_id>', views.buy_ticket, name='buy_ticket'),
    path('draw/<int:tombola_id>', views.draw_winner, name='draw_winner'),
    path('tombola/create/', views.create_tombola, name='create_tombola'),
]