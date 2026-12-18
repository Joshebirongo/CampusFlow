from django.contrib import admin
from django.urls import include, path

from .views import HealthCheckView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/health/", HealthCheckView.as_view(), name="health-check"),
    path("api/v1/", include("apps.identity.urls")),
    path("api/v1/", include("apps.academics.urls")),
    path("api/v1/", include("apps.assignments.urls")),
    path("api/v1/", include("apps.resources.urls")),
    path("api/v1/", include("apps.announcements.urls")),
    path("api/v1/", include("apps.notifications.urls")),
]
