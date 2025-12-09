from .models import Book
from django.forms import ModelForm, Textarea, TextInput
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User, Group


class BookForm(ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "description"]

        widgets = {
            "title": TextInput(
                attrs={"class": "form-control", "placeholder": "Name of the book"}
            ),
            "author": TextInput(
                attrs={"class": "form-control", "placeholder": "Author of the book"}
            ),
            "description": Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Description of the book",
                }
            ),
        }


class RegisterForm(UserCreationForm):
    group = forms.ModelChoiceField(queryset=Group.objects.all(), 
                                   required=True, 
                                   label='Choose the role',)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'group']