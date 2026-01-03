from django import forms
from .models import Feedback
import re

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['name','email','message']

        def clean_email(self):
            email = self.cleaned_data.get('email')
            if email:
                email=email.lower()
            if not re.search(r'@gmail\.com$', email):
                raise forms.ValidationError('Only Gmail Addresses are allowed.')
            return email