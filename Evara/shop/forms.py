from django import forms
from django.contrib.auth.models import User
import re


class RegisterForm(forms.Form):
    first_name = forms.CharField(widget=forms.TextInput(attrs={"class": "form_input", "place_holder": "First_name"}))
    last_name = forms.CharField(widget=forms.TextInput(attrs={"class": "form_input", "place_holder": "Last_name"}))
    username = forms.CharField(widget=forms.TextInput(attrs={"class": "form_input", "place_holder": "Username"}))
    email = forms.EmailField(widget=forms.EmailField(attrs={"class": "form_input", "place_holder": "Email"}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={"class": "form_input", "place_holder": "Password"}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={"class": "form_input", "place_holder": "Reset password"}))

    def clean_first_name(self):
        first_name = self.cleaned_data.get('first_name')
        if not first_name.isalpha():
            raise forms.ValidationError("First name faqat harflardan iborat bo‘lishi kerak.")
        return first_name


    def clean_last_name(self):
        last_name = self.cleaned_data.get('last_name')
        if not last_name.isalpha():
            raise forms.ValidationError("Last name faqat harflardan iborat bo‘lishi kerak.")
        return last_name


    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Bu username allaqachon mavjud.")
        return username


    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Bu email allaqachon ro‘yxatdan o‘tgan.")
        return email


    def clean_password1(self):
        password1 = self.cleaned_data.get('password1')
        pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$'  # 8ta belgidan, katta-kichik harf, raqam
        if not re.match(pattern, password1):
            raise forms.ValidationError(
                "Parol kamida 8 belgidan iborat bo‘lishi, katta va kichik harf hamda raqamni o‘z ichiga olishi kerak."
            )
        return password1


    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Parollar bir xil bo‘lishi kerak.")
        return cleaned_data
