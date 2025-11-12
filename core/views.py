from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from .serializers import BookSerializer
from .models import Book
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.exceptions import ValidationError




def index(request):
    return HttpResponse('Salom Akmal')

@api_view()
def rest_hello(request:Request):
    print(request.query_params)
    return Response({'text:',"Salom Akmal"})

@api_view(['POST','GET'])
def books(request:Request):
    if request.method == 'POST':
        serializer = BookSerializer(data = request.data)
        if   serializer.is_valid():
            serializer.save()

            return Response(serializer.data,status=status.HTTP_201_CREATED)
        else:
            print( serializer.errors) 
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    else:
        books = Book.objects.all()
        serializer = BookSerializer(books,many = True)
        return  Response(serializer.data)

@api_view(['GET', 'PUT', 'DELETE'])
def book_detail(request: Request, pk: int):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response({'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = BookSerializer(book)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        book.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer


class Books(APIView):
    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Kitob muvaffaqiyatli qo'shildi","book": serializer.data},status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    def get(self, request):
        
        author = request.query_params.get('author', None)

        if author:
            books = Book.objects.filter(author=author)
        else:
            books = Book.objects.all()

        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)


class BooksDetail(APIView):
    def get_object(self, pk):
        try:
            return Book.objects.get(pk=pk)
        except Book.DoesNotExist:
            return None 
        
    def get(self, request, pk):
        book = self.get_object(pk)
        if book is None:
            return Response({'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = BookSerializer(book)
        return Response(serializer.data)

    def put(self, request, pk):
        book = self.get_object(pk)
        if book is None:
            return Response({'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Kitob ma'lumotlari yangilandi",
                "book": serializer.data
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        book = self.get_object(pk)
        if book is None:
            return Response({'error': 'Book not found'}, status=status.HTTP_404_NOT_FOUND)
        book.delete()
        return Response({"message": "Kitob o'chirildi"}, status=status.HTTP_204_NO_CONTENT)
