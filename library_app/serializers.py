from rest_framework import serializers

from .models import Book
from .models import Member
from .models import BorrowRecord


class BookSerializer(serializers.ModelSerializer):

    borrowed_copies = serializers.ReadOnlyField()

    class Meta:

        model = Book

        fields = [

            "id",

            "title",

            "author",

            "isbn",

            "total_copies",

            "available_copies",

            "borrowed_copies",

            "cover_image",

        ]


class MemberSerializer(serializers.ModelSerializer):

    class Meta:

        model = Member

        fields = "__all__"


class BorrowRecordSerializer(serializers.ModelSerializer):

    book_title = serializers.ReadOnlyField(
        source="book.title"
    )

    member_name = serializers.SerializerMethodField()

    status = serializers.ReadOnlyField()

    overdue_days = serializers.ReadOnlyField()

    class Meta:

        model = BorrowRecord

        fields = [

            "id",

            "book",

            "book_title",

            "member",

            "member_name",

            "borrow_date",

            "due_date",

            "return_date",

            "status",

            "overdue_days",

        ]

    def get_member_name(self, obj):

        return f"{obj.member.first_name} {obj.member.last_name}"