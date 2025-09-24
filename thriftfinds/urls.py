from django.contrib import admin
from django.urls import path, include

# Set in order to access what we set in setting, this case, the media settings that are added
from django.conf import settings

from django.conf.urls.static import static
from django.urls import include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("products.urls"))
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)