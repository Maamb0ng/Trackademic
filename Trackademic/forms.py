from django import forms
from .models import Assignment, Subject

class AssignmentForm(forms.ModelForm):
    due_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    
    # Subject dropdown (no UI changes)
    subject = forms.ModelChoiceField(
        queryset=Subject.objects.all(),
        empty_label="Select Subject",
    )

    class Meta:
        model = Assignment
        fields = ['subject', 'title', 'description', 'due_date', 'completed']
