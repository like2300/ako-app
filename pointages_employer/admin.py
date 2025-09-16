from django.contrib import admin
from .models import Pointage, Rapport 



@admin.register(Pointage)
class PointageAdmin(admin.ModelAdmin):
    list_display = ('employe', 'date', 'statut', 'heure_arrivee', 'heure_depart')
    list_filter = ('statut', 'date')
    search_fields = ('employe__first_name', 'employe__last_name')
    date_hierarchy = 'date'

@admin.register(Rapport)
class RapportAdmin(admin.ModelAdmin):
    list_display = ('employe', 'periode_debut', 'periode_fin', 'heures_travaillees', 'retards', 'absences')
    list_filter = ('periode_debut', 'periode_fin')
    search_fields = ('employe__first_name', 'employe__last_name')