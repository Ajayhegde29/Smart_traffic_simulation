from django.urls import path
from . import views

urlpatterns = [
    path("", views.challenges_home, name="challenges_home"),
    path("complete/<int:uc_id>/", views.complete_challenge, name="complete_challenge"),
    path("reset/", views.reset_today, name="reset_today"),
]
