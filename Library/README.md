# Library Website - Django Beginner Project

A simple Django website demonstrating URL routing, function-based views, templates, template inheritance, and static files.

## Features

- **URL Routing**: Clean URL patterns for home, about, and contact pages
- **Function-Based Views**: Simple views that render templates
- **Template Inheritance**: Base template with navigation and content blocks
- **Static Files**: CSS styling and images served through Django
- **Database Integration**: Basic Book model with admin interface

## Project Structure

```
Library/
├── manage.py
├── Library/          # Project settings
├── pages/            # App with views, models, URLs
├── templates/        # HTML templates
└── static/           # CSS and images
```

## Setup Instructions

1. **Create Virtual Environment**
   ```bash
   python -m venv .venv
   ```

2. **Activate Virtual Environment**
   ```bash
   # Windows
   .venv\Scripts\activate

   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install django
   ```

4. **Run Migrations**
   ```bash
   python manage.py migrate
   ```

5. **Start Development Server**
   ```bash
   python manage.py runserver
   ```

6. **Open in Browser**
   Visit: http://127.0.0.1:8000/

## Pages

- **Home** (`/`): Welcome message
- **About** (`/about/`): Information about the website
- **Contact** (`/contact/`): Sample contact information
- **Admin** (`/admin/`): Django admin interface (login required)

## Admin Access

Create a superuser to access the admin:
```bash
python manage.py createsuperuser
```

## Notes

- Replace `static/images/library.jpg` with a real image file
- The project uses SQLite for simplicity
- All code includes comments for learning purposes