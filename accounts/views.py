from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from .models import Profile
from .models import Follow


def signup(request):

    if request.method == "POST":

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']


        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )


        return redirect('login')


    return render(request,'accounts/signup.html')


def login_view(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']


        user = authenticate(
            request,
            username=username,
            password=password
        )


        if user is not None:

            login(request, user)

            return redirect('/')


    return render(request, 'accounts/login.html')


from django.shortcuts import render, redirect
from .models import Profile


def upload_profile(request):

    if request.method == "POST":

        image = request.FILES.get('image')

        profile = Profile.objects.get(
            user=request.user
        )

        profile.profile_image = image

        profile.save()

        return redirect(
    'profile',
    user_id=request.user.id
)


    return render(
        request,
        "accounts/upload_profile.html"
    )



def upload_story(request):

    if request.method == "POST":

        image = request.FILES.get('image')

        # अभी story save नहीं करेंगे
        # बाद में Story model बनाएंगे

        return redirect(
    'profile',
    user_id=request.user.id
)


    return render(
        request,
        "accounts/upload_story.html"
    )


from django.contrib.auth.models import User
from .models import Follow
from django.shortcuts import redirect



def follow_user(request,user_id):

    user = User.objects.get(
        id=user_id
    )


    follow = Follow.objects.filter(
        follower=request.user,
        following=user
    )


    if follow.exists():

        follow.delete()

    else:

        Follow.objects.create(

            follower=request.user,

            following=user

        )


    return redirect(request.META.get('HTTP_REFERER'))


from django.contrib.auth.models import User
from django.shortcuts import render


from posts.models import Post


def profile(request, user_id):

    user = User.objects.get(
        id=user_id
    )


    posts = Post.objects.filter(
        user=user
    )


    followers = Follow.objects.filter(
        following=user
    ).count()


    following = Follow.objects.filter(
        follower=user
    ).count()



    return render(
        request,
        "accounts/profile.html",
        {
            "profile": user.profile,
            "posts": posts,
            "followers": followers,
            "following": following
        }
    )

from django.contrib.auth import logout


def settings_page(request):

    return render(request, "accounts/settings.html")



def logout_user(request):

    logout(request)

    return redirect("login")