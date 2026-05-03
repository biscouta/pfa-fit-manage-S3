import os
import django
import random
from datetime import timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fitmanage_project.settings')
django.setup()

from django.utils import timezone
from accounts.models import CustomUser
from cours.models import CoursCollectif, Reservation
from membres.models import Membre

print("Demarrage du seed specifique pour l'IA de recommandations...")

# 1. Vérifier qu'on a des membres et des coachs
membres_users = list(CustomUser.objects.filter(role='membre'))
coachs_users = list(CustomUser.objects.filter(role='coach'))

if not membres_users or not coachs_users:
    print("Erreur : Il manque des membres ou des coachs. Veuillez d'abord executer seed_data.py.")
    exit(1)

# 2. Créer une longue liste de titres de cours
titres = [
    "Yoga Débutant", "Yoga Vinyasa", "Yoga Ashtanga", "Pilates Core", "Pilates Avancé",
    "Zumba Cardio", "Zumba Latino", "BodyPump", "BodyCombat", "BodyBalance",
    "CrossFit WOD 1", "CrossFit WOD 2", "CrossFit Initiation", "HIIT 30min", "HIIT Extreme",
    "Musculation Poids du Corps", "Musculation Haltères", "Stretching & Mobilité", "Boxe Fitness", "Kickboxing",
    "Spinning Endurance", "Spinning Sprint", "AquaGym", "AquaBike", "Bootcamp Plein Air"
]

# 3. Créer des dizaines de cours (historique passé et à venir)
now = timezone.now()
nouveaux_cours = []

for i in range(50):
    titre = random.choice(titres)
    coach = random.choice(coachs_users)
    
    # Répartir les dates entre -30 jours (historique) et +15 jours (à venir)
    jours_offset = random.randint(-30, 15)
    heure = random.randint(7, 20)
    
    dt = now + timedelta(days=jours_offset)
    dt = dt.replace(hour=heure, minute=0, second=0, microsecond=0)
    
    cours = CoursCollectif.objects.create(
        titre=f"{titre} - Session {i}",
        coach=coach,
        date_heure=dt,
        duree_minutes=random.choice([45, 60, 90]),
        capacite_max=random.randint(10, 30)
    )
    nouveaux_cours.append(cours)

print(f"{len(nouveaux_cours)} cours generes.")

# 4. Simuler des comportements de membres (Clusters)
# On va créer des corrélations :
# Groupe 1 (Yoga/Pilates)
groupe_zen = membres_users[:len(membres_users)//2]
# Groupe 2 (Cardio/HIIT/CrossFit)
groupe_cardio = membres_users[len(membres_users)//2:]

reservations_creees = 0

for cours in nouveaux_cours:
    # Déterminer si le cours est plutôt Zen ou Cardio
    is_zen = "Yoga" in cours.titre or "Pilates" in cours.titre or "Stretching" in cours.titre
    
    if is_zen:
        participants_potentiels = groupe_zen + random.sample(groupe_cardio, len(groupe_cardio)//3)
    else:
        participants_potentiels = groupe_cardio + random.sample(groupe_zen, len(groupe_zen)//3)
    
    # Prendre un sous-ensemble aléatoire des participants potentiels
    nb_participants = random.randint(2, min(8, len(participants_potentiels)))
    participants_finaux = random.sample(participants_potentiels, nb_participants)
    
    for user in participants_finaux:
        # Éviter les doublons
        res, created = Reservation.objects.get_or_create(
            membre=user,
            cours=cours,
            defaults={'statut': 'confirmee'}
        )
        if created:
            reservations_creees += 1

print(f"{reservations_creees} reservations generees pour enrichir l'IA.")
print("Seed de recommandations termine avec succes ! L'IA aura de la matiere pour proposer de bons resultats.")
