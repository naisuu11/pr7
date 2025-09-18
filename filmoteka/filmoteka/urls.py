from django.contrib import admin
from django.urls import path
from movies import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path ('film/', views.index, name='index'),
path ('film/', views.index, name='')
]
