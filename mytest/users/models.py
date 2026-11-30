from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    s_moderator = models.BooleanField(default=False)
    email = models.EmailField()
    image=models.ImageField(upload_to='user_images',null=True,blank=True)
    ctl_all=models.JSONField(blank=True,null=True)
