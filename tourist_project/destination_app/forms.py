from django import forms

from destination_app.models import Destination


class DestinationForm(forms.ModelForm):
    class Meta:
        model = Destination
        fields='__all__'