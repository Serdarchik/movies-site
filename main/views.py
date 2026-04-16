from django.shortcuts import render, get_object_or_404
from .models import *



def main(request):
    all_movies = Movies.objects.all()
    return render(request, 'main/main.html', {'all_movies' : all_movies})

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movies, id=movie_id)
    return render(request, 'main/movie.html', {'movie': movie})