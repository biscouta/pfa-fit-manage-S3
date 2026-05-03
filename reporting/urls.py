from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.DashboardAdminView.as_view(), name='reporting-dashboard'),
]