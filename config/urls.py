from django.contrib import admin
from django.urls import path, include
from . import views

from django.conf import settings
from django.conf.urls.static import static

from django.urls import path, include


urlpatterns = [

    path('admin/', admin.site.urls),

    path(
        'account/',
        include('accounts.urls')
    ),

    path(
        '',
        views.home,
        name="home"
    ),

    path(
    'post/',
    include('posts.urls')
),

   

]

urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)