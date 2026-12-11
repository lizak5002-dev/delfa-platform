from django.urls import path
from . import views

urlpatterns = [
    path('', views.portfolio_list, name='portfolio_list'),
    path('add/', views.add_portfolio_work, name='add_portfolio_work'),
    path('edit/<int:pk>/', views.edit_portfolio_work, name='edit_portfolio_work'),
]