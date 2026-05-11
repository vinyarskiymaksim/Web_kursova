from django.urls import path
from . import views

urlpatterns = [
    # ==========================================
    # ЧАСТИНА МАКСИМА: Каталог та Авторизація
    # ==========================================
    path('', views.book_catalog, name='catalog'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
    path('add-to-shelf/<int:book_id>/', views.add_to_shelf, name='add_to_shelf'),

    # ==========================================
    # ЧАСТИНА СЕРГІЯ: Полиця, Відгуки, Книга клубу
    # ==========================================
    path('my-shelf/', views.my_shelf, name='my_shelf'),
    path('update-status/<int:item_id>/', views.update_status, name='update_status'),
    path('remove-book/<int:item_id>/', views.remove_from_shelf, name='remove_from_shelf'),
    path('book/<int:book_id>/reviews/', views.book_reviews, name='book_reviews'),
    path('club/', views.club_book, name='club_book'),
]