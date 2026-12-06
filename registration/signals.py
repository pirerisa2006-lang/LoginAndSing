from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Profile


@receiver(post_save, sender=User)
def ensure_profile_exists(sender, instance, **kwargs):
    """Crea el perfil automáticamente cuando se crea un usuario."""
    if kwargs.get('created'):
        Profile.objects.get_or_create(user=instance)
