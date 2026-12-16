
from django.test import TestCase
from django.urls import reverse
from .models import Book
from datetime import date


class BookTestCase(TestCase):

    def setUp(self):
        Book.objects.create(
            title="Python Basics",
            author="John",
            isbn="1234567890123",
            published_date=date(2025, 1, 1),
            description="Python programming book"
        )

    def test_book_list(self):
        response = self.client.get(reverse('book_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Python Basics")
