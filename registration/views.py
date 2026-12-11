from django import forms
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse, reverse_lazy
from django.utils.decorators import method_decorator
from django.views.generic import CreateView
from django.views.generic.edit import UpdateView

from .forms import EmailForm, EmailOrUsernameAuthenticationForm, ProfileForm, UserCreationFormWithEmail
from .models import Profile


class SignUpView(CreateView):
    form_class = UserCreationFormWithEmail
    template_name = 'registration/signup.html'

    def get_success_url(self):
        return reverse('login') + '?register'

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['username'].widget = forms.TextInput(attrs={'class': 'form-control mb-2', 'placeholder': 'Nombre de usuario'})
        form.fields['email'].widget = forms.EmailInput(attrs={'class': 'form-control mb-2', 'placeholder': 'Dirección email'})
        form.fields['password1'].widget = forms.PasswordInput(attrs={'class': 'form-control mb-2', 'placeholder': 'Contraseña'})
        form.fields['password2'].widget = forms.PasswordInput(attrs={'class': 'form-control mb-2', 'placeholder': 'Repite la contraseña'})
        for f in form.fields.values():
            f.label = ''
        return form


@method_decorator(login_required, name='dispatch')
class ProfileUpdate(UpdateView):
    form_class = ProfileForm
    template_name = 'registration/profile_form.html'

    def get_success_url(self):
        return reverse('profile') + '?ok'

    def get_object(self):
        # recupera el perfil del usuario o lo crea si no existe
        profile, _ = Profile.objects.get_or_create(user=self.request.user)
        return profile


@method_decorator(login_required, name='dispatch')
class EmailUpdate(UpdateView):
    form_class = EmailForm
    success_url = reverse_lazy('profile_email')
    template_name = 'registration/profile_email_form.html'

    def get_object(self):
        return self.request.user

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['email'].widget = forms.EmailInput(attrs={'class': 'form-control mb-2', 'placeholder': 'Email'})
        return form


class LoginView(auth_views.LoginView):
    """Inicio de sesión con usuario o correo."""
    authentication_form = EmailOrUsernameAuthenticationForm
    template_name = 'registration/login.html'


class PasswordChange(SuccessMessageMixin, auth_views.PasswordChangeView):
    """Cambio de contraseña (requiere sesión); al terminar vuelve al perfil con un aviso."""
    template_name = 'registration/password_change_form.html'
    success_url = reverse_lazy('profile')
    success_message = '¡Listo! Tu contraseña fue actualizada correctamente.'
