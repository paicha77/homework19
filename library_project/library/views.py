from django.shortcuts import render

from django.db.models import (
    Count,
    Avg,
    Max,
    Min,
    Sum,
    F,
    Q,
    DecimalField,
    ExpressionWrapper
)

from .models import Author, Book, Publisher


def home(request):


    authors_count = Author.objects.annotate(
        book_count=Count('books')
    )



    authors_average = Author.objects.annotate(
        average_pages=Avg('books__pages')
    )


    publishers_max = Publisher.objects.annotate(
        max_price=Max('books__price')
    )



    publishers_min = Publisher.objects.annotate(
        min_price=Min('books__price')
    )


    price_statistics = Book.objects.aggregate(
        minimum=Min('price'),
        average=Avg('price'),
        maximum=Max('price'),
        total=Sum('price')
    )



    books_new_price = Book.objects.annotate(
        new_price=ExpressionWrapper(
            F('price') * 1.20,
            output_field=DecimalField(
                max_digits=10,
                decimal_places=2
            )
        )
    )



    publishers_count = Publisher.objects.annotate(
        book_count=Count('books')
    )



    authors_max_pages = Author.objects.annotate(
        max_pages=Max('books__pages')
    )



    pages_statistics = Book.objects.aggregate(
        total_pages=Sum('pages'),
        average_pages=Avg('pages'),
        minimum_pages=Min('pages'),
        maximum_pages=Max('pages')
    )



    authors_big_books = Author.objects.annotate(
        big_books=Count(
            'books',
            filter=Q(books__pages__gt=300)
        )
    ).filter(
        big_books__gte=1
    )


    context = {
        'authors_count': authors_count,
        'authors_average': authors_average,
        'publishers_max': publishers_max,
        'publishers_min': publishers_min,
        'price_statistics': price_statistics,
        'books_new_price': books_new_price,
        'publishers_count': publishers_count,
        'authors_max_pages': authors_max_pages,
        'pages_statistics': pages_statistics,
        'authors_big_books': authors_big_books,
    }

    return render(request, 'library/results.html', context)
