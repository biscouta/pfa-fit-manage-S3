from django.contrib import admin
from .models import SuiviProgression

@admin.register(SuiviProgression)
class SuiviProgressionAdmin(admin.ModelAdmin):
    list_display   = ('membre', 'coach', 'date', 'poids_kg', 'tour_taille_cm')
    list_filter    = ('date',)
    search_fields  = ('membre__username', 'coach__username')
    date_hierarchy = 'date'
    ordering       = ('-date',)
    readonly_fields = ('date',)
