# reporting/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.permissions import IsGestionnaire
from cours.models import Reservation, CoursCollectif
from paiements.models import Paiement
from django.db.models import Sum, Count
from django.utils import timezone

class DashboardAdminView(APIView):
    permission_classes = [IsGestionnaire]

    def get(self, request):
        mois = timezone.now().month
        return Response({
            'revenus_mensuels': Paiement.objects.filter(
                date__month=mois, statut='reussi'
            ).aggregate(total=Sum('montant'))['total'] or 0,
            'total_membres_actifs': request.user.__class__.objects.filter(
                role='membre', is_active=True
            ).count(),
            'taux_remplissage_cours': CoursCollectif.objects.annotate(
                inscrits=Count('reservation')
            ).values('titre', 'capacite_max', 'inscrits'),
        })