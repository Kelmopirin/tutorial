from django.urls import path
from . import views

urlpatterns = [
    path('members/', views.members, name='members'),
    path('hello/', views.hello, name='hello'),
    path('members/<int:id>/', views.details, name='details'),
]