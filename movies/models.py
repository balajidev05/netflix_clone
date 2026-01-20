from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid

# Choices
AGE_CHOICES = (
    ('ALL', 'ALL'),
    ('KIDS', 'KIDS')
)

MOVIE_CHOICES = (
    ('seasonal', 'Seasonal'),
    ('single', 'Single')
)

# Custom User
class CustomUser(AbstractUser):
    profiles = models.ManyToManyField('Profile', blank=True)
    favourites = models.ManyToManyField('Movie', blank=True, related_name='favourited_by')
    likes = models.ManyToManyField('Movie', blank=True, related_name='liked_by')

# Profile
class Profile(models.Model):
    name = models.CharField(max_length=100)
    age_limit = models.CharField(max_length=10, choices=AGE_CHOICES)
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    avatar = models.CharField(max_length=200, blank=True, default='/static/assets/default-avatar.jpg')

    def __str__(self):
        return self.name

    def get_avatar_url(self):
        return self.avatar or '/static/assets/default-avatar.jpg'


# Movie & Video
class Movie(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    uuid = models.UUIDField(default=uuid.uuid4)
    type = models.CharField(choices=MOVIE_CHOICES, max_length=10)
    videos = models.ManyToManyField('Video')
    image = models.ImageField(upload_to='covers')
    age_limit = models.CharField(choices=AGE_CHOICES, max_length=10)

    def __str__(self):
        return self.title

class Video(models.Model):
    title = models.CharField(max_length=100)
    file = models.FileField(upload_to='movie')

    def __str__(self):
        return self.title




