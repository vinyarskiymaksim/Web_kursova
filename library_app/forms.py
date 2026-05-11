from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterForm(UserCreationForm):
    """
    Форма для реєстрації. Використовує вбудовані механізми Django Auth 
    для безпечного створення користувача та хешування пароля.
    """
    class Meta(UserCreationForm.Meta):
        model = User
        # Поля, які користувач заповнює власноруч
        fields = ("username", "email")
