# webplayground

## Puesta en marcha
```
pip install -r requirements.txt
python manage.py makemigrations pages registration
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Desarrollo vs producción (settings.py)
| | Desarrollo (por defecto) | Producción |
|---|---|---|
| Variable | `DJANGO_ENV=development` | `DJANGO_ENV=production` |
| DEBUG | True | False |
| Correo | consola (se imprime en la terminal) | SMTP (`EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, ...) |
| Otros | — | `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `collectstatic` |

## Rutas
- `/accounts/signup/` registro · `/accounts/login/` · `/accounts/logout/` (POST)
- `/accounts/password_reset/` restaurar contraseña · `/accounts/password_change/`
- `/accounts/profile/` perfil · `/accounts/profile/email/`
- `/pages/` lista pública; `create/`, `update/<id>/`, `delete/<id>/` requieren sesión (mixin en `pages/mixins.py`)
