from django.contrib import admin
from .models import Paiement

@admin.register(Paiement)
class PaiementAdmin(admin.ModelAdmin):
    list_display   = ('reference', 'membre', 'montant', 'methode_paiement', 'statut', 'date_paiement')
    list_filter    = ('statut', 'methode_paiement')
    search_fields  = ('reference', 'membre__username', 'membre__email')
    date_hierarchy = 'date_paiement'
    ordering       = ('-date_paiement',)
    readonly_fields = ('date_paiement',)
