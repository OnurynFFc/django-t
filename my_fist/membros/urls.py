from django.urls import path
from . import views

#Urls do sistema
urlpatterns= [
    path('membros/', views.membros, name="membros"),
    path('home/',views.home, name="home")#terminar de configurar
]