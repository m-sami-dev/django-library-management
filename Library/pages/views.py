"""Function-based views for the pages app."""

from django.shortcuts import render

from .models import Book


def home(request):
    """Render the home page with a list of books."""
    books = Book.objects.all()[:5]  # Get first 5 books for display
    context = {
        'books': books,
    }
    return render(request, "home.html", context)


def about(request):
    """Render the about page."""
    return render(request, "about.html")


def contact(request):
    """Render the contact page."""
    return render(request, "contact.html")
