from django.db import models
from django.conf import settings

class Paiement(models.Model):
    membre = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    date_paiement = models.DateTimeField(auto_now_add=True)
    methode_paiement = models.CharField(max_length=50, choices=[
        ('carte', 'Carte bancaire'),
        ('especes', 'Espèces'),
        ('virement', 'Virement'),
        ('cheque', 'Chèque'),
    ])
    statut = models.CharField(max_length=20, choices=[
        ('en_attente', 'En attente'),
        ('valide', 'Validé'),
        ('refuse', 'Refusé'),
    ], default='en_attente')
    reference = models.CharField(max_length=100, unique=True, blank=True)

    def __str__(self):
        return f"Paiement {self.reference} - {self.membre.username}"
