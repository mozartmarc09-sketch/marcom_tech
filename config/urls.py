
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),

    path('dirigeants/', views.dirigeants, name='dirigeants'),

    path('activites/', views.activites, name='activites'),
]
