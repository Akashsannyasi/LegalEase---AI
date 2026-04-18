"""from django.urls import path
from . import views

urlpatterns = [
    path("signup/", views.SignupView.as_view(), name='signup'),
    path("login/", views.LoginView.as_view(), name='login'),
    path("profile/", views.ProfileView.as_view(), name='profile'),
    path("logout/", views.LogoutView.as_view(), name='logout'),
    ]"""

    
from django.urls import path
from . import views

urlpatterns = [
    path("signup/", views.SignupView.as_view(), name='signup'),
    path("login/", views.LoginView.as_view(), name='login'),
    path("profile/", views.ProfileView.as_view(), name='profile'),
    path("logout/", views.LogoutView.as_view(), name='logout'),

    # OTP routes
    path("send-otp/", views.SendOTPView.as_view(), name='send_otp'),
    path("verify-otp/", views.VerifyOTPView.as_view(), name='verify_otp'),
]