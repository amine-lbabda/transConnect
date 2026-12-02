from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from ExpeditionsApp.serializers import ExpeditionSerializer

from .models import Expedition
from .permissions import *


class ExpeditionViewSet(viewsets.ModelViewSet):
    queryset = Expedition.objects.all()
    serializer_class = ExpeditionSerializer

    def get_permissions(self):
        if self.action == "create":
            return [IsAuthenticated(), IsChargeur()]
        elif (
            self.action == "update"
            or self.action == "partial_update"
            or self.action == "destroy"
        ):
            return [IsAuthenticated(), IsOwnerEntrepriseOrAdmin()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(entreprise=self.request.user.Entreprise)
