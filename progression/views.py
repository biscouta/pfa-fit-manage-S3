from django.shortcuts import render
from rest_framework import viewsets
from .models import SuiviProgression
from .serializers import ProgressionSerializer

class ProgressionViewSet(viewsets.ModelViewSet):
    queryset = SuiviProgression.objects.all()
    serializer_class = ProgressionSerializer
