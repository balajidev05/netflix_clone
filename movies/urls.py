from django.urls import path
from .views import ProfileList, AddProfile, DeleteProfile, MovieList, Home
from . import views

app_name = 'movies'

urlpatterns = [
    path('', Home.as_view(), name='home'),  # Landing page
    path('profiles/', ProfileList.as_view(), name='profile_list'),  # Profiles page
    path('profiles/add/', AddProfile.as_view(), name='add_profile'),
    path('profiles/delete/<int:profile_id>/', DeleteProfile.as_view(), name='delete_profile'),
    path('movies/', MovieList.as_view(), name='movie_list'),
    path('movies/<uuid:uuid>/', views.movie_detail, name='movie_detail'),
    path('<uuid:uuid>/play/', views.movie_play, name='movie_play'),
    path('movies/<int:movie_id>/favourite/', views.toggle_favourite, name='toggle_favourite'),
    path('movies/<int:movie_id>/like/', views.toggle_like, name='toggle_like'),
]