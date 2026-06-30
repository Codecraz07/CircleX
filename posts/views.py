from django.shortcuts import render, redirect
from .models import Post


def create_post(request):

    if request.method == "POST":

        image = request.FILES.get('image')

        caption = request.POST.get('caption')


        Post.objects.create(

            user=request.user,

            image=image,

            caption=caption

        )


        return redirect('/')


    return render(
        request,
        "posts/create_post.html"
    )

from django.shortcuts import redirect


def like_post(request,id):

    post = Post.objects.get(id=id)


    if request.user in post.likes.all():

        post.likes.remove(request.user)

    else:

        post.likes.add(request.user)


    return redirect("/")



from .models import Comment


def add_comment(request,id):

    post = Post.objects.get(id=id)

    if request.method == "POST":

        text = request.POST.get("comment")

        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )


    return redirect("/")

def comments(request,id):

    post = Post.objects.get(id=id)

    if request.method=="POST":

        text=request.POST.get("comment")

        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )


    comments = post.comments.all()


    return render(
        request,
        "comments.html",
        {
            "post":post,
            "comments":comments
        }
    )


from django.contrib.auth.models import User
from accounts.models import Message
from django.shortcuts import redirect



def send_post(request,user_id,post_id):

    receiver = User.objects.get(
        id=user_id
    )


    Message.objects.create(

        sender=request.user,

        receiver=receiver,

        post_id=post_id,

        text="Shared a post"

    )


    return redirect("/")