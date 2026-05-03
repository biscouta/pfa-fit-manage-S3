from django.contrib import admin
from .models import Reporting

@admin.register(Reporting)
class ReportingAdmin(admin.ModelAdmin):
    list_display   = ('titre', 'type_rapport', 'auteur', 'date_creation')
    list_filter    = ('type_rapport',)
    search_fields  = ('titre', 'auteur__username')
    date_hierarchy = 'date_creation'
    ordering       = ('-date_creation',)
    readonly_fields = ('date_creation',)
