from django.core.management.base import BaseCommand
from library_app.models import Book


class Command(BaseCommand):
    help = "Synchronize available copies with borrow records"

    def handle(self, *args, **kwargs):

        books = Book.objects.all()

        for book in books:

            borrowed = book.borrow_records.filter(
                return_date__isnull=True
            ).count()

            book.available_copies = book.total_copies - borrowed

            if book.available_copies < 0:
                book.available_copies = 0

            book.save()

            self.stdout.write(
                self.style.SUCCESS(
                    f"{book.title}: "
                    f"Available={book.available_copies}, "
                    f"Borrowed={borrowed}"
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Inventory synchronized successfully."
            )
        )