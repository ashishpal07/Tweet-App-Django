from django import forms
from .models import Tweet
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class TweetForm(forms.ModelForm):
  class Meta:
    model = Tweet
    fields = ['text', 'photo']

class UserRegistrationForm(UserCreationForm):
  email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'id': 'id_email',
        'placeholder': 'Enter your email'
    }))
  username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
        'id': 'id_username',
        'placeholder': 'Enter your username'
    }))
  password1 = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'id': 'id_password1',
        'placeholder': 'Enter your password'
    }))
  password2 = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'id': 'id_password2',
        'placeholder': 'Confirm your password'
    }))
  class Meta:
    model = User
    fields = ('username', 'email', 'password1', 'password2')

