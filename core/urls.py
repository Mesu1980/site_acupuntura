from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # O erro estava aqui, agora está correto
    path('', include('website.urls')), # Isso conecta o seu app principal
]