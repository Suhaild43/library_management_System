from django.conf import settings
from django.db import models
from django.utils import timezone
from datetime import timedelta

def default_due_date():
    return timezone.localdate() + timedelta(days=14)

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    isbn = models.CharField(max_length=20, unique=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="books")
    total_copies = models.PositiveIntegerField(default=1)
    available_copies = models.PositiveIntegerField(default=1)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title} by {self.author}"

class Loan(models.Model):
    STATUS_CHOICES = [("ISSUED", "Issued"), ("RETURNED", "Returned")]
    book = models.ForeignKey(Book, on_delete=models.PROTECT, related_name="loans")
    borrower = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="library_loans")
    issued_on = models.DateField(default=timezone.localdate)
    due_on = models.DateField(default=default_due_date)
    returned_on = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="ISSUED")

    @property
    def overdue_days(self):
        end_date = self.returned_on or timezone.localdate()
        return max((end_date - self.due_on).days, 0)

    @property
    def fine(self):
        return self.overdue_days * 5

    def __str__(self):
        return f"{self.book.title} - {self.borrower.username} ({self.status})"
