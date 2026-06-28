from datetime import date

from django.contrib import messages
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.core.paginator import Paginator
from .forms import BookForm, BorrowRecordForm, MemberForm
from .models import Book, BorrowRecord, Member



# ==========================================
# HOME DASHBOARD
# ==========================================

def home(request):

    total_books = Book.objects.count()

    total_members = Member.objects.count()

    borrowed_books = BorrowRecord.objects.filter(
        return_date__isnull=True
    ).count()

    overdue_books = BorrowRecord.objects.filter(
        return_date__isnull=True,
        due_date__lt=date.today()
    ).count()

    available_books = Book.objects.aggregate(
        Sum("available_copies")
    )["available_copies__sum"] or 0

    context = {

        "total_books": total_books,

        "total_members": total_members,

        "borrowed_books": borrowed_books,

        "available_books": available_books,

        "overdue_books": overdue_books,

    }

    return render(
        request,
        "home.html",
        context,
    )


# ==========================================
# BOOK CRUD
# ==========================================

def book_list(request):

    query = request.GET.get("q", "")

    books = Book.objects.all()

    if query:

        books = books.filter(

            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(isbn__icontains=query)

        )

    books = books.order_by("title")

    total_books = books.count()

    total_copies = books.aggregate(
        Sum("total_copies")
    )["total_copies__sum"] or 0

    available_copies = books.aggregate(
        Sum("available_copies")
    )["available_copies__sum"] or 0

    borrowed_copies = total_copies - available_copies

    paginator = Paginator(books, 5)

    page_number = request.GET.get("page")

    books = paginator.get_page(page_number)

    context = {

        "books": books,

        "query": query,

        "total_books": total_books,

        "total_copies": total_copies,

        "available_copies": available_copies,

        "borrowed_copies": borrowed_copies,

    }

    return render(
        request,
        "books/book_list.html",
        context,
    )

def book_create(request):

    if request.method == "POST":

        form = BookForm(
            request.POST,
            request.FILES,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Book added successfully."
            )

            return redirect("book_list")

    else:

        form = BookForm()

    return render(
        request,
        "books/book_form.html",
        {
            "form": form,
        },
    )


def book_update(request, pk):

    book = get_object_or_404(
        Book,
        pk=pk,
    )

    if request.method == "POST":

        form = BookForm(
            request.POST,
            request.FILES,
            instance=book,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Book updated successfully."
            )

            return redirect("book_list")

    else:

        form = BookForm(
            instance=book,
        )

    return render(
        request,
        "books/book_form.html",
        {
            "form": form,
        },
    )


def book_delete(request, pk):

    book = get_object_or_404(
        Book,
        pk=pk,
    )

    if request.method == "POST":

        book.delete()

        messages.success(
            request,
            "Book deleted successfully."
        )

        return redirect("book_list")

    return render(
        request,
        "books/book_delete.html",
        {
            "book": book,
        },
    )
# ==========================================
# MEMBER CRUD
# ==========================================

def member_list(request):

    query = request.GET.get("q", "")

    members = Member.objects.all()

    if query:

        members = members.filter(

            Q(first_name__icontains=query) |

            Q(last_name__icontains=query) |

            Q(email__icontains=query) |

            Q(phone__icontains=query)

        )

    members = members.order_by(
        "first_name",
        "last_name",
    )

    total_members = members.count()

    paginator = Paginator(
        members,
        5
    )

    page_number = request.GET.get("page")

    members = paginator.get_page(page_number)

    context = {

        "members": members,

        "query": query,

        "total_members": total_members,

    }

    return render(
        request,
        "members/member_list.html",
        context,
    )

def member_create(request):

    if request.method == "POST":

        form = MemberForm(
            request.POST,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Member added successfully."
            )

            return redirect("member_list")

    else:

        form = MemberForm()

    return render(
        request,
        "members/member_form.html",
        {
            "form": form,
        },
    )


def member_update(request, pk):

    member = get_object_or_404(
        Member,
        pk=pk,
    )

    if request.method == "POST":

        form = MemberForm(
            request.POST,
            instance=member,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Member updated successfully."
            )

            return redirect("member_list")

    else:

        form = MemberForm(
            instance=member,
        )

    return render(
        request,
        "members/member_form.html",
        {
            "form": form,
        },
    )


def member_delete(request, pk):

    member = get_object_or_404(
        Member,
        pk=pk,
    )

    if request.method == "POST":

        member.delete()

        messages.success(
            request,
            "Member deleted successfully."
        )

        return redirect("member_list")

    return render(
        request,
        "members/member_delete.html",
        {
            "member": member,
        },
    )
# ==========================================
# BORROW RECORD CRUD
# ==========================================

def borrowrecord_list(request):

    query = request.GET.get("q", "")

    records = BorrowRecord.objects.select_related(
        "book",
        "member",
    )

    if query:

        records = records.filter(

            Q(book__title__icontains=query) |

            Q(member__first_name__icontains=query) |

            Q(member__last_name__icontains=query)

        )

    records = records.order_by(
        "-borrow_date"
    )

    paginator = Paginator(
        records,
        5
    )

    page_number = request.GET.get("page")

    records = paginator.get_page(page_number)

    context = {

        "records": records,

        "query": query,

    }

    return render(
        request,
        "borrowrecords/borrowrecord_list.html",
        context,
    )

def borrowrecord_create(request):

    if request.method == "POST":

        form = BorrowRecordForm(
            request.POST,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Borrow record created successfully."
            )

            return redirect("borrowrecord_list")

    else:

        form = BorrowRecordForm()

    return render(
        request,
        "borrowrecords/borrowrecord_form.html",
        {
            "form": form,
        },
    )


def borrowrecord_update(request, pk):

    record = get_object_or_404(
        BorrowRecord,
        pk=pk,
    )

    if request.method == "POST":

        form = BorrowRecordForm(
            request.POST,
            instance=record,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Borrow record updated successfully."
            )

            return redirect("borrowrecord_list")

    else:

        form = BorrowRecordForm(
            instance=record,
        )

    return render(
        request,
        "borrowrecords/borrowrecord_form.html",
        {
            "form": form,
        },
    )


def borrowrecord_delete(request, pk):

    record = get_object_or_404(
        BorrowRecord,
        pk=pk,
    )

    if request.method == "POST":

        record.delete()

        messages.success(
            request,
            "Borrow record deleted successfully."
        )

        return redirect("borrowrecord_list")

    return render(
        request,
        "borrowrecords/borrowrecord_delete.html",
        {
            "record": record,
        },
    )