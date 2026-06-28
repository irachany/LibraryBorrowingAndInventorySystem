"""
URL configuration for library_project project.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [

    # Django Admin
    path(
        "admin/",
        admin.site.urls,
    ),

    # Website
    path(
        "",
        include("library_app.urls"),
    ),

    # REST API
    path(
        "api/",
        include("library_app.api_urls"),
    ),

]

# Serve uploaded media files during development
if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )