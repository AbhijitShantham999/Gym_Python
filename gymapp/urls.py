from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('members/', views.members, name='members'),
    path('plans/', views.plans, name='plans'),
    path('payments/', views.payments, name='payments'),
]