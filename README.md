# Django Review Platform

A Django web application with multiple integrated features: movie reviews, course listings, external API integrations, and QR code generation.

## Overview
Multi-feature Django project demonstrating real-world integrations including REST API consumption, image generation, QR code creation, and a full review system with CRUD operations.

## Features
- Movie review system with create, edit, delete operations
- Course listing and detail pages
- External API integration (dog images, XKCD comics)
- AI image generation endpoint
- QR code generation
- SQLite database with Django ORM
- Django admin interface

## Technologies Used
- **Framework:** Django
- **Language:** Python 3
- **Database:** SQLite (Django ORM)
- **External APIs:** Dog API, XKCD, image generation service

## Project Structure
```
manage.py
base/                   # Main Django app
+-- models.py           # Review and Course models
+-- views.py            # All view functions
+-- urls.py             # App URL routing
+-- forms.py            # Django forms
+-- migrations/         # Database migrations

templates/              # HTML templates
+-- layout.html         # Base template with navbar
+-- courses.html        # Course listing
+-- movie_detail.html   # Movie and review detail
+-- add_review.html     # Add/edit review form
+-- get_dog.html        # Random dog image page
+-- get_xkcd.html       # XKCD comic viewer
+-- generate_image.html # AI image generation page
+-- generate_qr_code.html  # QR code generator

week10/                 # Django project config
+-- settings.py
+-- urls.py
```

## Getting Started
```bash
pip install django
python manage.py migrate
python manage.py runserver
```

## Author
Kandy Kochar
