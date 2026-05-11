from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Book, User, Shelves, Comments, ClubBook
from .forms import RegisterForm

# ==========================================
# ЧАСТИНА МАКСИМА: Авторизація
# ==========================================

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('catalog')
    else:
        form = RegisterForm()
    return render(request, 'library_app/register.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('catalog')
    else:
        form = AuthenticationForm()
    return render(request, 'library_app/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')


# ==========================================
# ЧАСТИНА МАКСИМА: Каталог та Пошук
# ==========================================

def book_catalog(request):
    query = request.GET.get('q', '')
    if query:
        books = Book.objects.filter(
            Q(title__icontains=query) | Q(author__icontains=query))
    else:
        books = Book.objects.all()
    return render(request, 'library_app/catalog.html', {'books': books, 'query': query})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    
    # Перевіряємо, чи ця книга вже є на полиці користувача
    is_on_shelf = False
    if request.user.is_authenticated:
        is_on_shelf = Shelves.objects.filter(user=request.user, book=book).exists()
    
    return render(request, 'library_app/book_detail.html', {
        'book': book,
        'is_on_shelf': is_on_shelf
    })

@login_required
def add_to_shelf(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    # Додаємо книгу на полицю поточному користувачу (якщо її там ще немає)
    Shelves.objects.get_or_create(user=request.user, book=book)
    return redirect('my_shelf')


# ==========================================
# ЧАСТИНА СЕРГІЯ: Полиця, Відгуки, Книга клубу
# ==========================================

@login_required
def my_shelf(request):
    # Беремо лише ті книги, які належать поточному авторизованому користувачу
    shelf_items = Shelves.objects.filter(user=request.user).select_related('book').all()
    context = {'shelf_items': shelf_items}
    return render(request, 'library_app/shelf.html', context)

@login_required
def update_status(request, item_id):
    if request.method == 'POST':
        # Знаходимо книгу на полиці за її ID (і перевіряємо, чи вона належить юзеру)
        item = get_object_or_404(Shelves, id=item_id, user=request.user)
        new_status = request.POST.get('status')
        
        valid_statuses = ['Планую прочитати', 'Читаю', 'Прочитано']
        if new_status in valid_statuses:
            item.status = new_status
            item.save()
            
    return redirect('my_shelf')

@login_required
def remove_from_shelf(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(Shelves, id=item_id, user=request.user)
        item.delete() 
        
    return redirect('my_shelf')

def book_reviews(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    
    if request.method == 'POST' and request.user.is_authenticated:
        comment_text = request.POST.get('text')
        if comment_text:
            Comments.objects.create(
                user=request.user, 
                book=book, 
                content=comment_text
            )
            return redirect('book_reviews', book_id=book.id)

    comments = Comments.objects.filter(book=book).order_by('-created_at')
    
    context = {
        'book': book,
        'comments': comments
    }
    return render(request, 'library_app/reviews.html', context)

def club_book(request):
    active_club_book = ClubBook.objects.filter(is_active=True).first()
    
    if not active_club_book:
        return render(request, 'library_app/club_book.html', {'book': None})
        
    book = active_club_book.book
    
    if request.method == 'POST' and request.user.is_authenticated:
        comment_text = request.POST.get('text')
        if comment_text:
            Comments.objects.create(user=request.user, book=book, content=comment_text)
            return redirect('club_book')

    comments = Comments.objects.filter(book=book).order_by('created_at')
    
    context = {
        'book': book,
        'comments': comments
    }
    return render(request, 'library_app/club_book.html', context)