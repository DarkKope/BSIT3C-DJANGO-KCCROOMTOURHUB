from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from apps.Tour import views as tour_views

admin.site.index = tour_views.custom_admin_index

urlpatterns = [
    # Must be declared before admin.site.urls, otherwise the admin resolver
    # treats "save-home-settings" as an app label and returns 404.
    path('admin/save-home-settings/', tour_views.save_home_page_settings, name='save_home_settings'),
    path('admin/save-about-settings/', tour_views.save_about_page_settings, name='save_about_settings'),
    path('admin/', admin.site.urls),
    path('', tour_views.landing_page, name='landing'),
    path('dashboard/', tour_views.dashboard, name='dashboard'),
    path('rooms/', tour_views.rooms_page, name='rooms'),
    path('about/', tour_views.about_page, name='about'),
    path('tour/<int:tour_id>/', tour_views.view_room, name='view_room'),
]

# Uploaded 360 panoramas live in MEDIA_ROOT; Django only serves them itself
# while DEBUG is on, which is how this project runs locally.
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)