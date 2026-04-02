from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.admin_login, name="admin_login"),
    path("logout/", views.admin_logout, name="admin_logout"),
    path("", views.admin_home, name="admin_home"),
    path("user/<int:user_id>/", views.user_detail, name="user_detail"),
    path("user/<int:user_id>/toggle-staff/", views.toggle_staff, name="toggle_staff"),
    path("tips/", views.tips_list, name="tips_list"),
    path("tips/add/", views.tip_create, name="tip_create"),
    path("tips/<int:tip_id>/edit/", views.tip_edit, name="tip_edit"),
    path("tips/<int:tip_id>/delete/", views.tip_delete, name="tip_delete"),
    path("badges/", views.badges_list, name="badges_list"),
    path("badges/add/", views.badge_create, name="badge_create"),
    path("badges/<int:badge_id>/edit/", views.badge_edit, name="badge_edit"),
    path("badges/<int:badge_id>/delete/", views.badge_delete, name="badge_delete"),
    path("challenges/", views.challenges_list, name="challenges_list"),
    path("challenges/add/", views.challenge_create, name="challenge_create"),
    path("challenges/<int:ch_id>/edit/", views.challenge_edit, name="challenge_edit"),
    path("challenges/<int:ch_id>/delete/", views.challenge_delete, name="challenge_delete"),
]
