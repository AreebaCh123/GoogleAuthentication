from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/google/", views.google_login, name="google_login"),
    path("oauth/callback", views.google_callback, name="google_callback"),
]
