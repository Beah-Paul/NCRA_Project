"""ncra_project URL configuration: minimal, with media/static serving in DEBUG."""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

    
# Admin branding
admin.site.site_header = "NCRA National Identity Management"
admin.site.site_title = "NCRA Admin Portal"
admin.site.index_title = "System Administration & Oversight"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('verification.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)