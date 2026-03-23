"""Models for the pages app.

This file contains database models for the application.
For this example, we have a simple Book model to demonstrate
database integration and the Django admin interface.
"""

from django.db import models


class Book(models.Model):
    """A simple book model with basic fields."""
    title = models.CharField(max_length=255, help_text="The title of the book")
    author = models.CharField(max_length=255, help_text="The author of the book")
    published_date = models.DateField(null=True, blank=True, help_text="When the book was published")
    isbn = models.CharField(max_length=13, blank=True, help_text="ISBN number (optional)")

    def __str__(self):
        """String representation of the book."""
        return f"{self.title} by {self.author}"

    class Meta:
        """Meta options for the Book model."""
        ordering = ['title']
        verbose_name = "Book"
        verbose_name_plural = "Books"
