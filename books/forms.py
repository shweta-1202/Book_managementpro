from django import forms
from .models import Book


class BookForm(forms.ModelForm):

    class Meta:
        model = Book

        fields = [
            'name',
            'author',
            'publisher',
            'year'
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter book name'
            }),

            'author': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter author name'
            }),

            'publisher': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter publisher name'
            }),

            'year': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter publication year'
            }),
        }