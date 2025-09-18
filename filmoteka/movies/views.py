from django.shortcuts import render
from .models import Film
from django.db.models import Q

def index(request):
    films = Film.objects.all()

    search_film = request.GET.get('search', '')
    if search_film:
        films = films.fillter(
            Q(name__icontains=search_film) |
            Q(director__icontains=search_film)
        )
    else:
        films = Film.objects.all()
    context = {
        'films': films,
        'search_film': search_film,
    }

    return render(request, 'index.html', {'films': films})


def advanced_search(request):
    films = Film.objects.all()

    genre = request.GET.get('genre', '')
    year_min = request.GET.get('year_min', '')
    year_max = request.GET.get('year_max', '')
    rating_min = request.GET.get('rating_min', '')
    rating_max = request.GET.get('rating_max', '')

    if genre:
        films = films.filter(genre__iexact=genre)

    if year_min.isdigit():
        films = films.filter(year__gte=int(year_min))
    if year_max.isdigit():
        films = films.filter(year__lte=int(year_max))

    try:
        if rating_min:
            films = films.filter(rating__gte=float(rating_min))
        if rating_max:
            films = films.filter(rating__lte=float(rating_max))
    except ValueError:
        pass

    genres = Film.objects.values_list('genre', flat=True).distinct()

    context = {
        'films': films,
        'genres': genres,
        'selected_genre': genre,
        'year_min': year_min,
        'year_max': year_max,
        'rating_min': rating_min,
        'rating_max': rating_max,
    }

    return render(request, 'advanced_search.html', {'films': films})