from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm


def index(request):
    return render(request, "bookmodule/index.html")


def list_books(request):
    return render(request, "bookmodule/list_books.html")


def viewbook(request, bookId):
    return render(request, "bookmodule/one_book.html")


def aboutus(request):
    return render(request, "bookmodule/aboutus.html")

def __getBooksList():
    book1 = {
        'id': 12344321,
        'title': 'Continuous Delivery',
        'author': 'J.Humble and D. Farley',
    }
    book2 = {
        'id': 56788765,
        'title': 'Reversing: Secrets of Reverse Engineering',
        'author': 'E. Eilam',
    }
    book3 = {
        'id': 43211234,
        'title': 'The Hundred-Page Machine Learning Book',
        'author': 'Andriy Burkov',
    }
    return [book1, book2, book3]


def search(request):
    if request.method == "POST":
        keyword = request.POST.get('keyword', '').strip().lower()
        is_title = request.POST.get('option1')
        is_author = request.POST.get('option2')

        results = []

        for book in __getBooksList():
            title_matches = is_title and keyword in book['title'].lower()
            author_matches = is_author and keyword in book['author'].lower()

            if title_matches or author_matches:
                results.append(book)

        return render(
            request,
            "bookmodule/bookList.html",
            {'books': results},
        )

    return render(request, "bookmodule/search.html")

def simple_query(request):
    books = Book.objects.filter(title__icontains="and")
    return render(request, "bookmodule/query_results.html", {"books": books})

def complex_query(request):
    books = (
        Book.objects.filter(
            author__isnull=False,
            title__icontains="and",
            edition__gte=2,
        )
        .exclude(price__lte=100)
        .order_by("id")[:10]
    )

    if books:
        return render(request, "bookmodule/query_results.html", {"books": books})

    return render(request, "bookmodule/index.html")
def lab10_listbooks(request):
    books = Book.objects.order_by("id")

    return render(
        request,
        "bookmodule/lab10_part1/listbooks.html",
        {"books": books},
    )
def lab10_addbook(request):
    if request.method == "POST":
        Book.objects.create(
            title=request.POST["title"],
            author=request.POST["author"],
            price=float(request.POST["price"]),
            edition=int(request.POST["edition"]),
        )
        return redirect("books.lab10_part1.list")

    return render(request, "bookmodule/lab10_part1/addbook.html")
def lab10_editbook(request, book_id):
    book = get_object_or_404(Book, pk=book_id)

    if request.method == "POST":
        book.title = request.POST["title"]
        book.author = request.POST["author"]
        book.price = float(request.POST["price"])
        book.edition = int(request.POST["edition"])
        book.save()

        return redirect("books.lab10_part1.list")

    return render(
        request,
        "bookmodule/lab10_part1/editbook.html",
        {"book": book},
    )
def lab10_deletebook(request, book_id):
    book = get_object_or_404(Book, pk=book_id)

    if request.method == "POST":
        book.delete()
        return redirect("books.lab10_part1.list")

    return render(
        request,
        "bookmodule/lab10_part1/deletebook.html",
        {"book": book},
    )
def lab10_part2_listbooks(request):
    books = Book.objects.order_by("id")
    return render(
        request,
        "bookmodule/lab10_part2/listbooks.html",
        {"books": books},
    )


def lab10_part2_addbook(request):
    if request.method == "POST":
        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("books.lab10_part2.list")
    else:
        form = BookForm()

    return render(
        request,
        "bookmodule/lab10_part2/book_form.html",
        {"form": form, "heading": "Add Book — Part 2"},
    )


def lab10_part2_editbook(request, book_id):
    book = get_object_or_404(Book, pk=book_id)

    if request.method == "POST":
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect("books.lab10_part2.list")
    else:
        form = BookForm(instance=book)

    return render(
        request,
        "bookmodule/lab10_part2/book_form.html",
        {"form": form, "heading": "Edit Book — Part 2"},
    )


def lab10_part2_deletebook(request, book_id):
    book = get_object_or_404(Book, pk=book_id)

    if request.method == "POST":
        book.delete()
        return redirect("books.lab10_part2.list")

    return render(
        request,
        "bookmodule/lab10_part2/deletebook.html",
        {"book": book},
    )