# models/auth.py
from django.db import models
from django.contrib.auth.models import AbstractUser

class departemnt(models.Model):
    """
    Classe pour gérer les départements de l'application.
    """
    nom = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nom


class site(models.Model):
    """
    Classe pour gérer les sites de l'application.
    """
    nom = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nom

class Fonction(models.Model):
    """
    Classe pour gérer les fonctions de l'application.
    """
    nom = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)
    site = models.ForeignKey(site, on_delete=models.SET_NULL, null=True, blank=True)
    departement = models.ForeignKey(departemnt, on_delete=models.SET_NULL, null=True, blank=True)
    def __str__(self):
        return self.nom


class Role(models.Model):
    """
    Classe pour gérer les rôles dynamiques de l'application.
    """
    nom = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nom

class Utilisateur(AbstractUser):
    """
    Utilisateur personnalisé pour l'authentification.
    """
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, blank=True)
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)
    date_naissance = models.DateField(blank=True, null=True)
    fonction = models.ForeignKey(Fonction, on_delete=models.SET_NULL, null=True, blank=True)
    volume_horaire = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)
    actif_user = models.BooleanField(default=True)
    date_save = models.DateTimeField(auto_now_add=True)
    adresse = models.CharField(max_length=255, blank=True, null=True)
    telephone = models.CharField(max_length=20, blank=True, null=True)
    heures_travail = models.TextField(blank=True, null=True)
    taux_horaire = models.IntegerField(default=5000)
    planning = models.JSONField(default=list) 

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"


class LogsConnexion(models.Model):
    """
    Historique des connexions des utilisateurs.
    """
    STATUT_CHOICES = [
        ('réussi', 'Réussi'),
        ('échoué', 'Échoué'),
    ]

    email = models.EmailField(blank=True, null=True)
    nom = models.CharField(max_length=50, blank=True, null=True)
    prenom = models.CharField(max_length=50, blank=True, null=True)
    date_connexion = models.DateTimeField(auto_now_add=True)
    ip = models.CharField(max_length=45, blank=True, null=True)
    user_agent = models.CharField(max_length=255, blank=True, null=True)
    statut = models.CharField(max_length=10, choices=STATUT_CHOICES)
    raison = models.CharField(max_length=255, blank=True, null=True)
    role_tente = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.email} - {self.date_connexion} - {self.statut}"