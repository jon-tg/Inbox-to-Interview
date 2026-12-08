from django.http import HttpResponse
from django.utils.html import format_html_join

from Applications.models import Application

def index(request):
    applications = Application.objects.order_by("-date_applied")
    rows = format_html_join(
        "",
        "<p>{} at {} — {}</p>",
        ((app.role, app.company, app.status) for app in applications),
    )
    return HttpResponse(rows or "No applications yet.")