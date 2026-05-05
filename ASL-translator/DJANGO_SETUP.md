# Django Backend Setup

## Installation

From the project root, install dependencies:

```bash
pip install -r backend/requirements.txt
```

## Database Setup

From the `backend/` directory, run migrations:

```bash
python manage.py migrate
```

Create a superuser for Django admin:

```bash
python manage.py createsuperuser
```

## Running the Server

From the `backend/` directory:

```bash
python manage.py runserver 0.0.0.0:8000
```

Or with Gunicorn:

```bash
gunicorn asl_translator.wsgi:application --bind 0.0.0.0:8000
```

## API Endpoints

- **Auth**: `POST /api/users/register/`, `POST /api/users/login/`
- **Sessions**: `POST /api/sessions/`, `GET /api/sessions/`, `POST /api/sessions/<id>/end/`
- **Uploads**: `POST /api/uploads/predict/`, `GET /api/uploads/`
- **Admin**: `http://localhost:8000/admin/`

## Running Frontend

From the `frontend/` directory:

```bash
npm install
npm run dev
```

Access at `http://localhost:5173`
