from django.contrib import admin
from django.urls import path
from autos import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.lista_autos, name='lista_autos'),
    path('agregar/', views.agregar_auto, name='agregar_auto'),
]