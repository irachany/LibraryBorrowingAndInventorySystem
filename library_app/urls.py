from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Book CRUD
    path('books/', views.book_list, name='book_list'),
    path('books/add/', views.book_create, name='book_create'),
    path('books/edit/<int:pk>/', views.book_update, name='book_update'),
    path('books/delete/<int:pk>/', views.book_delete, name='book_delete'),

    # Member CRUD
    path('members/', views.member_list, name='member_list'),
    path('members/add/', views.member_create, name='member_create'),
    path('members/edit/<int:pk>/', views.member_update, name='member_update'),
    path('members/delete/<int:pk>/', views.member_delete, name='member_delete'),

    # BorrowRecord CRUD
    path('borrow-records/', views.borrowrecord_list, name='borrowrecord_list'),
    path('borrow-records/add/', views.borrowrecord_create, name='borrowrecord_create'),
    path('borrow-records/edit/<int:pk>/', views.borrowrecord_update, name='borrowrecord_update'),
    path('borrow-records/delete/<int:pk>/', views.borrowrecord_delete, name='borrowrecord_delete'),
]