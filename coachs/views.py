from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.contrib.auth import get_user_model
from cours.models import CoursCollectif, Reservation
from progression.models import SuiviProgression
from .models import SeanceCoach
from rest_framework import viewsets
from .serializers import CoachSerializer
from .models import Coach


# ─── API ViewSet ───────────────────────────────────────────────
class CoachViewSet(viewsets.ModelViewSet):
    queryset = Coach.objects.all()
    serializer_class = CoachSerializer


# ─── Web Views ────────────────────────────────────────────────
def is_coach(user):
    return user.is_authenticated and user.role == 'coach'


@login_required
def espace_coach(request):
    """Tableau de bord coach : mes cours, mes élèves, progression."""
    if not is_coach(request.user):
        messages.error(request, "Accès réservé aux coachs.")
        return redirect('home')

    now = timezone.now()
    User = get_user_model()

    # Cours collectifs animés par ce coach (à venir)
    mes_cours_avenir = CoursCollectif.objects.filter(
        coach=request.user,
        date_heure__gte=now
    ).order_by('date_heure')

    # Cours passés
    mes_cours_passes = CoursCollectif.objects.filter(
        coach=request.user,
        date_heure__lt=now
    ).order_by('-date_heure')[:5]

    # Élèves inscrits dans mes cours
    mes_eleves_ids = list(Reservation.objects.filter(
        cours__coach=request.user
    ).values_list('membre_id', flat=True).distinct())

    # Élèves personnels (onboarding)
    eleves_persos_ids = list(User.objects.filter(
        membre__coach=request.user
    ).values_list('id', flat=True))

    tous_mes_eleves_ids = set(mes_eleves_ids + eleves_persos_ids)
    mes_eleves = User.objects.filter(id__in=tous_mes_eleves_ids)

    # Séances individuelles
    mes_seances = SeanceCoach.objects.filter(
        coach=request.user,
        date_heure__gte=now
    ).select_related('membre').order_by('date_heure')[:5]

    # Dernières fiches de progression que j'ai créées
    dernieres_progressions = SuiviProgression.objects.filter(
        coach=request.user
    ).select_related('membre').order_by('-date')[:8]

    # Stats
    total_eleves = mes_eleves.count()
    cours_ce_mois = CoursCollectif.objects.filter(
        coach=request.user,
        date_heure__month=now.month,
        date_heure__year=now.year
    ).count()

    context = {
        'mes_cours_avenir': mes_cours_avenir,
        'mes_cours_passes': mes_cours_passes,
        'mes_eleves': mes_eleves,
        'mes_seances': mes_seances,
        'dernieres_progressions': dernieres_progressions,
        'total_eleves': total_eleves,
        'cours_ce_mois': cours_ce_mois,
        'now': now,
    }
    return render(request, 'coachs/espace_coach.html', context)


@login_required
def ajouter_progression(request):
    """POST — coach ajoute une fiche de progression pour un élève."""
    if not is_coach(request.user):
        messages.error(request, "Accès réservé aux coachs.")
        return redirect('home')

    if request.method == 'POST':
        User = get_user_model()
        membre_id = request.POST.get('membre_id')
        poids = request.POST.get('poids_kg') or None
        taille = request.POST.get('tour_taille_cm') or None
        notes = request.POST.get('notes', '')

        try:
            membre = User.objects.get(id=membre_id)
            SuiviProgression.objects.create(
                membre=membre,
                coach=request.user,
                poids_kg=float(poids) if poids else None,
                tour_taille_cm=float(taille) if taille else None,
                notes=notes,
            )
            messages.success(request, f"Fiche de progression ajoutée pour {membre.get_full_name() or membre.username}.")
        except Exception as e:
            messages.error(request, f"Erreur : {e}")

    return redirect('espace_coach')


@login_required
def ajouter_seance_individuelle(request):
    """Permet à un coach d'ajouter une séance avec l'un de ses élèves."""
    if request.user.role != 'coach':
        messages.error(request, "Accès réservé aux coachs.")
        return redirect('home')

    from .forms import SeanceCoachForm

    if request.method == 'POST':
        form = SeanceCoachForm(request.POST, coach=request.user)
        if form.is_valid():
            seance = form.save(commit=False)
            seance.coach = request.user
            seance.save()
            messages.success(request, f"Séance individuelle avec {seance.membre.get_full_name() or seance.membre.username} planifiée !")
            return redirect('espace_coach')
    else:
        form = SeanceCoachForm(coach=request.user)

    return render(request, 'coachs/ajouter_seance.html', {'form': form})
