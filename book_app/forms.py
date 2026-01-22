from django.shortcuts import render, get_object_or_404, redirect
from .models import Book, Category, Author, Publisher
from django.forms import ModelForm
from django import forms

class BookForm(ModelForm):
    class Meta:
        model = Book
        fields = [
            'title',
            'isbn',
            'published_date',
            'category',
            'publisher',
            'authors',
            'price',
            'quantity',
        ]

        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control'}),
            'published_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'publisher': forms.Select(attrs={'class': 'form-select'}),
            'authors': forms.SelectMultiple(attrs={'class': 'form-select'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
        }
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        empty_label="Select Category"
    )

    publisher = forms.ModelChoiceField(
        queryset=Publisher.objects.all(),
        empty_label="Select Publisher",
        required=False
    )

    authors = forms.ModelMultipleChoiceField(
        queryset=Author.objects.all(),
        widget=forms.CheckboxSelectMultiple
    )