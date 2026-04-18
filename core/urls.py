
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('auth/', views.auth_page, name='auth'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path("ask-gemini/",views.generate_from_gemini, name="ask_gemini")
]