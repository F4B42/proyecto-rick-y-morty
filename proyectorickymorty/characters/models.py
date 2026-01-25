# models.py from characters app
from django.db import models
from core.models import Location, Episode

# Create your models here.
class Character (models.Model):
    STATUS_CHOICES = (
        ("A", "Vivo"),
        ("D", "Muerto"),
        ("u", "desconocido")
    )
    GENDER_CHOICES = (
        ("F", "Femenino"),
        ("M", "Masculino"),
        ("G", "Sin Género"),
        ("u", "desconocido")
    )
    
    name = models.CharField(
        max_length=100,
        verbose_name="Nombre"
    )
    status = models.CharField(
        max_length=1,
        choices=STATUS_CHOICES,
        verbose_name="Estatus"
    )
    species = models.CharField(
        max_length=50,
        verbose_name="Especie"
    )
    # this was type but it is a reserved word in python
    subspecies = models.CharField(
        max_length=50,
        verbose_name="Subespecie",
        blank=True,
        null=True
    )
    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES,
        verbose_name="Género"
    )
    image = models.URLField(
        max_length=250,
        verbose_name="Imagen",
        blank=True,
        null=True
    )

    # Auxiliaries
    api_id = models.IntegerField(
        verbose_name="ID en la API",
        editable=False,
        null=True,
        blank=True
    )

    # Relationships
    # ManyToOne
    origin = models.ForeignKey(
        Location,
        verbose_name="Origen",
        on_delete=models.SET_NULL,
        null=True,
        related_name="get_characters_from_location"
    )
    location = models.ForeignKey(
        Location,
        verbose_name="Ubicación",
        on_delete=models.SET_NULL,
        null=True,
        related_name="get_characters_on_location"
    )
    # ManyToMany
    episodes = models.ManyToManyField(
        Episode,
        verbose_name="Episodios",
        related_name="get_characters_on_episode"
    )


    class Meta:
        verbose_name = "personaje"
        verbose_name_plural = "personajes"
        ordering = ['id']
    
    def __str__(self):
        return self.name
