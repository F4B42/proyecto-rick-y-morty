from django.views.generic import ListView, DetailView, UpdateView, DeleteView, CreateView
from django.shortcuts import redirect#, render
from django.urls import reverse_lazy
from django.utils.text import slugify
from django import forms
from .models import Character
from .services import load_characters

# codigo para mensajes
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages

class CharacterListView(ListView):
    model = Character
    template_name = "characters/home.html"
    context_object_name = "characters"

    def post(self, request, *args, **kwargs):
        load_characters()
        return redirect('home')

class CharacterDetailView(DetailView):
    model = Character
    template_name = "characters/character_detail.html"
    context_object_name = "character"

class CharacterDeleteView(DeleteView):
    model = Character
    template_name = "characters/character_confirm_delete.html"
    success_url = reverse_lazy('home')

    def post(self, request, *args, **kwargs):
        # Lanzamos el mensaje justo antes de que el objeto desaparezca
        messages.error(request, "Sujeto eliminado del registro multiversal")
        return super().post(request, *args, **kwargs)

class CharacterUpdateView(SuccessMessageMixin, UpdateView):
    model = Character
    template_name = "characters/character_form.html"

    # What fields may be modified
    fields = ['name', 'status', 'species', 'subspecies', 'gender', 'image_file', 'origin', 'location']
    
    success_message = "¡ADN modificado correctamente!"

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # change the widget ClearableFileInput (default) to FileInput (simple)
        form.fields['image_file'].widget = forms.FileInput(attrs={
            'class': 'form-control-file'
        })
        return form
    
    # redirect to character detail
    def get_success_url(self):
        return reverse_lazy('character', kwargs={
            'pk': self.object.pk,
            'slug': slugify(self.object.name)
        })

class CharacterCreateView(SuccessMessageMixin, CreateView):
    model = Character
    template_name = "characters/character_form.html"
    
    # What fields may be modified
    fields = ['name', 'status', 'species', 'subspecies', 'gender', 'image_file', 'origin', 'location']
    
    success_message = "¡Sujeto registrado exitosamente en la base de datos!"

    # redirect to character detail
    def get_success_url(self):
        return reverse_lazy('character', kwargs={
            'pk': self.object.pk,
            'slug': slugify(self.object.name)
        })
