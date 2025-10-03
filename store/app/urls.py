from django.contrib import admin
from django.urls import include, path
from app.settings import DEBUG


urlpatterns = [
    path("", include("main.urls", namespace="main")),
    path("admin/", admin.site.urls),
    path("catalog/", include("goods.urls", namespace="catalog")),
]


if DEBUG:
    from debug_toolbar.toolbar import debug_toolbar_urls

    urlpatterns += debug_toolbar_urls()
