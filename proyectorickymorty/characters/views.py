from django.shortcuts import render, redirect
from .models import Character
from .services import load_characters

# Create your views here.
def home(request):
    if request.method == "POST":
        load_characters()
        return redirect('home')
    characters = Character.objects.all()
    return render(request, "characters/home.html", {'characters':characters})