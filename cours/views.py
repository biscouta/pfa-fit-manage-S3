from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import CoursCollectif, Reservation
from .serializers import ReservationSerializer, CoursCollectifSerializer


# ─── API ViewSets ─────────────────────────────────────────────
class ReservationViewSet(viewsets.ModelViewSet):
    serializer_class = ReservationSerializer

    def create(self, request, *args, **kwargs):
        cours_id = request.data.get('cours')
        cours = CoursCollectif.objects.get(id=cours_id)
        inscrits_confirmes = Reservation.objects.filter(
            cours=cours, statut='confirmee'
        ).count()
        statut = 'confirmee' if inscrits_confirmes < cours.capacite_max else 'attente'
        serializer = self.get_serializer(data={
            **request.data, 'membre': request.user.id, 'statut': statut
        })
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CoursViewSet(viewsets.ModelViewSet):
    queryset = CoursCollectif.objects.all()
    serializer_class = CoursCollectifSerializer


# ─── Web Views ────────────────────────────────────────────────
@login_required
def planning_cours(request):
    """Page de planning — liste des cours collectifs à venir."""
    # Redirection Onboarding
    if request.user.role == 'membre':
        from membres.models import Membre
        try:
            if not request.user.membre.abonnement_actif:
                messages.warning(request, "Veuillez choisir un abonnement avant de réserver des cours.")
                return redirect('onboarding_abonnement')
        except Membre.DoesNotExist:
            Membre.objects.create(user=request.user, abonnement_actif=False)
            return redirect('onboarding_abonnement')

    now = timezone.now()
    cours_list = CoursCollectif.objects.filter(date_heure__gte=now).order_by('date_heure')

    # Pour chaque cours : nb places restantes et statut réservation du user
    cours_data = []
    for cours in cours_list:
        inscrits_confirmes = Reservation.objects.filter(cours=cours, statut='confirmee').count()
        places_restantes = cours.capacite_max - inscrits_confirmes
        ma_reservation = None
        try:
            ma_reservation = Reservation.objects.get(cours=cours, membre=request.user)
        except Reservation.DoesNotExist:
            pass
        cours_data.append({
            'cours': cours,
            'inscrits': inscrits_confirmes,
            'places_restantes': max(0, places_restantes),
            'complet': places_restantes <= 0,
            'ma_reservation': ma_reservation,
        })

    return render(request, 'cours/planning.html', {'cours_data': cours_data})


@login_required
def reserver_cours(request, cours_id):
    """POST — réserver ou annuler un cours collectif."""
    if request.method != 'POST':
        return redirect('planning_cours')

    if request.user.role == 'membre':
        try:
            if not request.user.membre.abonnement_actif:
                return redirect('onboarding_abonnement')
        except:
            return redirect('onboarding_abonnement')

    cours = get_object_or_404(CoursCollectif, id=cours_id)


    # Vérifier si déjà inscrit
    reservation_existante = Reservation.objects.filter(cours=cours, membre=request.user).first()

    if reservation_existante:
        # Annuler la réservation
        reservation_existante.delete()
        messages.success(request, f"Votre réservation pour «\u202f{cours.titre}\u202f» a été annulée.")
    else:
        # Vérifier s'il y a de la place
        inscrits_confirmes = Reservation.objects.filter(cours=cours, statut='confirmee').count()
        if inscrits_confirmes >= cours.capacite_max:
            Reservation.objects.create(cours=cours, membre=request.user, statut='attente')
            messages.warning(request, "Cours complet. Vous avez été ajouté à la liste d'attente.")
        else:
            Reservation.objects.create(cours=cours, membre=request.user, statut='confirmee')
            messages.success(request, f"Réservation confirmée pour {cours.titre}.")

    return redirect('planning_cours')


@login_required
def ajouter_cours_collectif(request):
    """Permet à un Admin ou un Coach d'ajouter un cours collectif."""
    if request.user.role not in ['admin', 'gestionnaire', 'coach'] and not request.user.is_superuser:
        messages.error(request, "Accès refusé.")
        return redirect('home')

    from .forms import CoursCollectifForm

    if request.method == 'POST':
        form = CoursCollectifForm(request.POST, user=request.user)
        if form.is_valid():
            cours = form.save(commit=False)
            if request.user.role == 'coach':
                cours.coach = request.user
            cours.save()
            messages.success(request, f"Le cours '{cours.titre}' a été planifié avec succès.")
            if request.user.role == 'coach':
                return redirect('espace_coach')
            else:
                return redirect('custom_dashboard')
    else:
        form = CoursCollectifForm(user=request.user)

    return render(request, 'cours/ajouter_cours.html', {'form': form})