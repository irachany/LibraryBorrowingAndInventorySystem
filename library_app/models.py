from datetime import timedelta, date

from django.db import models
from django.core.exceptions import ValidationError


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    isbn = models.CharField(max_length=20, unique=True)

    total_copies = models.PositiveIntegerField(default=1)
    available_copies = models.PositiveIntegerField(default=1)

    cover_image = models.ImageField(
        upload_to="book_covers/",
        blank=True,
        null=True,
    )

    def save(self, *args, **kwargs):

        # New book
        if self.pk is None:
            self.available_copies = self.total_copies

        # Existing book
        else:
            old_book = Book.objects.get(pk=self.pk)

            difference = self.total_copies - old_book.total_copies

            if difference != 0:
                self.available_copies += difference

            # Prevent negative available copies
            if self.available_copies < 0:
                raise ValidationError(
                    "Total copies cannot be less than borrowed copies."
                )

        super().save(*args, **kwargs)

    @property
    def borrowed_copies(self):
        return self.total_copies - self.available_copies

    def __str__(self):
        return self.title
    @property
    def borrowed_copies(self):
        return self.total_copies - self.available_copies

    def __str__(self):
        return self.title


class Member(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    address = models.TextField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class BorrowRecord(models.Model):
    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='borrow_records'
    )

    member = models.ForeignKey(
        Member,
        on_delete=models.CASCADE,
        related_name='borrow_records'
    )

    borrow_date = models.DateField()
    due_date = models.DateField(blank=True, null=True)
    return_date = models.DateField(blank=True, null=True)

    def clean(self):

        # Return date cannot be before borrow date
        if self.return_date and self.return_date < self.borrow_date:
            raise ValidationError(
                "Return date cannot be earlier than borrow date."
            )

        # Only check copies when creating a new borrow
        if self.pk is None and self.book.available_copies <= 0:
            raise ValidationError(
                f"No copies available for '{self.book.title}'."
            )

    def save(self, *args, **kwargs):

        is_new = self.pk is None

        previous_return_date = None

        if not is_new:
            previous_return_date = BorrowRecord.objects.get(
                pk=self.pk
            ).return_date

        # Automatically calculate due date
        self.due_date = self.borrow_date + timedelta(days=14)

        self.full_clean()

        super().save(*args, **kwargs)

        # Borrowing
        if is_new:
            self.book.available_copies -= 1
            self.book.save()

        # Returning (only the first time)
        elif (
            previous_return_date is None
            and self.return_date is not None
        ):
            self.book.available_copies += 1
            self.book.save()

    def delete(self, *args, **kwargs):

        # If the book is still borrowed,
        # restore the available copy.
        if self.return_date is None:
            self.book.available_copies += 1
            self.book.save()

        super().delete(*args, **kwargs)

    @property
    def status(self):

        today = date.today()

        if self.return_date:

            if self.return_date <= self.due_date:
                return "Returned"

            return "Returned Late"

        if today > self.due_date:
            return "Overdue"

        return "Borrowed"

    @property
    def overdue_days(self):

        today = date.today()

        if self.return_date:

            if self.return_date > self.due_date:
                return (self.return_date - self.due_date).days

            return 0

        if today > self.due_date:
            return (today - self.due_date).days

        return 0

    def __str__(self):
        return f"{self.member} borrowed {self.book}"
