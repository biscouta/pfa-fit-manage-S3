from django.contrib import admin
from django.urls import path, include
from portail.views import accueil, contact
from accounts import views as accounts_views
from cours import views as cours_views
from membres import views as membres_views
from coachs import views as coachs_views

urlpatterns = [
    path('', accueil, name='home'),
    path('contact/', contact, name='contact'),
    path('admin/', admin.site.urls),

    # ── Accounts ──────────────────────────────────────────────
    path('login/', accounts_views.login_view, name='login'),
    path('register/', accounts_views.register_view, name='register'),
    path('logout/', accounts_views.logout_view, name='logout'),
    path('dashboard/', accounts_views.custom_dashboard, name='custom_dashboard'),
    path('dashboard/user/<int:user_id>/toggle/', accounts_views.toggle_user_status, name='toggle_user_status'),
    path('dashboard/user/<int:user_id>/delete/', accounts_views.delete_user, name='delete_user'),
    path('dashboard/add-coach/', accounts_views.add_coach, name='add_coach'),

    # ── Planning des cours collectifs ─────────────────────────
    path('planning/', cours_views.planning_cours, name='planning_cours'),
    path('planning/reserver/<int:cours_id>/', cours_views.reserver_cours, name='reserver_cours'),
    path('planning/ajouter/', cours_views.ajouter_cours_collectif, name='ajouter_cours_collectif'),

    # ─── ESPACES ──────────────────────────────────────────────────────────
    path('espace-membre/', membres_views.espace_membre, name='espace_membre'),
    path('espace-coach/', coachs_views.espace_coach, name='espace_coach'),
    
    # ─── ONBOARDING MEMBRES ───────────────────────────────────────────────
    path('onboarding/abonnement/', membres_views.onboarding_abonnement, name='onboarding_abonnement'),
    path('onboarding/paiement/<int:formule_id>/', membres_views.onboarding_paiement, name='onboarding_paiement'),
    path('onboarding/coach/', membres_views.onboarding_coach, name='onboarding_coach'),

    # ── Espace Coach ──────────────────────────────────────────
    path('espace-coach/progression/ajouter/', coachs_views.ajouter_progression, name='ajouter_progression'),
    path('espace-coach/seance/ajouter/', coachs_views.ajouter_seance_individuelle, name='ajouter_seance_individuelle'),
]