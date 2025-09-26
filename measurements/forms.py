from django import forms
from .models import Measurement

class MeasurementForm(forms.ModelForm):
    class Meta:
        model = Measurement
        fields = [
            'variable',
            'value',
            'unit',
            'place',
            #'dateTime',
        ]

        labels = {
            'variable' : 'Producto',
            'value' : 'Cantidad',
            'unit' : 'Unidad',
            'place' : 'Bodega',
            #'dateTime' : 'Date Time',
        }
