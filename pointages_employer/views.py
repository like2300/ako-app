import datetime
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Pointage, Rapport
from authapp.models import Utilisateur

def index(request):
    return render(request, 'pages/index.html')

def contact(request):
    if request.method == 'POST':
        # Récupérer les données du formulaire
        full_name = request.POST.get('fullName', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('mobileNumber', '')
        department = request.POST.get('courses', '')
        message = request.POST.get('message', '')
        
        # Construire le message
        subject = f"Contact Form Submission from {full_name}"
        email_message = f"""
        Nouveau message de contact:
        
        Nom: {full_name}
        Email: {email}
        Téléphone: {phone}
        Département: {department}
        Message: {message}
        """
        
        try:
            # Envoyer l'email
            send_mail(
                subject,
                email_message,
                settings.DEFAULT_FROM_EMAIL,
                [settings.CONTACT_EMAIL],  # Email du destinataire
                fail_silently=False,
            )
            messages.success(request, 'Votre message a été envoyé avec succès!')
        except Exception as e:
            messages.error(request, 'Une erreur est survenue lors de l\'envoi du message. Veuillez réessayer.')
            
        return redirect('contact')
    
    return render(request, 'pages/contact.html')

@login_required
def dashboard(request):
    """
    Vue du tableau de bord après connexion.
    """
    # Récupérer les informations de l'utilisateur connecté
    utilisateur = request.user
    
    # Récupérer les statistiques de pointage
    total_employes = Utilisateur.objects.count()
    presents_aujourd_hui = Pointage.objects.filter(date=datetime.date.today(), statut='present').count()
    retards_aujourd_hui = Pointage.objects.filter(date=datetime.date.today(), statut='retard').count()
    absents_aujourd_hui = Pointage.objects.filter(date=datetime.date.today(), statut='absent').count()
    
    # Récupérer les derniers pointages
    derniers_pointages = Pointage.objects.select_related('employe').order_by('-created_at')[:5]
    
    # Récupérer les employés
    employes = Utilisateur.objects.all()[:5]
    
    context = {
        'utilisateur': utilisateur,
        'total_employes': total_employes,
        'presents_aujourd_hui': presents_aujourd_hui,
        'retards_aujourd_hui': retards_aujourd_hui,
        'absents_aujourd_hui': absents_aujourd_hui,
        'derniers_pointages': derniers_pointages,
        'employes': employes,
    }
    
    return render(request, 'pages/dashboard.html', context)