from django.shortcuts import render
from rest_framework import viewsets
from .models import Portail
from .serializers import PortailSerializer

class PortailViewSet(viewsets.ModelViewSet):
    queryset = Portail.objects.all()
    serializer_class = PortailSerializer
def accueil(request):
    return render(request, 'portail/accueil.html')

def contact(request):
    return render(request, 'portail/contact.html')