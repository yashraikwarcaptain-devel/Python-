from django.urls import path
from . import views
urlpatterns = [
    path('',views.index,name='home'),
    path('api/calculate/',views.calculate,name="calculate"),
]
