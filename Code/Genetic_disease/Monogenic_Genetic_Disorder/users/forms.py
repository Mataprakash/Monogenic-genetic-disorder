from django import forms
from .models import UserRegistrationModel


class UserRegistrationForm(forms.ModelForm):
    name = forms.CharField(
        widget=forms.TextInput(attrs={
            'pattern': '[a-zA-Z ]+',
            'placeholder': 'e.g., John Smith',
            'class': 'form-control'
        }),
        required=True,
        max_length=100,
        label='Full Name'
    )

    loginid = forms.CharField(
        widget=forms.TextInput(attrs={
            'pattern': '[a-zA-Z0-9]+',
            'placeholder': 'e.g., johnsmith123',
            'class': 'form-control'
        }),
        required=True,
        max_length=100,
        label='Login ID',
        help_text='Letters and numbers only, no spaces'
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'pattern': '(?=.*\d)(?=.*[a-z])(?=.*[A-Z]).{8,}',
            'title': 'Must contain at least one number and one uppercase and lowercase letter, and at least 8 or more characters',
            'placeholder': 'Min 8 characters, 1 uppercase, 1 lowercase, 1 number',
            'class': 'form-control'
        }),
        required=True,
        max_length=100,
        label='Password',
        help_text='At least 8 characters with uppercase, lowercase, and number'
    )

    mobile = forms.CharField(
        widget=forms.TextInput(attrs={
            'pattern': '[56789][0-9]{9}',
            'placeholder': 'e.g., 9876543210',
            'class': 'form-control'
        }),
        required=True,
        max_length=100,
        label='Mobile Number',
        help_text='10 digit Indian mobile number'
    )

    email = forms.CharField(
        widget=forms.TextInput(attrs={
            'pattern': '[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$',
            'placeholder': 'e.g., john@example.com',
            'class': 'form-control',
            'type': 'email'
        }),
        required=True,
        max_length=100,
        label='Email Address'
    )

    locality = forms.CharField(
        widget=forms.TextInput(attrs={
            'placeholder': 'e.g., MG Road, Sector 5',
            'class': 'form-control'
        }),
        required=True,
        max_length=100,
        label='Locality/Area'
    )

    address = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 3,
            'placeholder': 'e.g., House No. 123, Street Name, Landmark',
            'class': 'form-control'
        }),
        required=True,
        max_length=250,
        label='Full Address'
    )

    city = forms.CharField(
        widget=forms.TextInput(attrs={
            'autocomplete': 'off',
            'pattern': '[A-Za-z ]+',
            'title': 'Enter Characters Only',
            'placeholder': 'e.g., Mumbai, Delhi, Bangalore',
            'class': 'form-control'
        }),
        required=True,
        max_length=100,
        label='City'
    )

    state = forms.CharField(
        widget=forms.TextInput(attrs={
            'autocomplete': 'off',
            'pattern': '[A-Za-z ]+',
            'title': 'Enter Characters Only',
            'placeholder': 'e.g., Maharashtra, Karnataka',
            'class': 'form-control'
        }),
        required=True,
        max_length=100,
        label='State'
    )

    status = forms.CharField(
        widget=forms.HiddenInput(),
        initial='waiting',
        max_length=100
    )

    class Meta():
        model = UserRegistrationModel
        fields = '__all__'