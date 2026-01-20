from movies.models import Movie, Video, Profile, CustomUser

from django.contrib import admin

# Register models
admin.site.register(Movie)
admin.site.register(Video)
admin.site.register(Profile)
admin.site.register(CustomUser)
