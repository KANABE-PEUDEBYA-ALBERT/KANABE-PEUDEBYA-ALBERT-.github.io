from django.shortcuts import render


def accueil(request):
    """Page d'accueil : les étapes de création du site avec Django."""
    contexte = {"auteurs": "KANABE Peudebya et KOUAME Gloria"}
    return render(request, "carnet/index.html", contexte)
