from django.contrib import admin
from .models import FormulaAbonnement, Abonnement

@admin.register(FormulaAbonnement)
class FormulaAbonnementAdmin(admin.ModelAdmin):
    list_display  = ('nom', 'type_formule', 'prix', 'duree_jours')
    list_filter   = ('type_formule',)
    search_fields = ('nom',)

@admin.register(Abonnement)
class AbonnementAdmin(admin.ModelAdmin):
    list_display  = ('membre', 'formule', 'date_debut', 'date_fin', 'actif', 'date_creation')
    list_filter   = ('actif', 'formule__type_formule')
    search_fields = ('membre__username', 'membre__email', 'formule__nom')
    date_hierarchy = 'date_debut'
    ordering      = ('-date_creation',)
