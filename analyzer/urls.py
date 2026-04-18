"""from django.urls import path
from . import views

urlpatterns = [
    path('demo/',    views.DemoAnalyzeView.as_view()),
    path('text/',    views.AnalyzeTextView.as_view()),
    path('history/', views.HistoryView.as_view()),
    path('folders/', views.FolderView.as_view()),
]
from django.urls import path
from . import views

urlpatterns = [
    path('signup/',  views.SignupView.as_view()),
    path('login/',   views.LoginView.as_view()),
    path('profile/', views.ProfileView.as_view()),
    path('logout/',  views.LogoutView.as_view()),
    path('send-otp/', views.SendOTPView.as_view()),
    path('verify-otp/', views.VerifyOTPView.as_view()),
    
]"""
from django.urls import path
from . import views
from .views import upload_and_analyze

urlpatterns = [
    path('analyze/', views.AnalyzeTextView.as_view()),
    path('history/', views.HistoryView.as_view()),
    path('folders/', views.FolderView.as_view()),
    path('delete/<int:id>/', views.DeleteAnalysisView.as_view()),
    path('upload/', upload_and_analyze, name='upload'),
]