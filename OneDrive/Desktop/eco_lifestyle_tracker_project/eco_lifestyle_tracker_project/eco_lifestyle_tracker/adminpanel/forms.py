from django import forms
from .models import Tip, Badge
from challenges.models import Challenge

_input = {
    "class": "admin-field",
    "autocomplete": "off",
}
_textarea = {**_input, "rows": 3}
_check = {"class": "form-check-input admin-check"}


class TipForm(forms.ModelForm):
    class Meta:
        model = Tip
        fields = ["text", "is_active"]
        widgets = {
            "text": forms.Textarea(attrs={**_textarea, "placeholder": "Write an eco-friendly tip…"}),
            "is_active": forms.CheckboxInput(attrs=_check),
        }


class BadgeForm(forms.ModelForm):
    class Meta:
        model = Badge
        fields = ["name", "score_required"]
        widgets = {
            "name": forms.TextInput(attrs={**_input, "placeholder": "e.g. Eco Warrior"}),
            "score_required": forms.NumberInput(attrs={**_input, "placeholder": "e.g. 500"}),
        }


class ChallengeForm(forms.ModelForm):
    class Meta:
        model = Challenge
        fields = ["title", "description", "points", "is_active"]
        widgets = {
            "title": forms.TextInput(attrs={**_input, "placeholder": "e.g. Use public transport today"}),
            "description": forms.Textarea(attrs={**_textarea, "placeholder": "Describe the challenge…"}),
            "points": forms.NumberInput(attrs={**_input, "placeholder": "e.g. 10"}),
            "is_active": forms.CheckboxInput(attrs=_check),
        }
