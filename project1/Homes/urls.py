from django.urls import path
from . import views
app_name= "Homes"
urlpatterns = [
    path("",views.home,name="home")
]