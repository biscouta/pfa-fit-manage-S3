# recommandation/ia_engine.py
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from cours.models import Reservation
from django.conf import settings

def recommander_programmes(membre_id):
    """Filtrage collaboratif : recommande des cours basés sur les membres similaires."""
    reservations = Reservation.objects.filter(statut='confirmee').values('membre_id', 'cours_id')
    df = pd.DataFrame(list(reservations))

    if df.empty or membre_id not in df['membre_id'].values:
        return []

    # Matrice membre x cours
    matrice = df.pivot_table(index='membre_id', columns='cours_id', aggfunc=len, fill_value=0)
    similarites = cosine_similarity(matrice)
    sim_df = pd.DataFrame(similarites, index=matrice.index, columns=matrice.index)

    # Membres les plus similaires
    membres_similaires = sim_df[membre_id].sort_values(ascending=False)[1:6].index
    cours_similaires = df[df['membre_id'].isin(membres_similaires)]['cours_id'].unique()
    cours_deja_pris = df[df['membre_id'] == membre_id]['cours_id'].values

    return [c for c in cours_similaires if c not in cours_deja_pris]