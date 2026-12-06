from django.urls import reverse, reverse_lazy
from django.views.generic import DetailView, ListView
from django.views.generic.edit import CreateView, DeleteView, UpdateView

from .mixins import LoginRequiredMixin
from .models import Page


# Vistas públicas
class PageListView(ListView):
    model = Page


class PageDetailView(DetailView):
    model = Page


# Vistas protegidas con el mixin de identificación
class PageCreate(LoginRequiredMixin, CreateView):
    model = Page
    fields = ['title', 'content', 'order']
    success_url = reverse_lazy('pages:pages')


class PageUpdate(LoginRequiredMixin, UpdateView):
    model = Page
    fields = ['title', 'content', 'order']
    template_name_suffix = '_update_form'

    def get_success_url(self):
        return reverse('pages:update', args=[self.object.pk]) + '?ok'


class PageDelete(LoginRequiredMixin, DeleteView):
    model = Page
    success_url = reverse_lazy('pages:pages')
