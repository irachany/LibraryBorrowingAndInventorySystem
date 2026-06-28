from django.contrib import admin
from .models import Book, Member, BorrowRecord


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "total_copies",
        "available_copies",
        "borrowed_copies",
    )

    readonly_fields = (
        "borrowed_copies",
    )


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = (
        "first_name",
        "last_name",
        "email",
    )


@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = (
        "book",
        "member",
        "borrow_date",
        "due_date",
        "return_date",
        "status",
        "overdue_days",
    )

    readonly_fields = (
        "due_date",
    )

    list_filter = (
        "borrow_date",
        "due_date",
        "return_date",
    )

    search_fields = (
        "book__title",
        "member__first_name",
        "member__last_name",
    )