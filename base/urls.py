from django.urls import path
from . import views

urlpatterns = [
    # Existing routes
    path('', views.base, name='base'),
    path('contact/', views.contact, name='contact'),
    path('courses/', views.courses, name='courses'),
    path('generate_image/', views.generate_image, name='generate_image'),

    # Lab routes
    path('get_xkcd/', views.get_xkcd, name='get_xkcd'),
    path('get_dog/', views.get_dog, name='get_dog'),
    path('generate_qr_code/', views.generate_qr_code, name='generate_qr_code'),

    # Review routes
    path('movie/<int:pk>/', views.movie_detail, name='movie_detail'),
    path('movie/<int:movie_id>/add-review/', views.add_review, name='add_review'),
    path('review/<int:pk>/', views.review_detail, name='review_detail'),
    path('review/<int:pk>/edit/', views.edit_review, name='edit_review'),
    path('review/<int:pk>/delete/', views.delete_review, name='delete_review'),
]