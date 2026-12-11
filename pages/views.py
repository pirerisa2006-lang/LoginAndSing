from django.urls import reverse, reverse_lazy
from django.views.generic import DetailView, ListView
from django.views.generic.edit import CreateView, DeleteView, UpdateView

from .forms import PageCreateForm, PageForm
from .mixins import LoginPromptMixin, LoginRequiredMixin
from .models import Page


# Lista y detalle: solo con sesión iniciada (si no, se muestra el botón de login)
class PageListView(LoginPromptMixin, ListView):
    model = Page


class PageDetailView(LoginPromptMixin, DetailView):
    model = Page


# Vistas protegidas con el mixin de identificación
class PageCreate(LoginRequiredMixin, CreateView):
    model = Page
    form_class = PageCreateForm
    success_url = reverse_lazy('pages:pages')


class PageUpdate(LoginRequiredMixin, UpdateView):
    model = Page
    form_class = PageForm
    template_name_suffix = '_update_form'

    def get_success_url(self):
        return reverse('pages:update', args=[self.object.pk]) + '?ok'


class PageDelete(LoginRequiredMixin, DeleteView):
    model = Page
    success_url = reverse_lazy('pages:pages')
