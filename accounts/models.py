from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    bio = models.TextField(
        max_length=200,
        blank=True
    )

    profile_image = models.ImageField(
        upload_to="profile/",
        default="default.jpg"
    )


    def __str__(self):
        return self.user.username

from django.contrib.auth.models import User
from django.db import models



class Message(models.Model):

    sender = models.ForeignKey(
        User,
        related_name="sent_messages",
        on_delete=models.CASCADE
    )


    receiver = models.ForeignKey(
        User,
        related_name="received_messages",
        on_delete=models.CASCADE
    )


    post = models.ForeignKey(
        "posts.Post",
        null=True,
        blank=True,
        on_delete=models.CASCADE
    )


    text = models.TextField(
        blank=True
    )


    created = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return self.sender.username    

class Follow(models.Model):

    follower = models.ForeignKey(
        User,
        related_name="following",
        on_delete=models.CASCADE
    )

    following = models.ForeignKey(
        User,
        related_name="followers",
        on_delete=models.CASCADE
    )


    created = models.DateTimeField(
        auto_now_add=True
    )

    


    def __str__(self):
        return f"{self.follower} follows {self.following}"    

from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User


@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):

    if created:
        Profile.objects.create(user=instance)    