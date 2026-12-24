from django.urls import path
from . import views

#Urls do sistema
urlpatterns= [
    path('membros/', views.membros, name="membros"),
    path('',views.home, name="home"),#terminar de configurar
    path('membros/<int:id>/', views.detalhes_membro, name="datlhes_membros"),
]