from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="books.index"),
    path("list_books/", views.list_books, name="books.list_books"),
    path("<int:bookId>/", views.viewbook, name="books.view_one_book"),
    path("aboutus/", views.aboutus, name="books.aboutus"),
    path("lab9/task1", views.lab9_task1, name="books.lab9_task1"),
    path("lab9/task2", views.lab9_task2, name="books.lab9_task2"),
    path("lab9/task3", views.lab9_task3, name="books.lab9_task3"),
    path("lab9/task4", views.lab9_task4, name="books.lab9_task4"),
    path("lab9/task5", views.lab9_task5, name="books.lab9_task5"),
    path("lab9/task6", views.lab9_task6, name="books.lab9_task6"),
]