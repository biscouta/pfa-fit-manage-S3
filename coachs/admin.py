from django.contrib import admin
from .models import Coach

@admin.register(Coach)
class CoachAdmin(admin.ModelAdmin):
    list_display  = ('user', 'specialites', 'experience_annees', 'tarif_horaire')
    list_filter   = ('experience_annees',)
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'specialites')
    ordering      = ('user__last_name',)
