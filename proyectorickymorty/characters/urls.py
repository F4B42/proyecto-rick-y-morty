from django.urls import path
from .views import CharacterListView, CharacterDetailView, CharacterDeleteView, CharacterUpdateView, CharacterCreateView


urlpatterns = [
    path('', CharacterListView.as_view(), name='home'),
]


urlpatterns = [
    # Main view (character list)
    path('', CharacterListView.as_view(), name='home'),

    # specific character details (ex: /character/1/)
    path('character/<int:pk>/<slug:slug>', CharacterDetailView.as_view(), name='character'),

    # character delete (ej: /character/1/delete/)
    path('character/<int:pk>/delete/', CharacterDeleteView.as_view(), name='character_delete'),

    # Edición de un personaje (ej: /character/1/edit/)
    path('character/<int:pk>/edit/', CharacterUpdateView.as_view(), name='character_update'),

    # Creación de un personaje
    path('character/create/', CharacterCreateView.as_view(), name='character_create'),
]