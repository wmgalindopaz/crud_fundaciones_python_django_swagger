from django.contrib import admin
from .models import Fundacion, Localidad, Usuario

# Register your models here.
admin.site.register(Fundacion)
admin.site.register(Localidad)
admin.site.register(Usuario)