from django import forms
from .models import Reference, Project

class ReferenceForm(forms.ModelForm):
    class Meta:
        model = Reference
        fields = ['title', 'author', 'year', 'ref_type', 'doi', 'pages', 'file']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'w-full p-2 border rounded'}),
            'author': forms.TextInput(attrs={'class': 'w-full p-2 border rounded'}),
            'year': forms.NumberInput(attrs={'class': 'w-full p-2 border rounded'}),
            'ref_type': forms.Select(attrs={'class': 'w-full p-2 border rounded'}),
            'doi': forms.TextInput(attrs={'class': 'w-full p-2 border rounded'}),
            'pages': forms.TextInput(attrs={'class': 'w-full p-2 border rounded'}),
            'file': forms.ClearableFileInput(attrs={'class': 'w-full p-2 border rounded'})
        }

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'references']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full p-2 border rounded'}),
            'references': forms.CheckboxSelectMultiple(attrs={'class': 'space-y-2'})
        }