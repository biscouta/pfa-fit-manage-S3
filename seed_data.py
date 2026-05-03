"""
Script pour peupler la base de données FitManage avec des données de démonstration.
Lancement : python manage.py shell < seed_data.py
"""
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fitmanage_project.settings')
django.setup()

from django.utils import timezone
from datetime import date, timedelta
import random

from accounts.models import CustomUser
from membres.models import Membre
from coachs.models import Coach
from abonnements.models import FormulaAbonnement, Abonnement
from cours.models import CoursCollectif, Reservation
from paiements.models import Paiement
from progression.models import SuiviProgression

print("🔄 Démarrage du seed...")

# ─── SUPERUSER ───────────────────────────────────────────────
if not CustomUser.objects.filter(username='admin').exists():
    admin = CustomUser.objects.create_superuser(
        username='admin',
        email='admin@fitmanage.ma',
        password='Admin@1234',
        first_name='Admin',
        last_name='FitManage',
        role='admin'
    )
    print("✅ Superuser 'admin' créé (mot de passe : Admin@1234)")
else:
    admin = CustomUser.objects.get(username='admin')
    print("ℹ️  Superuser 'admin' existe déjà")

# ─── FORMULES D'ABONNEMENT ────────────────────────────────────
formules_data = [
    {'nom': 'Mensuel Standard', 'type_formule': 'mensuel', 'prix': 299.00, 'duree_jours': 30},
    {'nom': 'Mensuel Premium',  'type_formule': 'mensuel', 'prix': 450.00, 'duree_jours': 30},
    {'nom': 'Annuel Standard',  'type_formule': 'annuel',  'prix': 2499.00,'duree_jours': 365},
    {'nom': 'Annuel Premium',   'type_formule': 'annuel',  'prix': 3999.00,'duree_jours': 365},
    {'nom': 'À la séance',      'type_formule': 'seance',  'prix': 50.00,  'duree_jours': 1},
]
formules = []
for f in formules_data:
    obj, created = FormulaAbonnement.objects.get_or_create(nom=f['nom'], defaults=f)
    formules.append(obj)
    if created:
        print(f"  ✅ Formule créée : {obj.nom}")
print(f"✅ {len(formules)} formules d'abonnement prêtes")

# ─── COACHS ──────────────────────────────────────────────────
coachs_data = [
    {'username': 'coach_karim',   'first_name': 'Karim',   'last_name': 'Benali',   'email': 'karim@fitmanage.ma',   'telephone': '0661234567', 'specialites': 'Musculation, Powerlifting', 'experience_annees': 8,  'tarif_horaire': 200.00},
    {'username': 'coach_sara',    'first_name': 'Sara',    'last_name': 'Idrissi',  'email': 'sara@fitmanage.ma',    'telephone': '0662345678', 'specialites': 'Yoga, Pilates, Zumba',     'experience_annees': 5,  'tarif_horaire': 180.00},
    {'username': 'coach_youssef', 'first_name': 'Youssef', 'last_name': 'Alami',    'email': 'youssef@fitmanage.ma', 'telephone': '0663456789', 'specialites': 'Cardio, CrossFit',         'experience_annees': 6,  'tarif_horaire': 190.00},
    {'username': 'coach_fatima',  'first_name': 'Fatima',  'last_name': 'Tahiri',   'email': 'fatima@fitmanage.ma',  'telephone': '0664567890', 'specialites': 'Nutrition, Fitness',       'experience_annees': 4,  'tarif_horaire': 170.00},
]
coachs_users = []
for c in coachs_data:
    user, created = CustomUser.objects.get_or_create(
        username=c['username'],
        defaults={
            'first_name': c['first_name'], 'last_name': c['last_name'],
            'email': c['email'], 'telephone': c['telephone'], 'role': 'coach'
        }
    )
    if created:
        user.set_password('Coach@1234')
        user.save()
    coach, _ = Coach.objects.get_or_create(
        user=user,
        defaults={
            'specialites': c['specialites'],
            'experience_annees': c['experience_annees'],
            'tarif_horaire': c['tarif_horaire'],
            'certifications': 'Certifié BPJEPS / Diplôme Sport'
        }
    )
    coachs_users.append(user)
print(f"✅ {len(coachs_users)} coachs créés (mot de passe : Coach@1234)")

# ─── MEMBRES ─────────────────────────────────────────────────
membres_data = [
    {'username': 'membre_omar',   'first_name': 'Omar',   'last_name': 'Chraibi',  'email': 'omar@email.ma',   'telephone': '0671111111', 'niveau': 'avance',       'naissance': date(1990, 3, 15)},
    {'username': 'membre_nadia',  'first_name': 'Nadia',  'last_name': 'Berrada',  'email': 'nadia@email.ma',  'telephone': '0672222222', 'niveau': 'intermediaire','naissance': date(1995, 7, 22)},
    {'username': 'membre_hamza',  'first_name': 'Hamza',  'last_name': 'Ouazzani', 'email': 'hamza@email.ma',  'telephone': '0673333333', 'niveau': 'debutant',     'naissance': date(2000, 1, 10)},
    {'username': 'membre_rim',    'first_name': 'Rim',    'last_name': 'Bousfiha', 'email': 'rim@email.ma',    'telephone': '0674444444', 'niveau': 'intermediaire','naissance': date(1998, 5, 30)},
    {'username': 'membre_mehdi',  'first_name': 'Mehdi',  'last_name': 'Lahmidi',  'email': 'mehdi@email.ma',  'telephone': '0675555555', 'niveau': 'avance',       'naissance': date(1988, 11, 5)},
    {'username': 'membre_leila',  'first_name': 'Leila',  'last_name': 'Mourad',   'email': 'leila@email.ma',  'telephone': '0676666666', 'niveau': 'debutant',     'naissance': date(2003, 8, 19)},
    {'username': 'membre_adam',   'first_name': 'Adam',   'last_name': 'Hafidi',   'email': 'adam@email.ma',   'telephone': '0677777777', 'niveau': 'intermediaire','naissance': date(1993, 2, 28)},
    {'username': 'membre_hiba',   'first_name': 'Hiba',   'last_name': 'Cherkaoui','email': 'hiba@email.ma',   'telephone': '0678888888', 'niveau': 'avance',       'naissance': date(1991, 9, 14)},
]
membres_users = []
for m in membres_data:
    user, created = CustomUser.objects.get_or_create(
        username=m['username'],
        defaults={
            'first_name': m['first_name'], 'last_name': m['last_name'],
            'email': m['email'], 'telephone': m['telephone'], 'role': 'membre'
        }
    )
    if created:
        user.set_password('Membre@1234')
        user.save()
    membre, _ = Membre.objects.get_or_create(
        user=user,
        defaults={
            'date_naissance':   m['naissance'],
            'niveau_fitness':   m['niveau'],
            'objectifs':        'Perte de poids, Tonification musculaire',
            'abonnement_actif': True
        }
    )
    membres_users.append(user)
