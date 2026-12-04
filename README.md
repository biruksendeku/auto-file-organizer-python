# Auto File Organizer (Python)

Auto File Organizer is a Django application that accepts file uploads and
stores them in folders named for their file extension. Uploaded files receive
unique server-generated names.

This repository is the Python/Django migration of the original
[Express/Node.js project](https://github.com/biruksendeku/auto-file-organizer).

## Requirements

- Python 3.15+
- Django 6.1

## Setup

Create and activate a virtual environment, install dependencies, and copy the
environment example:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install django
Copy-Item .env.example .env
```

Available environment variables:

| Variable | Description | Example |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | Django secret key | `change-me` |
| `DJANGO_DEBUG` | Enable Django debug mode | `true` |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated allowed hosts | `localhost,127.0.0.1` |
| `MAX_FILE_SIZE` | Maximum upload size in megabytes | `100` |

Apply migrations and start the development server:

```powershell
python manage.py migrate
python manage.py runserver 8000
```

Open [http://localhost:8000/organize](http://localhost:8000/organize).

## Tests

```powershell
python manage.py test
```

## Upload endpoint

`POST /organize` accepts a `multipart/form-data` request with one file in the
`file` field:

```powershell
curl.exe -F "file=@document.pdf" http://localhost:8000/organize
```

Files must have a filename extension. The default maximum upload size is 100 MB.
Set `MAX_FILE_SIZE` in megabytes to change it. Files are saved in
`uploads/<extension>/`, and `GET /api/uploads` returns their directory tree.
The results page is available at [http://localhost:8000/results](http://localhost:8000/results).