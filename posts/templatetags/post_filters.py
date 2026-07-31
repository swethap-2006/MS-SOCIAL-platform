from django import template

register = template.Library()


@register.filter
def user_liked(post, user):
    """Check if a user has liked a post."""
    if not user.is_authenticated:
        return False
    return post.likes.filter(user=user).exists()
