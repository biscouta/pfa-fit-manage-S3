# recommandation/views.py
from rest_framework.views import APIView
from rest_framework import viewsets
from rest_framework.response import Response
from .ia_engine import recommander_programmes

class RecommandationView(APIView):
    def get(self, request):
        cours_ids = recommander_programmes(request.user.id)
        return Response({'cours_recommandes': cours_ids})

class RecommandationViewSet(viewsets.ViewSet):
    def list(self, request):
        cours_ids = recommander_programmes(request.user.id)
        return Response({'cours_recommandes': cours_ids})