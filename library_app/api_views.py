from rest_framework import filters
from rest_framework import generics

from .models import Book
from .models import Member
from .models import BorrowRecord

from .serializers import BookSerializer
from .serializers import MemberSerializer
from .serializers import BorrowRecordSerializer


# ==========================================
# BOOK API
# ==========================================

class BookListCreateAPIView(generics.ListCreateAPIView):

    queryset = Book.objects.all().order_by("title")

    serializer_class = BookSerializer

    filter_backends = [

        filters.SearchFilter,
        filters.OrderingFilter,

    ]

    search_fields = [

        "title",
        "author",
        "isbn",

    ]

    ordering_fields = [

        "title",
        "author",
        "isbn",
        "total_copies",
        "available_copies",

    ]

    ordering = ["title"]

class BookRetrieveUpdateDestroyAPIView(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = Book.objects.all()

    serializer_class = BookSerializer


# ==========================================
# MEMBER API
# ==========================================

class MemberListCreateAPIView(
    generics.ListCreateAPIView
):

    queryset = Member.objects.all().order_by(
        "first_name",
        "last_name",
    )

    serializer_class = MemberSerializer

    filter_backends = [

        filters.SearchFilter,
        filters.OrderingFilter,

    ]

    search_fields = [

        "first_name",
        "last_name",
        "email",
        "phone",

    ]

    ordering_fields = [

        "first_name",
        "last_name",
        "email",

    ]

    ordering = ["first_name"]

class MemberRetrieveUpdateDestroyAPIView(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = Member.objects.all()

    serializer_class = MemberSerializer


# ==========================================
# BORROW RECORD API
# ==========================================

class BorrowRecordListCreateAPIView(
    generics.ListCreateAPIView
):

    queryset = BorrowRecord.objects.select_related(
        "book",
        "member",
    ).order_by(
        "-borrow_date"
    )

    serializer_class = BorrowRecordSerializer

    filter_backends = [

        filters.SearchFilter,
        filters.OrderingFilter,

    ]

    search_fields = [

        "book__title",
        "member__first_name",
        "member__last_name",

    ]

    ordering_fields = [

        "borrow_date",
        "due_date",
        "return_date",

    ]

    ordering = ["-borrow_date"]

class BorrowRecordRetrieveUpdateDestroyAPIView(
    generics.RetrieveUpdateDestroyAPIView
):

    queryset = BorrowRecord.objects.select_related(
        "book",
        "member",
    )

    serializer_class = BorrowRecordSerializer


# ==========================================
# CURRENTLY BORROWED BOOKS
# Assignment Requirement
# ==========================================

class CurrentlyBorrowedBooksAPIView(
    generics.ListAPIView
):

    serializer_class = BorrowRecordSerializer

    def get_queryset(self):

        return BorrowRecord.objects.filter(
            return_date__isnull=True
        ).select_related(
            "book",
            "member",
        ).order_by(
            "-borrow_date"
        )