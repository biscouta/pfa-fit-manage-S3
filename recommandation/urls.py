from django.urls import path
from . import views

urlpatterns = [
    path('recommander/', views.RecommandationView.as_view(), name='recommandation'),
]