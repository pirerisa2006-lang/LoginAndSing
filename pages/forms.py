from django import forms
from django.core.files.uploadedfile import UploadedFile

from .models import Page

MAX_IMAGE_MB = 5


class PageForm(forms.ModelForm):
    """Edición: la foto es opcional (se conserva la actual si no se sube otra)."""

    class Meta:
        model = Page
        fields = ['title', 'content', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título de la página'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 8, 'placeholder': 'Escribe el contenido…'}),
            'image': forms.FileInput(attrs={'class': 'form-control-file', 'accept': 'image/*'}),
        }

    def clean_image(self):
        image = self.cleaned_data.get('image')
        # Solo se valida el tamaño de archivos recién subidos, no el que ya está guardado.
        if isinstance(image, UploadedFile) and image.size > MAX_IMAGE_MB * 1024 * 1024:
            raise forms.ValidationError(f'La foto no puede pesar más de {MAX_IMAGE_MB} MB.')
        return image


class PageCreateForm(PageForm):
    """Creación: la foto es obligatoria."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['image'].required = True
