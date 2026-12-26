from django.contrib import admin
from rest_framework.test import APITestCase
from .models import Book


class LibraryTests(APITestCase):
    def setUp(self):
        self.payload = {"title": "Example Book", "author": "John Smith", "description": "A library test book.", "pages": 150, "price": "12.50"}

    def create_book(self, **changes):
        return self.client.post("/api/books/", {**self.payload, **changes}, format="json")

    def test_empty_collection_and_largest(self):
        response = self.client.get("/api/books/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["results"], [])
        self.assertIn("message", response.data)
        self.assertEqual(self.client.get("/api/books/largest/").status_code, 404)

    def test_create_persist_and_get(self):
        response = self.create_book()
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Book.objects.count(), 1)
        self.assertTrue(response.data["is_available"])
        self.assertIn("created_at", response.data)
        detail = self.client.get(f"/api/books/{response.data['id']}/")
        self.assertEqual(detail.data["title"], "Example Book")
        self.assertEqual(detail.data["price"], "12.50")
        self.assertEqual(self.client.get("/api/books/").data["count"], 1)

    def test_invalid_fields(self):
        for changes in [{"pages": 0}, {"pages": -1}, {"price": "-0.01"}, {"price": "NaN"}, {"price": "1.234"}, {"title": " "}, {"author": ""}, {"pages": "many"}]:
            with self.subTest(changes=changes):
                self.assertEqual(self.create_book(**changes).status_code, 400)
        self.assertEqual(Book.objects.count(), 0)

    def test_required_fields(self):
        self.assertEqual(self.client.post("/api/books/", {}, format="json").status_code, 400)

    def test_update(self):
        book_id = self.create_book().data["id"]
        changed = {**self.payload, "title": "Changed", "author": "Other", "pages": 300, "price": "20.00", "is_available": False}
        response = self.client.put(f"/api/books/{book_id}/", changed, format="json")
        self.assertEqual(response.status_code, 200)
        book = Book.objects.get(pk=book_id)
        self.assertEqual(book.title, "Changed")
        self.assertFalse(book.is_available)
        self.assertEqual(book.pages, 300)

    def test_invalid_update_does_not_change_book(self):
        book_id = self.create_book().data["id"]
        response = self.client.put(f"/api/books/{book_id}/", {**self.payload, "pages": -2}, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Book.objects.get(pk=book_id).pages, 150)

    def test_delete_and_not_found(self):
        book_id = self.create_book().data["id"]
        self.assertEqual(self.client.delete(f"/api/books/{book_id}/").status_code, 204)
        self.assertEqual(Book.objects.count(), 0)
        for method in [self.client.get, self.client.put, self.client.delete]:
            self.assertEqual(method(f"/api/books/{book_id}/").status_code, 404)

    def test_author_search(self):
        self.create_book()
        self.create_book(title="Another", author="Anna")
        result = self.client.get("/api/books/search/", {"author": " john "})
        self.assertEqual(result.status_code, 200)
        self.assertEqual(result.data["count"], 1)
        self.assertEqual(self.client.get("/api/books/search/", {"author": "absent"}).data["count"], 0)
        self.assertEqual(self.client.get("/api/books/search/").status_code, 400)

    def test_largest_and_tie(self):
        first = self.create_book(pages=500).data["id"]
        self.create_book(pages=200)
        self.create_book(pages=500)
        self.assertEqual(self.client.get("/api/books/largest/").data["id"], first)

    def test_statistics(self):
        self.create_book(pages=100)
        self.create_book(pages=300, is_available=False)
        self.assertEqual(self.client.get("/api/books/statistics/").data, {"total_books": 2, "total_pages": 400, "average_pages": 200.0, "available_books": 1, "unavailable_books": 1})

    def test_empty_statistics(self):
        self.assertEqual(self.client.get("/api/books/statistics/").data, {"total_books": 0, "total_pages": 0, "average_pages": None, "available_books": 0, "unavailable_books": 0})

    def test_admin(self):
        model_admin = admin.site._registry[Book]
        self.assertEqual(model_admin.search_fields, ("title", "author"))
        self.assertEqual(model_admin.list_filter, ("is_available",))

    def test_method_restrictions(self):
        self.assertEqual(self.client.patch("/api/books/", {}, format="json").status_code, 405)
        self.assertEqual(self.client.post("/api/books/statistics/", {}, format="json").status_code, 405)
