from django.contrib import admin

from .models import departemnt, site, Fonction, Role, Utilisateur

 
@admin.register(departemnt)
class departemntAdmin(admin.ModelAdmin):
    list_display = ("nom", "description")
    search_fields = ("nom",)

@admin.register(site)
class siteAdmin(admin.ModelAdmin):
    list_display = ("nom", "description")
    search_fields = ("nom",)

@admin.register(Fonction)
class FonctionAdmin(admin.ModelAdmin):
    list_display = ("nom", "description", "site")
    search_fields = ("nom",)
    list_filter = ("site",)

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ("nom", "description")
    search_fields = ("nom",)

@admin.register(Utilisateur)
class UtilisateurAdmin(admin.ModelAdmin):
    list_display = ("email", "full_name", "role", "is_active", "is_staff", "date_joined")
    list_filter = ("role", "is_active", "is_staff")
    search_fields = ("email", "full_name")
    ordering = ("email",)
    fieldsets = (
        (None, {"fields": ("username", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name", "email", "photo", "date_naissance", "adresse", "telephone", "fonction", "volume_horaire", "taux_horaire", "planning")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions", "role")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )
    def full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    full_name.short_description = "Full Name"   
