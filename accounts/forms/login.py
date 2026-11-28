from django import forms
from django.contrib.auth import get_user_model


class LoginForm(forms.Form):
    username = forms.CharField(
        widget=forms.TextInput(attrs={"placeholder": "Username", "autofocus": True})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Password"})
    )

    def clean(self):
        cleaned = super().clean()
        User = get_user_model()
        username = cleaned.get("username")
        password = cleaned.get("password")
        if username and password:
            try:
                user = User.objects.get(username=username)
            except User.DoesNotExist:
                raise forms.ValidationError("Invalid username or password.")
            if not user.check_password(password):
                raise forms.ValidationError("Invalid username or password.")
            cleaned["user"] = user
        return cleaned