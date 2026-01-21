from django import forms
from .models import Deadline

class DeadLineForm(forms.ModelForm):
    class Meta:
        model = Deadline
        fields = ['title', 'subject', 'due_date']
        widgets = {
            'due_date': forms.DateTimeInput(attrs={'type': 'datetime-local'})
        }