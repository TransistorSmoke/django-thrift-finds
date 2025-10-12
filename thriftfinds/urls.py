from django.contrib import admin
from django.urls import path, include

# Set in order to access what we set in setting, this case, the media settings that are added
from django.conf import settings

from django.conf.urls.static import static
from django.urls import include
from django.views.generic.base import RedirectView

urlpatterns = [
    path("account/", include("account.urls")),
    path("admin/", admin.site.urls),
    path("products/", include("products.urls")),
    path("", RedirectView.as_view(pattern_name="dashboard"))
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)