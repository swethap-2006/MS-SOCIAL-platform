from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProfileUpdateForm
from .models import Follow, Profile
from posts.models import Post


@login_required
def profile_view(request):
    profile = request.user.profile
    return render(request, 'posts/profile.html', {'profile': profile})


@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=profile)
    return render(request, 'posts/edit_profile.html', {'form': form, 'profile': profile})


def user_profile(request, username):
    profile_user = get_object_or_404(Profile, user__username=username)
    posts = Post.objects.filter(author=profile_user.user).select_related('author')
    is_following = False
    if request.user.is_authenticated:
        is_following = Follow.objects.filter(follower=request.user, followed=profile_user.user).exists()
    context = {
        'profile': profile_user,
        'posts': posts,
        'is_following': is_following,
    }
    return render(request, 'posts/user_profile.html', context)


@login_required
def follow_user(request, username):
    target = get_object_or_404(Profile, user__username=username).user
    if target == request.user:
        messages.info(request, 'You cannot follow yourself.')
        return redirect('user_profile', username=username)
    follow, created = Follow.objects.get_or_create(follower=request.user, followed=target)
    if created:
        messages.success(request, 'You are now following this user.')
    else:
        messages.info(request, 'You already follow this user.')
    return redirect('user_profile', username=username)


@login_required
def unfollow_user(request, username):
    target = get_object_or_404(Profile, user__username=username).user
    deleted, _ = Follow.objects.filter(follower=request.user, followed=target).delete()
    if deleted:
        messages.success(request, 'You unfollowed this user.')
    else:
        messages.info(request, 'You were not following this user.')
    return redirect('user_profile', username=username)
