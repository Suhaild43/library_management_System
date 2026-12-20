from django.db import migrations


BOOKS = [
    {
        "title": "1984",
        "author": "George Orwell",
        "isbn": "9780451524935",
        "category": "Fiction",
        "description": "A classic dystopian novel about surveillance, power, and individual freedom.",
        "copies": 3,
    },
    {
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "isbn": "9780141439518",
        "category": "Fiction",
        "description": "A witty novel of manners, family, and first impressions.",
        "copies": 2,
    },
    {
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "isbn": "9780743273565",
        "category": "Fiction",
        "description": "A story of ambition and longing in the Jazz Age.",
        "copies": 2,
    },
    {
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "isbn": "9780061120084",
        "category": "Fiction",
        "description": "A coming-of-age story exploring justice and compassion.",
        "copies": 2,
    },
    {
        "title": "Sapiens",
        "author": "Yuval Noah Harari",
        "isbn": "9780062316097",
        "category": "History",
        "description": "An introduction to the history and development of humankind.",
        "copies": 2,
    },
    {
        "title": "A Brief History of Time",
        "author": "Stephen Hawking",
        "isbn": "9780553380163",
        "category": "Science",
        "description": "An accessible exploration of the universe and modern cosmology.",
        "copies": 2,
    },
    {
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "isbn": "9780132350884",
        "category": "Technology",
        "description": "Practical principles for writing readable and maintainable software.",
        "copies": 2,
    },
    {
        "title": "The Pragmatic Programmer",
        "author": "David Thomas and Andrew Hunt",
        "isbn": "9780135957059",
        "category": "Technology",
        "description": "A guide to habits and techniques for effective software development.",
        "copies": 2,
    },
]


def seed_books(apps, schema_editor):
    Category = apps.get_model("library", "Category")
    Book = apps.get_model("library", "Book")
    database = schema_editor.connection.alias

    for book_data in BOOKS:
        category, _ = Category.objects.using(database).get_or_create(
            name=book_data["category"]
        )
        Book.objects.using(database).get_or_create(
            isbn=book_data["isbn"],
            defaults={
                "title": book_data["title"],
                "author": book_data["author"],
                "category": category,
                "description": book_data["description"],
                "total_copies": book_data["copies"],
                "available_copies": book_data["copies"],
            },
        )


def remove_seed_books(apps, schema_editor):
    Category = apps.get_model("library", "Category")
    Book = apps.get_model("library", "Book")
    database = schema_editor.connection.alias
    Book.objects.using(database).filter(
        isbn__in=[book_data["isbn"] for book_data in BOOKS]
    ).delete()
    Category.objects.using(database).filter(
        name__in={book_data["category"] for book_data in BOOKS},
        books__isnull=True,
    ).delete()


class Migration(migrations.Migration):
    dependencies = [("library", "0001_initial")]

    operations = [migrations.RunPython(seed_books, remove_seed_books)]
