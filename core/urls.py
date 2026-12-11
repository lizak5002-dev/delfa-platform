from django.urls import path
from . import views

urlpatterns = [
    path('', views.appeal_list, name='appeal_list'),
    path('create/', views.create_appeal, name='create_appeal'),
]