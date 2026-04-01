from django.contrib import admin
from home.models import home
Class homePage(admin.ModelAdmin):
    list_display('home_icon ','home_title','home_file')
admin.site.register(home,homePage)

# Register your models here.
