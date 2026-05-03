from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from rest_framework import viewsets
from .models import Membre
from .serializers import MembreSerializer
from cours.models import Reservation, CoursCollectif
from progression.models import SuiviProgression
from abonnements.models import FormulaAbonnement, Abonnement
from paiements.models import Paiement
from accounts.models import CustomUser
from recommandation.ia_engine import recommander_programmes
import uuid


class MembreViewSet(viewsets.ModelViewSet):
    queryset = Membre.objects.all()
    serializer_class = MembreSerializer


def is_membre(user):
    return user.is_authenticated and user.role == 'membre'


@login_required
def espace_membre(request):
    """Tableau de bord membre : cours à venir, historique, progression."""
    if not is_membre(request.user):
        messages.error(request, "Accès réservé aux membres.")
        return redirect('home')

    # --- VERIFICATION ONBOARDING ---
    try:
        membre = request.user.membre
    except Membre.DoesNotExist:
        membre = Membre.objects.create(user=request.user, abonnement_actif=False)
        
    if not membre.abonnement_actif:
        return redirect('onboarding_abonnement')
    # -------------------------------

    now = timezone.now()

    # Cours à venir (réservations confirmées ou en attente)
    reservations_avenir = Reservation.objects.filter(
        membre=request.user,
        cours__date_heure__gte=now
    ).select_related('cours', 'cours__coach').order_by('cours__date_heure')

    # Historique (cours passés)
    reservations_historique = Reservation.objects.filter(
        membre=request.user,
        cours__date_heure__lt=now
    ).select_related('cours', 'cours__coach').order_by('-cours__date_heure')[:10]

    # Suivi progression (les 10 dernières entrées)
    progressions = SuiviProgression.objects.filter(
        membre=request.user
    ).order_by('-date')[:10]

    # Stats rapides
    total_cours = Reservation.objects.filter(membre=request.user).count()
    cours_a_venir = reservations_avenir.count()
    derniere_progression = progressions.first()

    # Recommandations IA
    try:
        cours_recommandes_ids = recommander_programmes(request.user.id)
        cours_recommandes = CoursCollectif.objects.filter(id__in=cours_recommandes_ids, date_heure__gte=now).select_related('coach').order_by('date_heure')[:3]
    except Exception:
        cours_recommandes = []

    # Données pour le graphique (json-safe)
    prog_dates = [str(p.date) for p in reversed(list(progressions))]
    prog_poids = [p.poids_kg for p in reversed(list(progressions))]

    context = {
        'reservations_avenir': reservations_avenir,
        'reservations_historique': reservations_historique,
        'progressions': progressions,
        'cours_recommandes': cours_recommandes,
        'total_cours': total_cours,
        'cours_a_venir': cours_a_venir,
        'derniere_progression': derniere_progression,
        'prog_dates': prog_dates,
        'prog_poids': prog_poids,
    }
    return render(request, 'membres/espace_membre.html', context)


# ─── PARCOURS ONBOARDING ──────────────────────────────────────

@login_required
def onboarding_abonnement(request):
    if not is_membre(request.user):
        return redirect('home')
    
    if request.user.membre.abonnement_actif:
        return redirect('espace_membre')

    formules = FormulaAbonnement.objects.all()
    return render(request, 'membres/onboarding_abonnement.html', {'formules': formules})


@login_required
def onboarding_paiement(request, formule_id):
    if not is_membre(request.user) or request.user.membre.abonnement_actif:
        return redirect('home')

    formule = get_object_or_404(FormulaAbonnement, id=formule_id)

    if request.method == 'POST':
        # Simulation du paiement
        Paiement.objects.create(
            membre=request.user,
            montant=formule.prix,
            methode_paiement='carte',
            statut='valide',
            reference=f"PAY-{uuid.uuid4().hex[:8].upper()}"
        )
        
        # Création de l'abonnement
        import datetime
        Abonnement.objects.create(
            membre=request.user,
            formule=formule,
            date_debut=datetime.date.today(),
            date_fin=datetime.date.today() + datetime.timedelta(days=formule.duree_jours),
            actif=True
        )

        # Activer le membre
        membre = request.user.membre
        membre.abonnement_actif = True
        membre.save()

        messages.success(request, f"Paiement réussi ! Vous avez souscrit à la formule {formule.nom}.")
        return redirect('onboarding_coach')

    return render(request, 'membres/onboarding_paiement.html', {'formule': formule})


@login_required
def onboarding_coach(request):
    if not is_membre(request.user):
        return redirect('home')

    if request.method == 'POST':
        coach_id = request.POST.get('coach_id')
        if coach_id:
            try:
                selected_coach = CustomUser.objects.get(id=coach_id, role='coach')
                request.user.membre.coach = selected_coach
                request.user.membre.save()
                messages.success(request, f"Vous êtes maintenant accompagné par {selected_coach.get_full_name() or selected_coach.username} !")
            except CustomUser.DoesNotExist:
                messages.error(request, "Coach invalide.")
        else:
            messages.info(request, "Vous avez choisi de vous entraîner en autonomie.")
        return redirect('espace_membre')

    coachs = CustomUser.objects.filter(role='coach')
    return render(request, 'membres/onboarding_coach.html', {'coachs': coachs})
