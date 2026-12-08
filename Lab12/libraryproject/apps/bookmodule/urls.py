from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='books.index'),
    path('list_books/', views.list_books, name='books.list_books'),
    path('<int:bookId>/', views.viewbook, name='books.view_one_book'),
    path('aboutus/', views.aboutus, name='books.aboutus'),
    path('search', views.search, name='books.search'),
    path('simple/query', views.simple_query, name='books.simple_query'),
    path("complex/query", views.complex_query, name="books.complex_query"),
    path("lab8/task1", views.lab8_task1, name="books.lab8_task1"),
    path("lab8/task2", views.lab8_task2, name="books.lab8_task2"),
    path("lab8/task3", views.lab8_task3, name="books.lab8_task3"),
    path("lab8/task4", views.lab8_task4, name="books.lab8_task4"),
    path("lab8/task5", views.lab8_task5, name="books.lab8_task5"),
    path("lab8/task7", views.lab8_task7, name="books.lab8_task7"),
    path(
        "lab11/task1/students",
        views.lab11_student_list,
        name="books.lab11.task1.list",
    ),
    path(
        "lab11/task1/students/add",
        views.lab11_student_add,
        name="books.lab11.task1.add",
    ),
    path(
        "lab11/task1/students/<int:student_id>/edit",
        views.lab11_student_edit,
        name="books.lab11.task1.edit",
    ),
    path(
        "lab11/task1/students/<int:student_id>/delete",
        views.lab11_student_delete,
        name="books.lab11.task1.delete",
    ),
    path(
        "lab11/task2/students",
        views.lab11_student2_list,
        name="books.lab11.task2.list",
    ),
    path(
        "lab11/task2/students/add",
        views.lab11_student2_add,
        name="books.lab11.task2.add",
    ),
    path(
        "lab11/task2/students/<int:student_id>/edit",
        views.lab11_student2_edit,
        name="books.lab11.task2.edit",
    ),
    path(
        "lab11/task2/students/<int:student_id>/delete",
        views.lab11_student2_delete,
        name="books.lab11.task2.delete",
    ),
    path(
        "lab11/task3/photos",
        views.lab11_photo_list,
        name="books.lab11.task3.list",
    ),
    path(
        "lab11/task3/photos/add",
        views.lab11_photo_add,
        name="books.lab11.task3.add",
    ),
]