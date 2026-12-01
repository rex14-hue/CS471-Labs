from django.shortcuts import render
from .models import Book, Publisher
from django.db.models import ExpressionWrapper, F, FloatField, Sum
from django.db.models import OuterRef, Subquery
from django.db.models import Avg, Min, Max
from django.db.models import Count, Prefetch, Q

def index(request):
    return render(request, "bookmodule/index.html")


def list_books(request):
    return render(request, "bookmodule/list_books.html")


def viewbook(request, bookId):
    return render(request, "bookmodule/one_book.html")


def aboutus(request):
    return render(request, "bookmodule/aboutus.html")

def lab9_task1(request):
    total_stock = Book.objects.aggregate(total=Sum("quantity"))["total"] or 0

    books = Book.objects.annotate(
        availability=ExpressionWrapper(
            F("quantity") * 100.0 / (total_stock or 1),
            output_field=FloatField(),
        )
    ).order_by("id")

    return render(
        request,
        "bookmodule/availability.html",
        {"books": books, "total_stock": total_stock},
    )

def lab9_task2(request):
    publishers = Publisher.objects.annotate(
        total_stock=Sum("book__quantity")
    ).order_by("name")

    return render(
        request,
        "bookmodule/publisher_stock.html",
        {"publishers": publishers},
    )

def lab9_task3(request):
    oldest_book = Book.objects.filter(
        publisher=OuterRef("pk")
    ).order_by("pubdate", "id")

    publishers = Publisher.objects.annotate(
        oldest_title=Subquery(oldest_book.values("title")[:1]),
        oldest_date=Subquery(oldest_book.values("pubdate")[:1]),
    ).order_by("name")

    return render(
        request,
        "bookmodule/publisher_oldest.html",
        {"publishers": publishers},
    )

def lab9_task4(request):
    publishers = Publisher.objects.annotate(
        average_price=Avg("book__price"),
        min_price=Min("book__price"),
        max_price=Max("book__price"),
    ).order_by("name")

    return render(
        request,
        "bookmodule/publisher_prices.html",
        {"publishers": publishers},
    )

def lab9_task5(request):
    highly_rated = Book.objects.filter(rating__gte=4).order_by("title")

    publishers = Publisher.objects.annotate(
        highly_rated_count=Count(
            "book",
            filter=Q(book__rating__gte=4),
        )
    ).prefetch_related(
        Prefetch(
            "book_set",
            queryset=highly_rated,
            to_attr="highly_rated_books",
        )
    ).order_by("name")

    return render(
        request,
        "bookmodule/highly_rated_books.html",
        {"publishers": publishers},
    )

def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        matching_count=Count(
            "book",
            filter=Q(
                book__price__gt=50,
                book__quantity__gte=1,
                book__quantity__lt=5,
            ),
        )
    ).order_by("name")

    return render(
        request,
        "bookmodule/filtered_book_counts.html",
        {"publishers": publishers},
    )