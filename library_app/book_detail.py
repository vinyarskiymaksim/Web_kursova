from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Book, Comments, Shelves


def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    comments = book.comments.all()

    user_shelf_status = None
    if request.user.is_authenticated:
        shelf_entry = Shelves.objects.filter(
            user=request.user, book=book).first()
        if shelf_entry:
            user_shelf_status = shelf_entry.status

    if request.method == 'POST' and request.user.is_authenticated:

        if 'add_comment' in request.POST:
            content = request.POST.get('content')
            if content:
                Comments.objects.create(
                    user=request.user, book=book, content=content)
                return redirect('book_detail', book_id=book.id)

        elif 'update_shelf' in request.POST:
            new_status = request.POST.get('status')
            if new_status in dict(Shelves.STATUS_CHOICES).keys():

                Shelves.objects.update_or_create(
                    user=request.user,
                    book=book,
                    defaults={'status': new_status}
                )
                return redirect('book_detail', book_id=book.id)

    context = {
        'book': book,
        'comments': comments,
        'user_shelf_status': user_shelf_status,
    }
    return render(request, 'book_detail.html', context)
