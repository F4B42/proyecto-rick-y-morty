from django.contrib import admin
from core.models import Location, Episode

# Register your models here.
class LocationAdmin(admin.ModelAdmin):
    pass

class EpisodeAdmin(admin.ModelAdmin):
    pass

admin.site.register(Location, LocationAdmin)
admin.site.register(Episode, EpisodeAdmin)