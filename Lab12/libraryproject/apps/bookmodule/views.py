from django.shortcuts import render
from .models import Book, Student
from django.db.models import Avg, Count, Max, Min, Q, Sum
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm, Student2Form
from .models import Student2
from .models import Photo
from .forms import PhotoForm
from django.contrib.auth.decorators import login_required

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

def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))
    return render(request, "bookmodule/query_results.html", {"books": books})

def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) & (Q(title__icontains="qu") | Q(author__icontains="qu"))
    )
    return render(request, "bookmodule/query_results.html", {"books": books})

def lab8_task3(request):
    books = Book.objects.filter(
        ~Q(edition__gt=3)
        & (~Q(title__icontains="qu") | ~Q(author__icontains="qu"))
    )
    return render(request, "bookmodule/query_results.html", {"books": books})

def lab8_task4(request):
    books = Book.objects.order_by("title")
    return render(request, "bookmodule/query_results.html", {"books": books})

def lab8_task5(request):
    stats = Book.objects.aggregate(
        book_count=Count("id"),
        total_price=Sum("price"),
        average_price=Avg("price"),
        max_price=Max("price"),
        min_price=Min("price"),
    )
    return render(request, "bookmodule/book_stats.html", {"stats": stats})

def lab8_task7(request):
    cities = (
        Student.objects.values("address__city")
        .annotate(student_count=Count("id"))
        .order_by("address__city")
    )
    return render(request, "bookmodule/students_by_city.html", {"cities": cities})
@login_required
def lab11_student_list(request):
    students = Student.objects.select_related("address").order_by("id")

    return render(
        request,
        "bookmodule/lab11/task1/student_list.html",
        {"students": students},
    )

@login_required
def lab11_student_add(request):
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("books.lab11.task1.list")
    else:
        form = StudentForm()

    return render(
        request,
        "bookmodule/lab11/task1/student_form.html",
        {"form": form, "heading": "Add Student"},
    )

@login_required
def lab11_student_edit(request, student_id):
    student = get_object_or_404(Student, pk=student_id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect("books.lab11.task1.list")
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        "bookmodule/lab11/task1/student_form.html",
        {"form": form, "heading": "Edit Student"},
    )

@login_required
def lab11_student_delete(request, student_id):
    student = get_object_or_404(Student, pk=student_id)

    if request.method == "POST":
        student.delete()
        return redirect("books.lab11.task1.list")

    return render(
        request,
        "bookmodule/lab11/task1/student_delete.html",
        {"student": student},
    )
@login_required
def lab11_student2_list(request):
    students = Student2.objects.prefetch_related("addresses").order_by("id")

    return render(
        request,
        "bookmodule/lab11/task2/student_list.html",
        {"students": students},
    )

@login_required
def lab11_student2_add(request):
    if request.method == "POST":
        form = Student2Form(request.POST)

        if form.is_valid():
            form.save()
            return redirect("books.lab11.task2.list")
    else:
        form = Student2Form()

    return render(
        request,
        "bookmodule/lab11/task2/student_form.html",
        {"form": form, "heading": "Add Student — Multiple Addresses"},
    )

@login_required
def lab11_student2_edit(request, student_id):
    student = get_object_or_404(Student2, pk=student_id)

    if request.method == "POST":
        form = Student2Form(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect("books.lab11.task2.list")
    else:
        form = Student2Form(instance=student)

    return render(
        request,
        "bookmodule/lab11/task2/student_form.html",
        {"form": form, "heading": "Edit Student — Multiple Addresses"},
    )

@login_required
def lab11_student2_delete(request, student_id):
    student = get_object_or_404(Student2, pk=student_id)

    if request.method == "POST":
        student.delete()
        return redirect("books.lab11.task2.list")

    return render(
        request,
        "bookmodule/lab11/task2/student_delete.html",
        {"student": student},
    )
@login_required
def lab11_photo_list(request):
    photos = Photo.objects.order_by("-id")

    return render(
        request,
        "bookmodule/lab11/task3/photo_list.html",
        {"photos": photos},
    )

@login_required
def lab11_photo_add(request):
    if request.method == "POST":
        form = PhotoForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect("books.lab11.task3.list")
    else:
        form = PhotoForm()

    return render(
        request,
        "bookmodule/lab11/task3/photo_form.html",
        {"form": form},
    )