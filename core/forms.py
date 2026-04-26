from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import SharedFile

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email')

class FileUploadForm(forms.ModelForm):
    class Meta:
        model = SharedFile
        fields = ['title', 'description', 'file', 'category', 'is_public', 'expires_at']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'expires_at': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

class FileShareForm(forms.ModelForm):
    class Meta:
        model = SharedFile
        fields = ['shared_with']
        widgets = {
            'shared_with': forms.CheckboxSelectMultiple(),
        } 