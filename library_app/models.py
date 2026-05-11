from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

# ==========================================
# ЧАСТИНА МАКСИМА: Користувачі та Каталог
# ==========================================

class User(AbstractUser):
    email = models.EmailField(unique=True, verbose_name="Електронна пошта")

    class Meta:
        verbose_name = "Користувач"
        verbose_name_plural = "Користувачі"


class Book(models.Model):
    title = models.CharField(max_length=255, verbose_name="Назва")
    author = models.CharField(max_length=255, verbose_name="Автор")
    description = models.TextField(verbose_name="Опис")
    year = models.PositiveIntegerField(verbose_name="Рік видання")
    metadata = models.CharField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.title

# ==========================================
# ЧАСТИНА СЕРГІЯ: Полиця, Відгуки, Книга клубу
# ==========================================

class Shelves(models.Model):
    STATUS_CHOICES = [
        ('Планую прочитати', 'Планую прочитати'),
        ('Читаю', 'Читаю'),
        ('Прочитано', 'Прочитано'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='shelves')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='shelved_by')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Планую прочитати')

    class Meta:
        unique_together = ('user', 'book') # Щоб не додати одну книгу двічі

    def __str__(self):
        return f"{self.user.username} - {self.book.title} ({self.status})"


class Comments(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='comments')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField(verbose_name="Відгук")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at'] # Хронологічний порядок

    def __str__(self):
        return f"Відгук {self.user.username} на {self.book.title}"


class ClubBook(models.Model):
    book = models.OneToOneField(Book, on_delete=models.CASCADE, related_name='club_status')
    is_active = models.BooleanField(default=True, verbose_name="Активна зараз")
    started_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Книга клубу"
        verbose_name_plural = "Книги клубу"

    def __str__(self):
        return f"Клубна книга: {self.book.title}"