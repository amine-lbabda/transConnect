from django.urls import path

from .views import *

app_name = "expeditions"
urlpatterns = [
    path("", ListViewExpedition.as_view(), name="liste"),
    path("<str:reference>", ExpeditionDetailView.as_view(), name="details_expedition"),
    path("create/", ExpeditionsCreateView.as_view(), name="create"),
    path("", ExpeditionsListView.as_view(), name="liste"),
    path("update/<int:pk>/", ExpeditionsUpdateView.as_view(), name="update"),
    path("delete/<int:pk>/", ExpeditionsDeleteView.as_view(), name="delete"),
]
