from django.shortcuts import render
from rest_framework import viewsets
from .models import Abonnement
from .serializers import AbonnementSerializer

class AbonnementViewSet(viewsets.ModelViewSet):
    queryset = Abonnement.objects.all()
    serializer_class = AbonnementSerializer
