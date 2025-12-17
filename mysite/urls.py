from django.contrib import admin
from django.urls import path, include
from . import views
from django.contrib.flatpages.views import flatpage

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('<path:url>', flatpage),
]