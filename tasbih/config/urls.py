from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('tasbix.urls')), # Asosiy sahifada ochilishi uchun
]