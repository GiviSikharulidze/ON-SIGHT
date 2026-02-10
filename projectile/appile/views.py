from django.shortcuts import render, get_object_or_404
from rest_framework.response import Response
from rest_framework.decorators import api_view, renderer_classes
from rest_framework.renderers import TemplateHTMLRenderer
from .models import Books, Movies
from django.db.models import Q

def home_view(request):
    return render(request, 'appile/home.html')

@api_view(['GET'])
@renderer_classes([TemplateHTMLRenderer])
def book_list(request):
    query = request.GET.get('q')
    if query:
        books = Books.objects.filter(Q(title__icontains=query) | Q(author__icontains=query))
    else:
        books = Books.objects.all()
    return Response({'books': books}, template_name='appile/books_list.html')

@api_view(['GET'])
@renderer_classes([TemplateHTMLRenderer])
def book_detail(request, pk):
    book = get_object_or_404(Books, pk=pk)
    return Response({'book': book}, template_name='appile/book_detail.html')

def movie_list(request):
    query = request.GET.get('q')
    if query:
        movies = Movies.objects.filter(Q(title__icontains=query) | Q(director__icontains=query))
    else:
        movies = Movies.objects.all()
    return render(request, 'appile/movies_list.html', {'movies': movies})

@api_view(['GET'])
@renderer_classes([TemplateHTMLRenderer])
def movie_detail(request, pk):
    movie = get_object_or_404(Movies, pk=pk)
    return Response({'movie': movie}, template_name='appile/movie_detail.html')