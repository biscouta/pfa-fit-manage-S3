from django.contrib import admin
from .models import Membre

@admin.register(Membre)
class MembreAdmin(admin.ModelAdmin):
    list_display  = ('user', 'niveau_fitness', 'abonnement_actif', 'date_naissance')
    list_filter   = ('niveau_fitness', 'abonnement_actif')
    search_fields = ('user__username', 'user__email', 'user__first_name', 'user__last_name')
    ordering      = ('user__username',)
