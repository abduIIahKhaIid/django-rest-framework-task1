from django.urls import reverse
from rest_framework import status
from datetime import date, timedelta
from .models import Author, Book, Genre
from rest_framework.test import APITestCase
from rest_framework.serializers import ValidationError
from .api.serializers import BookSerializer, BookSerializer


class BookTests(APITestCase):

    def setUp(self):
        # Create an author
        self.author = Author.objects.create(
            name="John Doe",
            bio="Test Author",
            date_of_birth="1990-01-01"
        )
        # Create some genres
        self.genre1 = Genre.objects.create(name="Fiction")
        self.genre2 = Genre.objects.create(name="Adventure")
        # Create a book
        self.book = Book.objects.create(
            title="Test Book",
            author=self.author,
            published_date=date.today() - timedelta(days=10)
        )
        self.book.genres.set([self.genre1, self.genre2])

    # ---------------- Serializer Tests ----------------
    def test_book_serializer_fields(self):
        serializer = BookSerializer(instance=self.book)
        data = serializer.data
        # Check fields exist
        self.assertIn("title", data)
        self.assertIn("author", data)
        self.assertIn("genres", data)
        self.assertIn("days_since_published", data)
        # Computed field
        self.assertEqual(data["days_since_published"], 10)

    def test_book_serializer_validation_title(self):
        
        # Title too short
        data = {
            "title": "AB",
            "author_id": self.author.id,
            "published_date": str(date.today())
        }
        serializer = BookSerializer(data=data)
        with self.assertRaises(ValidationError):
            serializer.is_valid(raise_exception=True)

    def test_book_serializer_validation_future_date(self):
        future_date = date.today() + timedelta(days=5)
        data = {
            "title": "Valid Title",
            "author_id": self.author.id,
            "published_date": str(future_date)
        }
        serializer = BookSerializer(data=data)
        with self.assertRaises(ValidationError):
            serializer.is_valid(raise_exception=True)

    # ---------------- API View / Generic View Tests ----------------
    def test_get_book_list(self):
        url = reverse('book-list')  # Generic ListCreateAPIView
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_get_book_detail(self):
        url = reverse('book-detail', args=[self.book.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], self.book.title)

    def test_create_book_via_api(self):
        url = reverse('book-list')
        data = {
            "title": "New Book",
            "author_id": self.author.id,
            "published_date": str(date.today()),
            "genres": [self.genre1.name, self.genre2.name]  # Must match SlugRelatedField
        }
        response = self.client.post(url, data, )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Book.objects.count(), 2)

    def test_update_book_via_api(self):
        url = reverse('book-detail', args=[self.book.id])
        data = {
            "title": "Updated Title",
            "author_id": self.author.id,
            "published_date": str(date.today()),
            "genres": [self.genre2.name]  # Must match SlugRelatedField
        }
        response = self.client.put(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, "Updated Title")


    def test_delete_book_via_api(self):
        url = reverse('book-detail', args=[self.book.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Book.objects.count(), 0)