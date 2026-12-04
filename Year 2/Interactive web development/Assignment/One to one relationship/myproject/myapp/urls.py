from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    # One-to-One: User <-> Profile
    path("users/", views.user_list, name="user_list"),
    path("users/<int:user_id>/profiles/create/", views.profile_create, name="profile_create"),
    path("profiles/<int:pk>/", views.profile_detail, name="profile_detail"),
    path("profiles/<int:pk>/update/", views.profile_update, name="profile_update"),
    path("profiles/<int:pk>/delete/", views.profile_delete, name="profile_delete"),
]