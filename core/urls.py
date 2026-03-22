from django.contrib import admin
from django.urls import path
from weather.views import index

urlpatterns = [
    # Correction ici : on utilise 'admin.site.urls' et non 'admin.site.admin_site.urls'
    path('admin/', admin.site.urls),
    path('', index, name='index'),
]