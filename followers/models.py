from django.db import models


class Follow(models.Model):
    class Meta:
        app_label = 'followers'
        managed = False
