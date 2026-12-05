from django.contrib import admin
from django.urls import path
from home import views
urlpatterns = [
  
    path('', views.index, name='index'),
    path('help/', views.help, name='help'),
    path('credits/', views.credits, name='credits'),
    path('about/', views.about, name='about'),
    path('scientific/', views.scientific, name='scientific'),
    path('converter/', views.converter, name='converter'),
    path('api/calculate/', views.calculate, name='calculate'),
    path('api/convert/', views.convert_api, name='convert_api'),
    path('api/scientific/', views.scientific_api, name='scientific_api'),
]

