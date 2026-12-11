from django.shortcuts import render

from pages.models import Page


def home(request):
    # Las páginas solo se muestran a usuarios con sesión iniciada.
    latest = Page.objects.all()[:3] if request.user.is_authenticated else []
    return render(request, "core/home.html", {"latest_pages": latest})
