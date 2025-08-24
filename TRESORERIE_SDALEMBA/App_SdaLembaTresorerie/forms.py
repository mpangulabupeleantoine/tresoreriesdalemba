from django import forms
from .models import Don

class DonForm(forms.ModelForm):
    class Meta:
        model = Don
        fields = '__all__'
        widgets = {
            'DATE': forms.DateInput(attrs={'type': 'date'}),
            'TOTAL_USD': forms.NumberInput(attrs={'readonly': 'readonly'}),
            'TOTAL_FC': forms.TextInput(attrs={'readonly': 'readonly'}),
        }
