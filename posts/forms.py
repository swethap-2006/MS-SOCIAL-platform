from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('caption', 'image')
        widgets = {
            'caption': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Write something amazing...'}),
        }
