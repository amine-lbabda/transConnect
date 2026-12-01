from rest_framework import permissions


class IsChargeur(permissions.BasePermission):
    message = "Réservé aux chargeurs"

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role == "chargeur"
        )


class IsOwnerEntrepriseOrAdmin(permissions.BasePermission):
    message = "Vous n'êtes pas propriétaire de cette resource"

    def has_object_permission(self, request, view, obj):
        return bool(
            request.user.role == "administrateur"
            and request.user.is_authenticated
            and getattr(request.user, "Entreprise", None) == obj.entreprise
        )
