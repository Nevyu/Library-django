from .models import description
from django.forms import ModelForm,TextInput,DateInput,Textarea
from django import forms

class descriptionForms(ModelForm):
    class Meta:
        model=description
        fields=["title","genre","text","image"]

        widgets={
            "title": TextInput(attrs={
                'class':'form-control',
                'placeholder':'Title'
            }),
            "genre": TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Genre'
            }),
            "text": Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Text'
            }),
            "image": forms.ClearableFileInput(attrs={  # Исправленный импорт
                'class': 'form-control'
            }),
        }
