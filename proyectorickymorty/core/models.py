# models.py from core app
from django.db import models

# Create your models here.
class Location(models.Model):
    # fields
    name = models.CharField(
        max_length=50,
        verbose_name="Nombre"
    )
    # Before this was type but it was changed to location_type to avoid using the reserved word type
    location_type = models.CharField(
        max_length=50,
        verbose_name="Tipo"
    )
    dimension = models.CharField(
        max_length=50,
        verbose_name="Dimensión"
    )

    # Auxiliaries
    api_id = models.IntegerField(
        verbose_name="ID en la API",
        editable=False,
        null=True,
        blank=True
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
    episode_code = models.CharField(
        max_length=10,
        verbose_name="Código"
    )
    
    # Auxiliaries
    api_id = models.IntegerField(
        verbose_name="ID en la API",
        editable=False,
        null=True,
        blank=True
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
        return f"{self.episode_code} - {self.name}"
