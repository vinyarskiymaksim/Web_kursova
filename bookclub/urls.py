from django.contrib import admin
from django.urls import path, include  # Обов'язково додай include сюди!

urlpatterns = [
    path('admin/', admin.site.urls),
    # Цей рядок каже Django: "всі інші посилання шукай у папці library_app"
    path('', include('library_app.urls')), 
]