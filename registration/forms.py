from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Profile


class UserCreationFormWithEmail(UserCreationForm):
    """Registro con email obligatorio y único."""
    email = forms.EmailField(required=True, help_text='Obligatorio, 254 caracteres como máximo y debe ser válido.')

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('El email ya está registrado, prueba con otro.')
        return email


class EmailOrUsernameAuthenticationForm(AuthenticationForm):
    """Login con nombre de usuario o correo electrónico."""
    username = forms.CharField(
        label='Usuario o correo electrónico',
        max_length=254,
        widget=forms.TextInput(attrs={'autofocus': True}),
    )
    error_messages = {
        **AuthenticationForm.error_messages,
        'invalid_login': 'Usuario o correo y contraseña incorrectos, prueba de nuevo.',
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # AuthenticationForm lo limita a 150 (largo del username); un correo puede ser más largo.
        self.fields['username'].max_length = 254
        self.fields['username'].widget.attrs['maxlength'] = 254


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['avatar', 'bio', 'address', 'phone', 'link']
        widgets = {
            'avatar': forms.ClearableFileInput(attrs={'class': 'form-control-file mt-3'}),
            'bio': forms.Textarea(attrs={'data-editable': 'true', 'class': 'form-control mt-3', 'rows': 3, 'placeholder': 'Biografía'}),
            'address': forms.TextInput(attrs={'data-editable': 'true', 'class': 'form-control mt-3', 'placeholder': 'Dirección', 'autocomplete': 'street-address'}),
            'phone': forms.TextInput(attrs={'data-editable': 'true', 'class': 'form-control mt-3', 'placeholder': 'Celular (ej. 0991234567)', 'type': 'tel', 'autocomplete': 'tel'}),
            'link': forms.URLInput(attrs={'data-editable': 'true', 'class': 'form-control mt-3', 'placeholder': 'Enlace'}),
        }


class EmailForm(forms.ModelForm):
    email = forms.EmailField(required=True, help_text='Obligatorio, 254 caracteres como máximo y debe ser válido.')

    class Meta:
        model = User
        fields = ['email']

    def clean_email(self):
        email = self.cleaned_data['email']
        # excluir al propio usuario: puede guardar su mismo email sin error
        if 'email' in self.changed_data and User.objects.filter(email__iexact=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('El email ya está registrado, prueba con otro.')
        return email
