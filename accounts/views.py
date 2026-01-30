from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from rest_framework import viewsets
from .models import UserProfile, UserCredentials, UserPrivacySettings
from .serializers import ProfileSerializer
from skills.models import Skill


class ProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.select_related('user').all()
    serializer_class = ProfileSerializer


# Registration view
def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create profile for new user
            UserProfile.objects.create(user=user, full_name=user.username)
            # Create default credentials
            UserCredentials.objects.create(user=user)
            # Create default privacy settings
            UserPrivacySettings.objects.create(user=user)
            messages.success(request, 'Account created successfully! You can now log in.')
            return redirect('login')
    else:
        form = UserCreationForm()
    
    return render(request, 'register.html', {'form': form})


# Profile view
def profile_view(request, username):
    user = get_object_or_404(User, username=username)
    profile = user.profile
    
    # Get user stats using new models
    from listings.models import Listing
    from barter.models import Exchange
    
    listings_count = Listing.objects.filter(creator=user).count()
    recent_listings = Listing.objects.filter(creator=user).order_by('-created_at')[:6]
    active_listings = Listing.objects.filter(creator=user, status='active').count()
    transactions_completed = Exchange.objects.filter(
        barter_request__receiver_user=user,
        status='completed'
    ).count()
    
    # Get privacy settings
    try:
        privacy = user.privacy_settings
    except UserPrivacySettings.DoesNotExist:
        privacy = None
    
    context = {
        'profile': profile,
        'listings_count': listings_count,
        'recent_listings': recent_listings,
        'active_listings': active_listings,
        'transactions_completed': transactions_completed,
        'privacy_settings': privacy,
    }
    
    return render(request, 'profile.html', context)


# Profile edit view
@login_required
def profile_edit(request):
    profile = request.user.profile
    all_skills = Skill.objects.all()
    
    # Get or create privacy settings
    privacy, _ = UserPrivacySettings.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        # Update user info
        request.user.first_name = request.POST.get('first_name', '')
        request.user.last_name = request.POST.get('last_name', '')
        request.user.email = request.POST.get('email', '')
        request.user.save()
        
        # Update profile info
        profile.full_name = f"{request.user.first_name} {request.user.last_name}".strip()
        profile.bio = request.POST.get('bio', '')
        profile.location = request.POST.get('location', '')
        profile.save()
        
        # Update privacy settings
        privacy.is_profile_visible = request.POST.get('is_profile_visible') == 'on'
        privacy.show_email = request.POST.get('show_email') == 'on'
        privacy.show_phone = request.POST.get('show_phone') == 'on'
        privacy.save()
        
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile', username=request.user.username)
    
    context = {
        'profile': profile,
        'all_skills': all_skills,
        'privacy_settings': privacy,
    }
    
    return render(request, 'profile_edit.html', context)
