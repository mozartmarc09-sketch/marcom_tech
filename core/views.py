from django.shortcuts import render


def home(request):
    return render(request, 'nos_activites.html')


def dirigeants(request):
    return render(request, 'nos_dirigeants.html')


def activites(request):
    return render(request, 'nos_activites.html')