from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.templatetags.static import static
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from .models import Profile, Movie

from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

# -------------------------
# Home Page
# -------------------------
class Home(View):
    def get(self, request):
        # Redirect logged-in users to profiles page
        if request.user.is_authenticated:
            return redirect('movies:profile_list')

        trending_range = range(10)  # For dummy trending section
        return render(request, 'index.html', {'trending_range': trending_range})

# -------------------------
# Profile List Page
# -------------------------
class ProfileList(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        profiles = request.user.profiles.all()
        return render(request, 'profilelist.html', {'profiles': profiles})

# -------------------------
# Add Profile Page
# -------------------------
class AddProfile(LoginRequiredMixin, View):
    def get(self, request):
        default_avatars = [
            static('assets/avatar1.jpg'),
            static('assets/avatar2.jpg'),
            static('assets/avatar3.jpg'),
            static('assets/avatar4.jpg'),
        ]
        return render(request, 'add_profile.html', {'default_avatars': default_avatars})

    def post(self, request):
        name = request.POST.get('name', '').strip()
        avatar = request.POST.get('avatar', '')
        age_limit = request.POST.get('age_limit', 'ALL')

        default_avatars = [
            static('assets/avatar1.jpg'),
            static('assets/avatar2.jpg'),
            static('assets/avatar3.jpg'),
            static('assets/avatar4.jpg'),
        ]

        if not name:
            error = "Please enter a profile name"
            return render(request, 'add_profile.html', {'error': error, 'default_avatars': default_avatars})

        if age_limit not in dict(Profile._meta.get_field('age_limit').choices):
            error = "Invalid maturity level selected"
            return render(request, 'add_profile.html', {'error': error, 'default_avatars': default_avatars})

        if not avatar:
            avatar = static('assets/default-avatar.jpg')

        profile = Profile.objects.create(name=name, avatar=avatar, age_limit=age_limit)
        request.user.profiles.add(profile)

        return redirect('movies:profile_list')

# -------------------------
# Delete Profile
# -------------------------
class DeleteProfile(LoginRequiredMixin, View):
    def post(self, request, profile_id, *args, **kwargs):
        profile = get_object_or_404(Profile, id=profile_id)
        if profile in request.user.profiles.all():
            profile.delete()
            return JsonResponse({'success': True})
        return JsonResponse({'success': False}, status=403)

# -------------------------
# Movie List Page
# -------------------------
class MovieList(LoginRequiredMixin, View):
    def get(self, request):
        profile_id = request.GET.get('profile_id')
        movies = Movie.objects.all()

        if profile_id:
            profile = request.user.profiles.filter(uuid=profile_id).first()
            if profile:
                if profile.age_limit == 'KIDS':
                    movies = movies.filter(age_limit='KIDS')
                # else ALL: show all movies

        return render(request, 'movie_list.html', {'movies': movies, 'profile_id': profile_id})
    

def movie_detail(request, uuid):
    movie = get_object_or_404(Movie, uuid=uuid)
    return render(request, 'movie_detail.html', {'movie': movie})


def movie_play(request, uuid):
    movie = get_object_or_404(Movie, uuid=uuid)
    return render(request, 'movie_play.html', {'movie': movie})



def toggle_favourite(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    user = request.user
    if movie in user.favourites.all():
        user.favourites.remove(movie)
        fav_status = False
    else:
        user.favourites.add(movie)
        fav_status = True
    return JsonResponse({'favourite': fav_status})
                        


def toggle_like(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    user = request.user
    if movie in user.likes.all():
        user.likes.remove(movie)
        like_status = False
    else:
        user.likes.add(movie)
        like_status = True
    return JsonResponse({'like': like_status})
    