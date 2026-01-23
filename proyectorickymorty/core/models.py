# models.py from core app
from django.db import models

# Create your models here.
class Location(models.Model):
    # fields
    name = models.CharField(
        max_length=50,
        verbose_name="Nombre"
    )
    type = models.CharField(
        max_length=50,
        verbose_name="Tipo"
    )
    dimension = models.CharField(
        max_length=50,
        verbose_name="Dimensión"
    )

    # Relationships
    # ManyToMany
    # Deprecated due to circular dependencies
    #residents = models.ManyToManyField(Character, verbose_name="Personajes", related_name="get_characters_on_location")

    class Meta:
        verbose_name = "ubicación"
        verbose_name_plural = "ubicaciones"
        ordering = ['id']
    
    def __str__(self):
        return self.name

class Episode(models.Model):
    # fields
    name = models.CharField(
        max_length=50,
        verbose_name="Episodio"
    )
    air_date = models.DateField(verbose_name="Fecha de emisión")
    episode = models.CharField(
        max_length=10,
        verbose_name="Código"
    )
    
    # Relationships
    # ManyToMany
    # Deprecated due to circular dependencies
    #characters = models.ManyToManyField(Character, verbose_name="Personajes", related_name="get_characters_on_episode")

    class Meta:
        verbose_name = "episodio"
        verbose_name_plural = "episodios"
        ordering = ['id']
    
    def __str__(self):
        return f"{self.episode} - {self.name}"
