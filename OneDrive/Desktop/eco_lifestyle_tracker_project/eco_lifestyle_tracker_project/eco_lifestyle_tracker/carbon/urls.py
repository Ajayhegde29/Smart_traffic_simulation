from django.urls import path
from . import views

urlpatterns = [
    path("", views.carbon_home, name="carbon_home"),
]