print(f"✅ {len(membres_users)} membres créés (mot de passe : Membre@1234)")

# ─── ABONNEMENTS ─────────────────────────────────────────────
today = date.today()
formules_cycle = [formules[0], formules[2], formules[4], formules[1], formules[0],
                  formules[2], formules[1], formules[3]]
for i, user in enumerate(membres_users):
    formule = formules_cycle[i % len(formules_cycle)]
    debut   = today - timedelta(days=random.randint(0, formule.duree_jours // 2))
    fin     = debut + timedelta(days=formule.duree_jours)
    abo, created = Abonnement.objects.get_or_create(
        membre=user, formule=formule,
        defaults={'date_debut': debut, 'date_fin': fin, 'actif': True}
    )
    if created:
        # Paiement associé
        import uuid
        Paiement.objects.get_or_create(
            membre=user,
            montant=formule.prix,
            defaults={
                'methode_paiement': random.choice(['carte', 'especes', 'virement']),
                'statut': 'valide',
                'reference': f"PAY-{uuid.uuid4().hex[:8].upper()}"
            }
        )
print(f"✅ Abonnements & paiements créés pour {len(membres_users)} membres")

# ─── COURS COLLECTIFS ─────────────────────────────────────────
cours_data = [
    {'titre': 'Yoga du Matin',      'coach': coachs_users[1], 'heure': 8,  'duree': 60,  'capacite': 15},
    {'titre': 'Zumba Express',      'coach': coachs_users[1], 'heure': 10, 'duree': 45,  'capacite': 20},
    {'titre': 'Musculation Débu.', 'coach': coachs_users[0], 'heure': 9,  'duree': 90,  'capacite': 12},
    {'titre': 'CrossFit Intense',   'coach': coachs_users[2], 'heure': 18, 'duree': 60,  'capacite': 10},
    {'titre': 'Cardio & Balance',   'coach': coachs_users[2], 'heure': 7,  'duree': 50,  'capacite': 18},
    {'titre': 'Pilates',            'coach': coachs_users[1], 'heure': 11, 'duree': 55,  'capacite': 14},
]
cours_objs = []
for i, c in enumerate(cours_data):
    dt = timezone.now().replace(hour=c['heure'], minute=0, second=0, microsecond=0)
    dt = dt + timedelta(days=i % 7)
    obj, created = CoursCollectif.objects.get_or_create(
        titre=c['titre'], coach=c['coach'],
        defaults={'date_heure': dt, 'duree_minutes': c['duree'], 'capacite_max': c['capacite']}
    )
    cours_objs.append(obj)

# Inscriptions aléatoires
for cours in cours_objs:
    sample_size = min(random.randint(3, 6), len(membres_users))
    for user in random.sample(membres_users, sample_size):
        Reservation.objects.get_or_create(
            membre=user, cours=cours,
            defaults={'statut': 'confirmee'}
        )
print(f"✅ {len(cours_objs)} cours collectifs & réservations créés")

# ─── SUIVI PROGRESSION ────────────────────────────────────────
poids_start = [75, 60, 85, 65, 90, 55, 80, 68]
for i, user in enumerate(membres_users):
    for j in range(4):  # 4 mesures sur 2 mois
        SuiviProgression.objects.get_or_create(
            membre=user,
            coach=coachs_users[i % len(coachs_users)],
            defaults={
                'poids_kg':       poids_start[i] - (j * random.uniform(0.3, 1.2)),
                'tour_taille_cm': 80 - (j * random.uniform(0.2, 0.8)),
                'notes':          f"Séance {j+1} — bonne progression"
            }
        )
print(f"✅ Suivi de progression créé pour {len(membres_users)} membres")

print("\n" + "="*50)
print("🏋️  BASE DE DONNÉES SEEDED AVEC SUCCÈS !")
print("="*50)
print(f"  👤 Admin      : admin / Admin@1234")
print(f"  🏅 Coachs     : coach_karim, coach_sara, coach_youssef, coach_fatima / Coach@1234")
print(f"  👥 Membres    : membre_omar, membre_nadia ... / Membre@1234")
print(f"  💳 Formules   : {FormulaAbonnement.objects.count()} formules")
print(f"  📅 Cours      : {CoursCollectif.objects.count()} cours collectifs")
print(f"  💰 Paiements  : {Paiement.objects.count()} paiements")
print("="*50)
