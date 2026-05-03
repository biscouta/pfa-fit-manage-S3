# FitManage — Espaces Membre & Coach + Planning des Cours

## Description

Ajout de trois espaces dédiés au projet FitManage Django :

1. **Planning collectif** — page publique (authentifiée) listant tous les cours collectifs avec réservation en un clic et gestion de la liste d'attente.  
2. **Espace Membre** — tableau de bord pour le membre : historique, réservations, suivi de progression (poids, tour de taille, notes), cours à venir.  
3. **Espace Coach** — tableau de bord pour le coach : gestion de ses séances, ajout de notes de progression sur ses élèves, vue des performances.

---

## Architecture technique

### Modèles existants (réutilisés)
| Modèle | App | Champs clés |
|---|---|---|
| `CustomUser` | `accounts` | `role` (admin/coach/membre/gestionnaire) |
| `Membre` | `membres` | `user`, `niveau_fitness`, `objectifs` |
| `Coach` | `coachs` | `user`, `specialites`, `tarif_horaire` |
| `CoursCollectif` | `cours` | `titre`, `coach`, `date_heure`, `capacite_max` |
| `Reservation` | `cours` | `membre`, `cours`, `statut` |
| `SuiviProgression` | `progression` | `membre`, `coach`, `date`, `poids_kg`, `tour_taille_cm`, `notes` |

### Nouveaux modèles
- **`SeanceCoach`** (dans `coachs`) — séance individuelle planifiée entre un coach et un membre (date, durée, description, statut).

---

## Proposed Changes

### 1. Modèle — `coachs/models.py`
#### [MODIFY] [models.py](file:///c:/Users/hp/Desktop/fitmanage/coachs/models.py)
Ajout du modèle `SeanceCoach` pour les séances individuelles.

---

### 2. Migrations
#### [MODIFY] Migrations `coachs` & `progression`
Création des nouvelles migrations pour `SeanceCoach`.

---

### 3. Views — Planning des cours (`cours/views.py`)
#### [MODIFY] [views.py](file:///c:/Users/hp/Desktop/fitmanage/cours/views.py)
Ajout des vues Django (non-API) :
- `planning_cours` — liste de tous les cours collectifs à venir.
- `reserver_cours` — POST : réservation / annulation d'un cours.

---

### 4. Views — Espace Membre (`membres/views.py`)
#### [MODIFY] [views.py](file:///c:/Users/hp/Desktop/fitmanage/membres/views.py)
- `espace_membre` — tableau de bord membre (cours à venir, historique, progression).

---

### 5. Views — Espace Coach (`coachs/views.py`)
#### [MODIFY] [views.py](file:///c:/Users/hp/Desktop/fitmanage/coachs/views.py)
- `espace_coach` — tableau de bord coach (mes cours, mes élèves, ajout de progression).
- `ajouter_progression` — POST : ajout d'une fiche de progression pour un élève.

---

### 6. URLs
#### [MODIFY] [urls.py](file:///c:/Users/hp/Desktop/fitmanage/fitmanage_project/urls.py)
Ajout des URLs :
- `/planning/` → `planning_cours`
- `/planning/reserver/<id>/` → `reserver_cours`
- `/espace-membre/` → `espace_membre`
- `/espace-coach/` → `espace_coach`
- `/espace-coach/progression/ajouter/` → `ajouter_progression`

---

### 7. Templates HTML

#### [NEW] `templates/cours/planning.html`
Page planning — cards de cours avec timer, places disponibles, bouton réserver.

#### [NEW] `templates/membres/espace_membre.html`
Dashboard membre — 4 sections : stats rapides, cours à venir, historique des réservations, graphique de progression.

#### [NEW] `templates/coachs/espace_coach.html`
Dashboard coach — 3 sections : mes cours collectifs, mes élèves inscrits, formulaire d'ajout de progression.

---

### 8. CSS — `static/css/main.css`
#### [MODIFY] [main.css](file:///c:/Users/hp/Desktop/fitmanage/static/css/main.css)
Ajout des composants visuels :
- Cards de cours avec badge de statut (places dispo / complet / liste d'attente)
- Dashboard grids pour membre et coach
- Barres de progression animées
- Timeline d'historique

---

### 9. Navbar — `templates/base.html`
#### [MODIFY] [base.html](file:///c:/Users/hp/Desktop/fitmanage/templates/base.html)
Ajout des liens contextuels selon le rôle :
- Membre → lien vers `/espace-membre/`
- Coach → lien vers `/espace-coach/`
- Tous → lien vers `/planning/`

---

## Verification Plan

### Tests manuels
1. Se connecter avec un compte `membre` → accès à l'espace membre.
2. Se connecter avec un compte `coach` → accès à l'espace coach.
3. Réserver un cours → statut `confirmee` ou `attente` selon capacité.
4. Coach ajoute une progression → apparaît dans l'historique du membre.
5. Accès interdit testé : un membre ne peut pas accéder à l'espace coach.

### Serveur dev
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
