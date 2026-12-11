from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('core.urls')),
    path('pages/', include('pages.urls')),
    path('admin/', admin.site.urls),
    # Nuestro registro, login (usuario o correo), perfil y cambio de contraseña.
    # Va ANTES que el auth de Django para que sus vistas tengan prioridad.
    path('accounts/', include('registration.urls')),
    # Auth de Django: logout, password_reset...
    path('accounts/', include('django.contrib.auth.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
