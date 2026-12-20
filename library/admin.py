from django.contrib import admin
from .models import Category, Book, Loan

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ("name",)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "category", "total_copies", "available_copies")
    list_filter = ("category",)
    search_fields = ("title", "author", "isbn")

@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ("book", "borrower", "issued_on", "due_on", "status")
    list_filter = ("status",)
    search_fields = ("book__title", "borrower__username")
