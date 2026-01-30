"""
URL configuration for skillbarter project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LoginView, LogoutView
from rest_framework.routers import DefaultRouter
from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from accounts.views import ProfileViewSet, register, profile_view, profile_edit
from skills.views import (
    SkillViewSet, SkillCategoryViewSet, SkillLevelViewSet, 
    SkillProficiencyViewSet, UserSkillsViewSet
)
from listings.views import (
    ListingViewSet, ServiceViewSet, ServiceSkillViewSet,
    browse_listings, listing_detail, create_listing, my_listings, 
    edit_listing, delete_listing, create_service, my_services
)
from barter.views import (
    BarterRequestViewSet, ExchangeViewSet, MessageViewSet, ReviewViewSet,
    request_barter, my_transactions, transaction_detail, update_transaction_status,
    send_message, my_messages, submit_review
)


# Home page view
def home(request):
    from accounts.models import UserProfile
    from skills.models import Skill
    from listings.models import Listing, Service
    from barter.models import BarterRequest, Exchange
    
    stats = {
        'users': UserProfile.objects.count(),
        'skills': Skill.objects.count(),
        'services': Service.objects.count(),
        'listings': Listing.objects.count(),
        'barter_requests': BarterRequest.objects.count(),
        'exchanges': Exchange.objects.count(),
    }
    return render(request, 'home.html', {'stats': stats})


# DRF Router for API
router = DefaultRouter()
# User Management
router.register(r'profiles', ProfileViewSet)
# Skills Management
router.register(r'skills', SkillViewSet)
router.register(r'skill-categories', SkillCategoryViewSet)
router.register(r'skill-levels', SkillLevelViewSet)
router.register(r'skill-proficiencies', SkillProficiencyViewSet)
router.register(r'user-skills', UserSkillsViewSet)
# Listings/Services Management
router.register(r'listings', ListingViewSet)
router.register(r'services', ServiceViewSet)
router.register(r'service-skills', ServiceSkillViewSet)
# Barter/Exchange Management
router.register(r'barter-requests', BarterRequestViewSet)
router.register(r'exchanges', ExchangeViewSet)
router.register(r'messages', MessageViewSet)
router.register(r'reviews', ReviewViewSet)

# Web URLs
web_urls = [
    # Main pages
    path('', home, name='home'),
    path('browse/', browse_listings, name='browse'),
    path('listing/<int:pk>/', listing_detail, name='listing-detail'),
    
    # Listings management
    path('create-listing/', create_listing, name='create-listing'),
    path('my-listings/', login_required(my_listings, login_url='/login/'), name='my-listings'),
    path('listing/<int:pk>/edit/', edit_listing, name='edit-listing'),
    path('listing/<int:pk>/delete/', delete_listing, name='delete-listing'),
    
    # Services management
    path('create-service/', create_service, name='create-service'),
    path('my-services/', login_required(my_services, login_url='/login/'), name='my-services'),
    
    # Barter transactions
    path('request-barter/<int:listing_id>/', request_barter, name='request-barter'),
    path('my-transactions/', login_required(my_transactions, login_url='/login/'), name='my-transactions'),
    path('transaction/<int:pk>/', transaction_detail, name='transaction-detail'),
    path('transaction/<int:pk>/update/', update_transaction_status, name='update-status'),
    
    # Messages
    path('send-message/<int:user_id>/', send_message, name='send-message'),
    path('messages/', login_required(my_messages, login_url='/login/'), name='messages'),
    
    # Reviews
    path('review/<int:exchange_id>/', submit_review, name='submit-review'),
    
    # Auth
    path('register/', register, name='register'),
    path('login/', LoginView.as_view(template_name='login.html', next_page='/'), name='login'),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
    
    # Profile
    path('profile/<str:username>/', profile_view, name='profile'),
    path('profile/edit/', profile_edit, name='profile-edit'),
]

urlpatterns = web_urls + [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
