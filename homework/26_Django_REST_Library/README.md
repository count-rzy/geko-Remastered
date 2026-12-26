# Django REST Library

Python 3.10+ (tested with Python 3.14), Django and DRF. This is a standalone local project with its own SQLite database. All API views use functions and `@api_view`; there are no ViewSets or routers.

```sh
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 127.0.0.1:8026
```

Open http://127.0.0.1:8026/api/ for the browsable API.

| Method | Endpoint | Action |
| --- | --- | --- |
| GET, POST | `/api/books/` | List / create |
| GET, PUT, DELETE | `/api/books/<id>/` | Read / replace / delete |
| GET | `/api/books/search/?author=John` | Case-insensitive author substring search |
| GET | `/api/books/largest/` | Largest page count (oldest id wins a tie) |
| GET | `/api/books/statistics/` | Totals and averages |

POST example:

```json
{"title":"Example Book","author":"John Smith","description":"An example book.","pages":200,"price":"12.50"}
```

`is_available` defaults to true. `id` and `created_at` are read-only. Pages must be at least 1, price must be nonnegative with at most two decimal places. PUT expects the full set of required fields. List/search responses have `count` and `results`; empty results also include a message. Largest returns 404 if empty. Empty statistics return 0 totals and null average.

```sh
python manage.py createsuperuser
python manage.py test
python manage.py check
```

Admin: http://127.0.0.1:8026/admin/ . No accounts or credentials are bundled. API CRUD is intentionally unauthenticated for this local exercise. Debug is enabled by default; use a persistent `DJANGO_SECRET_KEY` environment value and configure deployment settings before any deployment. Without that environment key, the development secret is randomly regenerated per process. `DJANGO_DB_PATH` can override the local database path. Database files and virtual environments are ignored by Git.
