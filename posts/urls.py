from django.urls import path
from . import views


urlpatterns = [

    path(
        "create/",
        views.create_post,
        name="create_post"
    ),


    path(
        "like/<int:id>/",
        views.like_post,
        name="like_post"
    ),


   path(
"comment/<int:id>/",
views.comments,
name="comments"
),


path(
"send/<int:user_id>/<int:post_id>/",
views.send_post,
name="send_post"
),

]