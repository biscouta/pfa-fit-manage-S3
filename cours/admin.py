from django.contrib import admin
from .models import CoursCollectif, Reservation

class ReservationInline(admin.TabularInline):
    model   = Reservation
    extra   = 0
    fields  = ('membre', 'statut', 'date_reservation')
    readonly_fields = ('date_reservation',)

@admin.register(CoursCollectif)
class CoursCollectifAdmin(admin.ModelAdmin):
    list_display  = ('titre', 'coach', 'date_heure', 'duree_minutes', 'capacite_max')
    list_filter   = ('date_heure',)
    search_fields = ('titre', 'coach__username')
    date_hierarchy = 'date_heure'
    inlines       = [ReservationInline]

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display  = ('membre', 'cours', 'statut', 'date_reservation')
    list_filter   = ('statut',)
    search_fields = ('membre__username', 'cours__titre')
