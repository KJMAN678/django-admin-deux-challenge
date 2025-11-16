from django.contrib import admin
from django.urls import path, include
from djadmin import site

urlpatterns = [
    path("admin/", admin.site.urls),
    path("djadmin/", include(site.urls)),
    path("", include("book.urls")),
]
