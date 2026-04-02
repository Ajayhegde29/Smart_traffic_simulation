from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm

_base = {"class": "form-control auth-input", "autocomplete": "off"}


class RegisterForm(forms.ModelForm):
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            **_base,
            "placeholder": "Create a strong password",
            "autocomplete": "new-password",
        }),
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={
            **_base,
            "placeholder": "Re-enter your password",
            "autocomplete": "new-password",
        }),
    )

    class Meta:
        model = User
        fields = ["first_name", "last_name", "username", "email"]
        widgets = {
            "first_name": forms.TextInput(attrs={**_base, "placeholder": "John"}),
            "last_name": forms.TextInput(attrs={**_base, "placeholder": "Doe"}),
            "username": forms.TextInput(attrs={**_base, "placeholder": "Choose a username", "autofocus": True}),
            "email": forms.EmailInput(attrs={**_base, "placeholder": "you@example.com"}),
        }

    def clean(self):
        cleaned = super().clean()
        p1 = cleaned.get("password1")
        p2 = cleaned.get("password2")
        if p1 and p2 and p1 != p2:
            self.add_error("password2", "Passwords do not match")
        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            **_base,
            "placeholder": "Enter your username",
            "autofocus": True,
        }),
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            **_base,
            "placeholder": "Enter your password",
        }),
    )
