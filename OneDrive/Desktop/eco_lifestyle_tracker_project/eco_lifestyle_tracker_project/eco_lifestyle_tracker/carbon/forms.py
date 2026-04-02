from django import forms
from .models import CarbonLog

class CarbonLogForm(forms.ModelForm):
    class Meta:
        model = CarbonLog
        fields = ["date", "transport_mode", "transport_km", "electricity_units", "waste_level", "food_type"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }
