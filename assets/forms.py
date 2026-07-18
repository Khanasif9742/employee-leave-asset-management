from django import forms
from .models import AssetRequest


class AssetRequestForm(forms.ModelForm):

    class Meta:
        model = AssetRequest

        fields = [
            "employee",
            "asset_type",
            "reason",
        ]