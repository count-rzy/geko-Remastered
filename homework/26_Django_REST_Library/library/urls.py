from django.urls import path
from . import views

urlpatterns = [
    path("", views.api_root, name="library-api-root"),
    path("books/", views.books_view, name="book-list"),
    path("books/search/", views.search_books_view, name="book-search"),
    path("books/largest/", views.largest_book_view, name="book-largest"),
    path("books/statistics/", views.statistics_view, name="book-statistics"),
    path("books/<int:pk>/", views.book_detail_view, name="book-detail"),
]
