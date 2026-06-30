from django.urls import path
from . import views


urlpatterns = [

    path(
        'signup/',
        views.signup,
        name="signup"
    ),

    path(
        'login/',
        views.login_view,
        name="login"
    ),

    path(
        "profile/<int:user_id>/",
         views.profile,
         name="profile"
),

    path(
    'profile/upload/',
    views.upload_profile,
    name="upload_profile"
),


path(
    'story/upload/',
    views.upload_story,
    name="upload_story"
),

path(
"follow/<int:user_id>/",
views.follow_user,
name="follow_user"
),

path(
"settings/",
views.settings_page,
name="settings"
),

path(
"logout/",
views.logout_user,
name="logout"
),

]