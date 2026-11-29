from django import forms
from .models import CaseReport

class CaseReportForm(forms.ModelForm):
    class Meta:
        model = CaseReport
        fields = ['reporter_name', 'school_name', 'threat_level', 'contact_email', 'details']
        widgets = {
            'reporter_name': forms.TextInput(attrs={
                'placeholder': 'e.g., Concerned Parent', 'required': True
            }),
            'school_name': forms.TextInput(attrs={
                'placeholder': 'e.g., Hanlim High School', 'required': True
            }),
            'contact_email': forms.EmailInput(attrs={
                'placeholder': 'you@example.com'
            }),
            'details': forms.Textarea(attrs={
                'placeholder': 'Describe what’s happening…',
                'required': True, 'rows': 5
            }),
        }

    def clean_details(self):
        details = self.cleaned_data.get('details', '').strip()
        if len(details) < 20:
            raise forms.ValidationError("Please provide at least 20 characters of detail.")
        return details