from django.db.models import Avg, Sum
from django.shortcuts import get_object_or_404
from django.urls import reverse
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer


@api_view(["GET"])
def api_root(request):
    return Response({
        "books": request.build_absolute_uri(reverse("book-list")),
        "search_example": request.build_absolute_uri(reverse("book-search")) + "?author=John",
        "largest": request.build_absolute_uri(reverse("book-largest")),
        "statistics": request.build_absolute_uri(reverse("book-statistics")),
    })


def book_collection_response(books):
    data = BookSerializer(books, many=True).data
    result = {"count": len(data), "results": data}
    if not data:
        result["message"] = "Գրքեր չկան"
    return Response(result)


@api_view(["GET", "POST"])
def books_view(request):
    if request.method == "GET":
        return book_collection_response(Book.objects.all())
    serializer = BookSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "DELETE"])
def book_detail_view(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "GET":
        return Response(BookSerializer(book).data)
    if request.method == "PUT":
        serializer = BookSerializer(book, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    book.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(["GET"])
def search_books_view(request):
    author = request.query_params.get("author", "").strip()
    if not author:
        return Response({"author": ["Նշեք հեղինակի անունը։"]}, status=status.HTTP_400_BAD_REQUEST)
    return book_collection_response(Book.objects.filter(author__icontains=author))


@api_view(["GET"])
def largest_book_view(request):
    book = Book.objects.order_by("-pages", "id").first()
    if book is None:
        return Response({"detail": "Գրքեր չկան"}, status=status.HTTP_404_NOT_FOUND)
    return Response(BookSerializer(book).data)


@api_view(["GET"])
def statistics_view(request):
    books = Book.objects.all()
    aggregates = books.aggregate(total_pages=Sum("pages"), average_pages=Avg("pages"))
    available = books.filter(is_available=True).count()
    count = books.count()
    return Response({
        "total_books": count,
        "total_pages": aggregates["total_pages"] or 0,
        "average_pages": aggregates["average_pages"],
        "available_books": available,
        "unavailable_books": count - available,
    })
