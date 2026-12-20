from datetime import timedelta
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import RegisterForm
from .models import Book, Loan

def home(request):
    return render(request, "library/home.html", {"book_count": Book.objects.count()})

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("dashboard")
    else:
        form = RegisterForm()
    return render(request, "library/register.html", {"form": form})

@login_required
def dashboard(request):
    context = {
        "book_count": Book.objects.count(),
        "available_count": Book.objects.filter(available_copies__gt=0).count(),
        "active_loans": Loan.objects.filter(borrower=request.user, status="ISSUED").count(),
        "recent_loans": Loan.objects.filter(borrower=request.user).select_related("book")[:5],
    }
    return render(request, "library/dashboard.html", context)

def book_list(request):
    query = request.GET.get("q", "").strip()
    books = Book.objects.select_related("category").all().order_by("title")
    if query:
        books = books.filter(Q(title__icontains=query) | Q(author__icontains=query) |
                             Q(isbn__icontains=query) | Q(category__name__icontains=query))
    return render(request, "library/book_list.html", {"books": books, "query": query})

def book_detail(request, book_id):
    book = get_object_or_404(Book.objects.select_related("category"), pk=book_id)
    return render(request, "library/book_detail.html", {"book": book})

@login_required
@transaction.atomic
def borrow_book(request, book_id):
    if request.method != "POST":
        return redirect("book_detail", book_id=book_id)
    book = get_object_or_404(Book.objects.select_for_update(), pk=book_id)
    already_borrowed = Loan.objects.filter(book=book, borrower=request.user, status="ISSUED").exists()
    if already_borrowed:
        messages.warning(request, "You already have this book issued.")
    elif book.available_copies < 1:
        messages.error(request, "This book is currently unavailable.")
    else:
        book.available_copies -= 1
        book.save(update_fields=["available_copies"])
        Loan.objects.create(book=book, borrower=request.user,
                            due_on=timezone.localdate() + timedelta(days=14))
        messages.success(request, "Book issued successfully. Return it within 14 days.")
    return redirect("my_loans")

@login_required
def my_loans(request):
    loans = Loan.objects.filter(borrower=request.user).select_related("book").order_by("-issued_on")
    return render(request, "library/my_loans.html", {"loans": loans})

@login_required
@transaction.atomic
def return_book(request, loan_id):
    loan = get_object_or_404(Loan.objects.select_for_update(), pk=loan_id, borrower=request.user)
    if request.method == "POST" and loan.status == "ISSUED":
        loan.status = "RETURNED"
        loan.returned_on = timezone.localdate()
        loan.save(update_fields=["status", "returned_on"])
        book = Book.objects.select_for_update().get(pk=loan.book_id)
        book.available_copies += 1
        book.save(update_fields=["available_copies"])
        messages.success(request, f"Book returned. Late fine: ₹{loan.fine}.")
    return redirect("my_loans")
