# MediaHub

A Django-based local media hub for sharing photos, videos, and documents.

## Features

- Upload and manage photos, videos, and documents
- Clean, responsive web interface with Tailwind CSS
- Admin interface for content management
- Download media files individually
- Modern card-based layout

## Installation

1. Clone the repository:
```bash
git clone https://github.com/2cyprian/MediaHub.git
cd MediaHub
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run migrations:
```bash
python manage.py migrate
```

6. Create a superuser (optional):
```bash
python manage.py createsuperuser
```

7. Start the development server:
```bash
python manage.py runserver
```

8. Visit `http://127.0.0.1:8000` in your browser

## Usage

- Access the main interface at `/`
- View photos only at `/photos/`
- View videos only at `/videos/`
- View documents only at `/files/`
- Access admin interface at `/admin/`

## Project Structure

- `media/` - Main Django app
- `mediahub/` - Django project settings
- `media/templates/` - HTML templates
- `media/models.py` - Database models for Photo, Video, Document
- `media/views.py` - View functions
- `media/admin.py` - Admin configuration

## Models

- **Media** (Abstract base class)
  - `title`: CharField
  - `uploaded_at`: DateTimeField
  - `is_active`: BooleanField

- **Photo** (extends Media)
  - `image`: ImageField

- **Video** (extends Media)
  - `file`: FileField

- **Document** (extends Media)
  - `file`: FileField

## License

This project is open source and available under the [MIT License](LICENSE).