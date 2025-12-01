from django.forms import ModelForm
from . models import car

class carform(ModelForm):
    class Meta:
        model=car
        fields='__all__'