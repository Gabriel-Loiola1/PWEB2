from django.urls import path
from . import views

urlpatterns = [
    path('combustivel/', views.sistema_combustivel, name='combustivel'),
]
