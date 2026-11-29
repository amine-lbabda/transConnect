from .models import *


class VehiculeDeMonEntrepriseMixin:
    def get_queryset(self):
        return Vehicules.objects.filter(entreprise=self.request.user.entreprise)
