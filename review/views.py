from django.shortcuts import render
from .forms import ReviewForm
from .models import Review

def add_review(request):
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = ReviewForm()
    
    return render(request, 'review/add_review.html', {'form': form})

def display_reviews(request):
    reviews = Review.objects.all()
    return render(request, 'review/display.html', {'reviews': reviews})

# Create your views here.
