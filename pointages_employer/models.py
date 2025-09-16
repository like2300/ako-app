from django.db import models
from authapp.models import Utilisateur

class Pointage(models.Model):
    """
    Modèle pour gérer les pointages des employés.
    """
    STATUT_CHOICES = [
        ('present', 'Présent'),
        ('absent', 'Absent'),
        ('retard', 'En retard'),
        ('conge', 'Congé'),
    ]
    
    employe = models.ForeignKey(Utilisateur, on_delete=models.CASCADE, related_name='pointages')
    date = models.DateField()
    heure_arrivee = models.TimeField(null=True, blank=True)
    heure_depart = models.TimeField(null=True, blank=True)
    statut = models.CharField(max_length=10, choices=STATUT_CHOICES, default='present')
    commentaire = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('employe', 'date')
        ordering = ['-date', '-heure_arrivee']
    
    def __str__(self):
        return f"{self.employe} - {self.date} - {self.statut}"

class Rapport(models.Model):
    """
    Modèle pour générer des rapports sur les performances des employés.
    """
    employe = models.ForeignKey(Utilisateur, on_delete=models.CASCADE, related_name='rapports')
    periode_debut = models.DateField()
    periode_fin = models.DateField()
    heures_travaillees = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)
    retards = models.IntegerField(default=0)
    absences = models.IntegerField(default=0)
    commentaire = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Rapport {self.employe} - {self.periode_debut} à {self.periode_fin}"