from django.forms import ModelForm
from .models import Equipo

class Equipo_Form(ModelForm):
    class Meta:
        model = Equipo
        fields = ['nombre', 'ciudad', 'estadio', 'fundacion', 'entrenador']