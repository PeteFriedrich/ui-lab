from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="home"),
    path("layouts/", views.layouts, name="layouts"),
    path("components/", views.components, name="components"),
]
