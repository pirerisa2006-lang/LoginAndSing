from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils.decorators import method_decorator


class LoginRequiredMixin:
    """
    Mixin de identificación: solo usuarios autenticados pueden usar la vista.
    Si no hay sesión, redirige a settings.LOGIN_URL (?next=<url pedida>).
    """

    @method_decorator(login_required)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)


class LoginPromptMixin:
    """
    Si no hay sesión NO se muestra el contenido: se muestra una página con un
    botón que lleva al inicio de sesión (y vuelve aquí después de entrar).
    """
    login_prompt_template = 'pages/login_required.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return render(request, self.login_prompt_template, {'next': request.get_full_path()})
        return super().dispatch(request, *args, **kwargs)
