from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("tips/", views.tips_badges, name="tips_badges"),
    path("reports/", views.reports, name="reports"),
]
