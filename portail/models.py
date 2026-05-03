from django.db import models
from django.conf import settings

class Portail(models.Model):
    titre = models.CharField(max_length=200)
    contenu = models.TextField()
    auteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date_publication = models.DateTimeField(auto_now_add=True)
    categorie = models.CharField(max_length=50, choices=[
        ('annonce', 'Annonce'),
        ('conseil', 'Conseil'),
        ('actualite', 'Actualité'),
        ('promotion', 'Promotion'),
    ])
    est_publie = models.BooleanField(default=False)

    def __str__(self):
        return self.titre
