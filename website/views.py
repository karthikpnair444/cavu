from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Contact, Event, Notice, Offering, Page, Timing


def page(request, slug):
    current = get_object_or_404(Page, slug=slug, published=True)
    context = {
        "page": current,
        "sections": current.sections.filter(published=True),
        "photos": current.photos.filter(published=True),
    }
    if slug == "home":
        context["notices"] = Notice.objects.filter(published=True).filter(
            Q(show_until__isnull=True) | Q(show_until__gte=timezone.localdate()))
    if slug == "home" or current.kind == "timings":
        context["timings"] = Timing.objects.filter(published=True)
    if current.kind == "offerings":
        context["offerings"] = Offering.objects.filter(published=True)
    if current.kind == "events":
        context["events"] = Event.objects.filter(published=True)
    if current.kind == "contacts":
        context["contacts"] = Contact.objects.filter(published=True)
    context["show_map"] = current.kind == "map" or current.slug == "vazhi"
    return render(request, "website/page.html", context)
