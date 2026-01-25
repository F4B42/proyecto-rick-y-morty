from django.contrib import admin
from characters.models import Character

# Register your models here.
class CharacterAdmin(admin.ModelAdmin):
    pass

admin.site.register(Character, CharacterAdmin)