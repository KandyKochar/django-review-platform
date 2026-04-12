from email.policy import default
import pdb
import requests
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Movie, Review
from .forms import ReviewForm

# Define a static list of courses to simulate database-like data
courses_array = [
    {"id": 1, "name": "Python"},
    {"id": 2, "name": "JavaScript"},
    {"id": 3, "name": "C"},
]

# Basic view to return a simple HTTP response for testing routing
def base(request):
    return HttpResponse("<h2>Base Page</h2>")


# View responsible for rendering the Contact Us page template
def contact(request):
    return render(request, "contact.html")


# View to display available courses by passing course data to the template
def courses(request):
    print(courses_array)
    return render(request, "courses.html", {"courses": courses_array})


# View to dynamically generate an image URL using user-provided parameters
def generate_image(request):
    if request.method == "POST":
        print(request.POST)
        width = request.POST.get("width")
        height = request.POST.get("height")
        blur = request.POST.get("blur") or 0
        grayscale = request.POST.get("grayscale")
        param_string = ""
        blur = blur if int(blur) >= 1 and int(blur) <= 10 else None
        if blur and grayscale:
            param_string += f"?blur={blur}&grayscale"
        elif blur:
            param_string += f"?blur={blur}"
        elif grayscale:
            param_string += "?grayscale"
        picsum_url = f"https://picsum.photos/{width}/{height}{param_string}"
        print(picsum_url)
        return render(request, "generate_image.html", {"picsum_url": picsum_url})
    return render(request, "generate_image.html")


def get_xkcd(request):
    comic_url = "https://xkcd.com/info.0.json"
    comic = None
    error_message = None
    comic_id = ""
    if request.method == "POST":
        comic_id = request.POST.get("comic_id", "").strip()
        if comic_id:
            comic_url = f"https://xkcd.com/{comic_id}/info.0.json"
    try:
        response = requests.get(comic_url, timeout=10)
        response.raise_for_status()
        comic = response.json()
    except:
        error_message = "Invalid comic ID or API error."
    return render(request, "get_xkcd.html", {
        "comic": comic,
        "error_message": error_message,
        "comic_id": comic_id
    })


def get_dog(request):
    image_urls = []
    error_message = None
    breed = ""
    sub_breed = ""
    url = "https://dog.ceo/api/breeds/image/random"
    if request.method == "POST":
        breed = request.POST.get("breed", "").strip().lower()
        sub_breed = request.POST.get("sub_breed", "").strip().lower()
        if breed and sub_breed:
            url = f"https://dog.ceo/api/breed/{breed}/{sub_breed}/images"
        elif breed:
            url = f"https://dog.ceo/api/breed/{breed}/images"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data["status"] == "success":
            if isinstance(data["message"], list):
                image_urls = data["message"][:10]
            else:
                image_urls = [data["message"]]
        else:
            error_message = "No dog images found."
    except:
        error_message = "Error fetching dog images."
    return render(request, "get_dog.html", {
        "image_urls": image_urls,
        "error_message": error_message,
        "breed": breed,
        "sub_breed": sub_breed
    })


def generate_qr_code(request):
    qr_url = None
    error_message = None
    width = "200"
    height = "200"
    value = ""
    if request.method == "POST":
        width = request.POST.get("width", "").strip()
        height = request.POST.get("height", "").strip()
        value = request.POST.get("value", "").strip()
        if width and height and value:
            qr_url = f"https://image-charts.com/chart?cht=qr&chs={width}x{height}&chl={value}"
        else:
            error_message = "All fields are required."
    return render(request, "generate_qr_code.html", {
        "qr_url": qr_url,
        "error_message": error_message,
        "width": width,
        "height": height,
        "value": value
    })


# ---- Review Views ----

def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    reviews = movie.reviews.all()
    return render(request, 'movie_detail.html', {'movie': movie, 'reviews': reviews})

@login_required
def add_review(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.movie = movie
            review.user = request.user
            review.save()
            messages.success(request, 'Review added successfully!')
            return redirect('movie_detail', pk=movie_id)
    else:
        form = ReviewForm()
    return render(request, 'add_review.html', {'form': form, 'movie': movie})

def review_detail(request, pk):
    review = get_object_or_404(Review, pk=pk)
    return render(request, 'review_detail.html', {'review': review})

@login_required
def edit_review(request, pk):
    review = get_object_or_404(Review, pk=pk)
    if review.user != request.user:
        messages.error(request, 'You can only edit your own reviews.')
        return redirect('review_detail', pk=pk)
    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            messages.success(request, 'Review updated successfully!')
            return redirect('review_detail', pk=pk)
    else:
        form = ReviewForm(instance=review)
    return render(request, 'edit_review.html', {'form': form, 'review': review})

@login_required
def delete_review(request, pk):
    review = get_object_or_404(Review, pk=pk)
    if review.user != request.user:
        messages.error(request, 'You can only delete your own reviews.')
        return redirect('review_detail', pk=pk)
    if request.method == 'POST':
        movie_id = review.movie.id
        review.delete()
        messages.success(request, 'Review deleted successfully!')
        return redirect('movie_detail', pk=movie_id)
    return render(request, 'delete_review.html', {'review': review})