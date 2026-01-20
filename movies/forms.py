from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['name', 'age_limit', 'avatar']

    avatar = forms.CharField(required=False, widget=forms.HiddenInput())
    name = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Profile Name',
            'class': 'profile-name-input'
        })
    )
    age_limit = forms.ChoiceField(
        choices=[('ALL', 'ALL'), ('KIDS', 'KIDS')],
        widget=forms.HiddenInput(),
        initial='ALL'
    )

