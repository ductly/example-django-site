from django.core.management import get_commands
from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from .models import Entry


class GuestbookTests(TestCase):
    def setUp(self):
        self.url = reverse("guestbook:index")

    def test_signing_saves_and_shows_the_entry(self):
        response = self.client.post(
            self.url, {"name": "Ada", "message": "Hello"}, follow=True
        )
        self.assertRedirects(response, self.url)
        self.assertContains(response, "Thanks for signing!")
        self.assertContains(response, "Hello")
        self.assertEqual(Entry.objects.get().name, "Ada")

    def test_invalid_entry_is_rejected(self):
        response = self.client.post(self.url, {"name": "Ada", "message": "x" * 281})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors)
        self.assertFalse(Entry.objects.exists())

    def test_visitor_input_is_escaped(self):
        Entry.objects.create(name="Eve", message="<script>alert(1)</script>")
        self.assertNotContains(self.client.get(self.url), "<script>")


class DuctlyTests(SimpleTestCase):
    def test_runserver_is_ductlys(self):
        """Fails if ductly.django is listed after django.contrib.staticfiles."""
        self.assertEqual(get_commands()["runserver"], "ductly.django")
