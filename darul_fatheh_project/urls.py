
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse


def health_check(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),

    # Main Website
    path('', include('admin_panel.urls')),

    # Render Health Check
    path('health/', health_check, name='health_check'),
]

# Media and static files during local development
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )

    urlpatterns += static(
        settings.STATIC_URL,
        document_root=settings.STATIC_ROOT
    )


handler404 = 'admin_panel.views.page404'
