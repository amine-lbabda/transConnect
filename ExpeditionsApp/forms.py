import typing

from django import forms

from .models import Expedition


class ExpeditionForm(forms.ModelForm):
    class Meta:
        model = Expedition
        fields: typing.ClassVar = [
            "ville_depart",
            "ville_arrive",
            "poids_kg",
            "date_souhaitte",
            "description",
        ]
