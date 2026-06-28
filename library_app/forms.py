from django import forms
from .models import Book, Member, BorrowRecord


class BookForm(forms.ModelForm):

    class Meta:
        model = Book

        fields = [
            "title",
            "author",
            "isbn",
            "total_copies",
            "cover_image",
        ]

        widgets = {
            "title": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "author": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "isbn": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "total_copies": forms.NumberInput(
                attrs={"class": "form-control", "min": 1}
            ),
            "cover_image": forms.ClearableFileInput(
                attrs={"class": "form-control"}
            ),
        }


class MemberForm(forms.ModelForm):

    class Meta:
        model = Member
        fields = "__all__"

        widgets = {
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "phone": forms.TextInput(attrs={"class": "form-control"}),
            "address": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                }
            ),
        }


class BorrowRecordForm(forms.ModelForm):

    class Meta:
        model = BorrowRecord

        fields = [
            "book",
            "member",
            "borrow_date",
            "return_date",
        ]

        widgets = {
            "book": forms.Select(attrs={"class": "form-select"}),
            "member": forms.Select(attrs={"class": "form-select"}),
            "borrow_date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date",
                }
            ),
            "return_date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date",
                }
            ),
        }

    def clean(self):

        cleaned_data = super().clean()

        borrow_date = cleaned_data.get("borrow_date")
        return_date = cleaned_data.get("return_date")
        book = cleaned_data.get("book")

        if borrow_date and return_date:
            if return_date < borrow_date:
                raise forms.ValidationError(
                    "Return date cannot be earlier than borrow date."
                )

        if self.instance.pk is None:
            if book and book.available_copies <= 0:
                raise forms.ValidationError(
                    f'"{book.title}" has no available copies.'
                )

        return cleaned_data