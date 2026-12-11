from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
from django.db.models import Q


class EmailOrUsernameBackend(ModelBackend):
    """
    Autentica con nombre de usuario o con correo electrónico (sin distinguir
    mayúsculas en el correo). El campo del formulario sigue llamándose "username".
    """

    def authenticate(self, request, username=None, password=None, **kwargs):
        User = get_user_model()
        if username is None:
            username = kwargs.get(User.USERNAME_FIELD)
        if username is None or password is None:
            return None

        candidates = User._default_manager.filter(
            Q(username__iexact=username) | Q(email__iexact=username)
        ).order_by('pk')

        for user in candidates:
            if user.check_password(password) and self.user_can_authenticate(user):
                return user

        # Mismo coste de tiempo cuando el usuario no existe (evita enumerar cuentas).
        User().set_password(password)
        return None
