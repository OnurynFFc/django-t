from django.urls import path
from . import views

#Urls do sistema
urlpatterns= [
    path('membros/', views.membros, name="membros"),
    # path('home/')#terminar de configurar
]