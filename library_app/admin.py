from django.contrib import admin
from .models import Book, Shelves, Comments, ClubBook

# Реєструємо моделі, щоб вони з'явилися в панелі керування
admin.site.register(Book)
admin.site.register(Shelves)
admin.site.register(Comments)
admin.site.register(ClubBook)