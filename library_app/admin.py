from django.contrib import admin
from .models import Book, Shelves, Comments, ClubBook

admin.site.register(Book)
admin.site.register(Shelves)
admin.site.register(Comments)
admin.site.register(ClubBook)
