from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post
from comments.forms import CommentForm
from comments.models import Comment
from likes.models import Like


def home(request):
    posts = Post.objects.select_related('author').prefetch_related('comments', 'likes').all()
    form = PostForm()
    comment_form = CommentForm()
    return render(request, 'posts/home.html', {'posts': posts, 'form': form, 'comment_form': comment_form})


def post_detail(request, pk):
    post = get_object_or_404(Post.objects.select_related('author').prefetch_related('comments__author', 'likes').all(), pk=pk)
    comment_form = CommentForm()
    return render(request, 'posts/post_detail.html', {'post': post, 'comment_form': comment_form})


@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post created successfully.')
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'posts/create_post.html', {'form': form})


@login_required
def edit_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        messages.error(request, 'You can only edit your own posts.')
        return redirect('home')
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully.')
            return redirect('home')
    else:
        form = PostForm(instance=post)
    return render(request, 'posts/edit_post.html', {'form': form, 'post': post})


@login_required
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        messages.error(request, 'You can only delete your own posts.')
        return redirect('home')
    post.delete()
    messages.success(request, 'Post deleted successfully.')
    return redirect('home')


@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(post=post, author=request.user, content=form.cleaned_data['content'])
            messages.success(request, 'Comment added.')
    return redirect('home')


@login_required
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    like, created = Like.objects.get_or_create(post=post, user=request.user)
    if not created:
        like.delete()
        messages.info(request, 'Like removed.')
    else:
        messages.success(request, 'Post liked.')
    return redirect('home')


def search_users(request):
    query = request.GET.get('q', '')
    users = []
    if query:
        from django.contrib.auth import get_user_model

        User = get_user_model()
        users = User.objects.filter(username__icontains=query).exclude(username=request.user.username) if request.user.is_authenticated else User.objects.filter(username__icontains=query)
    return render(request, 'posts/search_results.html', {'query': query, 'users': users})
