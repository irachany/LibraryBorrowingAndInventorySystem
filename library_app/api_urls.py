from django.urls import path

from .api_views import (
    BookListCreateAPIView,
    BookRetrieveUpdateDestroyAPIView,
    MemberListCreateAPIView,
    MemberRetrieveUpdateDestroyAPIView,
    BorrowRecordListCreateAPIView,
    BorrowRecordRetrieveUpdateDestroyAPIView,
    CurrentlyBorrowedBooksAPIView,
)


urlpatterns = [

    # ==========================================
    # BOOK API
    # ==========================================

    path(
        "books/",
        BookListCreateAPIView.as_view(),
        name="api_books",
    ),

    path(
        "books/<int:pk>/",
        BookRetrieveUpdateDestroyAPIView.as_view(),
        name="api_book_detail",
    ),

    path(
        "books/currently-borrowed/",
        CurrentlyBorrowedBooksAPIView.as_view(),
        name="api_currently_borrowed_books",
    ),


    # ==========================================
    # MEMBER API
    # ==========================================

    path(
        "members/",
        MemberListCreateAPIView.as_view(),
        name="api_members",
    ),

    path(
        "members/<int:pk>/",
        MemberRetrieveUpdateDestroyAPIView.as_view(),
        name="api_member_detail",
    ),


    # ==========================================
    # BORROW RECORD API
    # ==========================================

    path(
        "borrow-records/",
        BorrowRecordListCreateAPIView.as_view(),
        name="api_borrow_records",
    ),

    path(
        "borrow-records/<int:pk>/",
        BorrowRecordRetrieveUpdateDestroyAPIView.as_view(),
        name="api_borrow_record_detail",
    ),

]