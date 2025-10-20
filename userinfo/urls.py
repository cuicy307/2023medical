from django.urls import path
from . import views

urlpatterns = [
    path('', views.show_userinfo, name='show_userinfo'),
]