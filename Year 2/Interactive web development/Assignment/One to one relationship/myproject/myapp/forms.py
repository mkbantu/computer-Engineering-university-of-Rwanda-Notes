from django import forms
from .models import Profile
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["bio", "location", "birth_date"]
        widgets = {
        # shows a calendar picker instead of a plain text box
        "birth_date": forms.DateInput(attrs={"type": "date"}),
        }