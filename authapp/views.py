from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Utilisateur, LogsConnexion
from pointages_employer.models import *  # Importer les modèles de pointage si nécessaire

def connexion(request):
    """
    Vue pour gérer la connexion des utilisateurs.
    """
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()

        if not email or not password:
            messages.error(request, "Veuillez remplir tous les champs.")
            return render(request, 'pages/connexion.html')

        try:
            user = Utilisateur.objects.get(email=email)
            
            if user.check_password(password):
                if user.is_active and user.actif_user:
                    login(request, user)

                    # Enregistrer le log de connexion
                    LogsConnexion.objects.create(
                        email=email,
                        nom=user.last_name,
                        prenom=user.first_name,
                        statut='réussi',
                        role_tente=user.role
                    )

                    return redirect('authapp:dashboard')
                else:
                    LogsConnexion.objects.create(
                        email=email,
                        statut='échoué',
                        raison='Compte inactif'
                    )
                    messages.error(request, "Votre compte est inactif. Veuillez contacter un administrateur.")
            else:
                LogsConnexion.objects.create(
                    email=email,
                    statut='échoué',
                    raison='Mot de passe incorrect'
                )
                messages.error(request, "Identifiants invalides. Veuillez réessayer.")
        except Utilisateur.DoesNotExist:
            LogsConnexion.objects.create(
                email=email,
                statut='échoué',
                raison='Utilisateur non trouvé'
            )
            messages.error(request, "Identifiants invalides. Veuillez réessayer.")
    
    return render(request, 'pages/connexion.html')


@login_required
def deconnexion(request):
    """
    Vue pour gérer la déconnexion des utilisateurs.
    """
    logout(request)
    messages.info(request, "Vous avez été déconnecté avec succès.")
    return redirect('index')


@login_required
def dashboard(request):
    """
    Vue du tableau de bord après connexion.
    """
    utilisateur = request.user

    # Ajouter ici les données pour le dashboard
    context = {
        'utilisateur': utilisateur,
        # Exemple : statistiques de pointage
        # 'pointages': Pointage.objects.filter(utilisateur=utilisateur)
    }

    return render(request, 'pages/dashboard.html', context)