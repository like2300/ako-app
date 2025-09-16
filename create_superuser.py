import os
import django

# Configuration de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ako_groupe.settings')
django.setup()

from authapp.models import Utilisateur

# Création d'un superutilisateur
superuser = Utilisateur.objects.create_superuser(
    username='admin',
    email='admin@example.com',
    password='admin123',
    first_name='Admin',
    last_name='User'
)

print(f"Superutilisateur créé : {superuser.email}")