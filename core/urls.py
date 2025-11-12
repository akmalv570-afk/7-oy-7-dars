from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('hello/', views.rest_hello, name='rest_hello'),
    
    path('books/', views.Books.as_view(), name='books'),
    path('books/<int:pk>/', views.BooksDetail.as_view(), name='book_detail'),
]

