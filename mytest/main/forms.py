from django import forms
from .models import BooksMain, AuthorsMain,Review,Rating
from .models import Message
from .models import ForAdmin
from .models import GroupMessage
class AddBooksForm(forms.ModelForm):
    class Meta:
        model = BooksMain
        fields = ["title", "genre", "about", "image", "pages"]
        widgets = {
            "title": forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Title'
            }),
            "genre": forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Genre'
            }),
            "about": forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Description'
            }),
            "image": forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
            "pages": forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Number of pages'
            }),
        }
class AddAuthorsForm(forms.ModelForm):
    class Meta:
        model = AuthorsMain
        fields = ["name", "genre", "about", "image", "bdate","ddate"]
        widgets = {
            "name": forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Name,Surname'
            }),
            "genre": forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Genre'
            }),
            "about": forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Description'
            }),
            "image": forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
            "pages": forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Number of pages'
            }),
            "bdate": forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Birth date'
            }),
            "ddate": forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Death date'
            }),
        }
class ChatCreateForm(forms.ModelForm):
    class Meta:
        model=GroupMessage
        fields = ['body']
        widgets={
            'body':forms.TextInput(attrs={'placeholder': '...' })
        }


class ForAdminForm(forms.ModelForm):
    class Meta:
        model = ForAdmin
        fields = ['news','top_book']
        widgets = {
                'news': forms.TextInput(attrs={'class':'form-control','placeholder': 'News:...'}),
                'top_book': forms.TextInput(attrs={'class':'form-control','placeholder': 'Top_book:...','required': False}),
        }

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['text', 'image', 'category']
        widgets = {
            'text': forms.Textarea(attrs={
                'rows': 5,
                'cols': 50,
                'style': 'resize: both;width:100%;',  # Разрешить изменение размера
                'placeholder': 'Напишите ваш отзыв...',
                'wrap': 'soft',
            }),
            'category': forms.Select(choices=Review.CATEGORY_CHOICES),
            "image": forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }

class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ['rating']