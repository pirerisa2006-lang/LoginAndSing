from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator


class LoginRequiredMixin:
    """
    Mixin de identificación: solo usuarios autenticados pueden usar la vista.
    Si no hay sesión, redirige a settings.LOGIN_URL (?next=<url pedida>).
    """

    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)
