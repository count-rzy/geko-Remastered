# Django REST JWT Authentication

Standalone local Django project using the built-in User model, DRF and Simple JWT. All API views are functions decorated with `@api_view`. No class-based API views, ViewSets or routers are used.

```sh
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 127.0.0.1:8027
```

| Method | Endpoint | Action |
| --- | --- | --- |
| POST | `/api/register/` | Create a user |
| POST | `/api/login/` | Obtain access and refresh JWTs |
| GET | `/api/profile/` | Read your profile |
| PUT | `/api/profile/` | Update supplied username/email/password fields |
| DELETE | `/api/profile/` | Delete your account |
| POST | `/api/token/refresh/` | Optional access-token renewal |

Register example:

```json
{"username":"alex","email":"alex@example.com","password":"12345678"}
```

Login accepts `username` and `password`, returning `access` and `refresh`. For profile requests send:

```text
Authorization: Bearer <access>
```

Passwords are stored with Django's password hasher and never returned. Passwords must be 8–128 characters. Registration requires a valid email and a unique username; case variants are also rejected. Profile PUT accepts any subset of the three supported fields. Users can only access their own profile. A password change invalidates existing access tokens; log in again using the new password. Refresh accepts `{"refresh":"<refresh>"}`. Access tokens last 15 minutes and refresh tokens 1 day. Missing/invalid authentication on profile returns 401.

```sh
python manage.py createsuperuser
python manage.py test
python manage.py check
```

Admin: http://127.0.0.1:8027/admin/ . No accounts, passwords or tokens are bundled. Data is saved in the local SQLite database and survives server restarts; that database is ignored by Git. Without `DJANGO_SECRET_KEY`, a random development key is generated per process, so tokens become invalid on restart. Set a persistent random environment key if you need tokens to survive restarts. `DJANGO_DEBUG` defaults to 1 for local development; `DJANGO_DB_PATH` can override the database path.
