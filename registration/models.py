from django.contrib.auth.models import User
from django.core.validators import RegexValidator
from django.db import models

phone_validator = RegexValidator(
    r'^\+?[0-9 ()-]{7,20}$',
    'Escribe un número válido, por ejemplo 0991234567 o +593 99 123 4567.',
)


def custom_upload_to(instance, filename):
    """Guarda el avatar como profiles/<usuario>/<archivo>."""
    return f'profiles/{instance.user.username}/{filename}'


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to=custom_upload_to, null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    address = models.CharField('Dirección', max_length=255, blank=True, default='')
    phone = models.CharField('Celular', max_length=20, blank=True, default='', validators=[phone_validator])
    link = models.URLField(max_length=200, null=True, blank=True)

    class Meta:
        ordering = ['user__username']

    def __str__(self):
        return f'Perfil de {self.user.username}'
