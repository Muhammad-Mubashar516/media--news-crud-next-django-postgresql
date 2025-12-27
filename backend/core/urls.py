from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
# Imports
from rest_framework.routers import DefaultRouter
from upload_app.views import ProfileViewSet

# Router Setup
router = DefaultRouter()
router.register(r'profiles', ProfileViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)), # API ka rasta
]

# Media URL Setup (Jo pehle kiya tha, wesa hi rehne dein)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)