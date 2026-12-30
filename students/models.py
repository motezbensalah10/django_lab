
import os
import uuid
from django.db import models


def upload_picture(instance, filename):
    ext = os.path.splitext(filename)[1]
    return f"members/{uuid.uuid4().hex}{ext}"


class Member(models.Model):
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)

    twitter = models.CharField(
        max_length=255, null=True, blank=True
    )

    linkedin = models.CharField(
        max_length=255, null=True, blank=True
    )

    facebook = models.CharField(
        max_length=255, null=True, blank=True
    )

    website = models.CharField(
        max_length=255, null=True, blank=True
    )

    picture = models.FileField(
        upload_to=upload_picture,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.full_name
