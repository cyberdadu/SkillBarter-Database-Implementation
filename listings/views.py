from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from rest_framework import viewsets
from .models import Listing, Service, ServiceSkill
from .serializers import ListingSerializer, ServiceSerializer, ServiceSkillSerializer
from .forms import ListingForm, ServiceForm


# API Views
class ListingViewSet(viewsets.ModelViewSet):
    queryset = Listing.objects.select_related('creator', 'offered_service', 'desired_service').all()
    serializer_class = ListingSerializer


class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.select_related('owner').all()
    serializer_class = ServiceSerializer


class ServiceSkillViewSet(viewsets.ModelViewSet):
    queryset = ServiceSkill.objects.select_related('service', 'skill', 'proficiency_level').all()
    serializer_class = ServiceSkillSerializer


# Web Views
def browse_listings(request):
    """Browse all active listings"""
    listings = Listing.objects.select_related(
        'creator', 'offered_service', 'desired_service'
    ).filter(status='active')
    
    # Search
    search = request.GET.get('search', '')
    if search:
        listings = listings.filter(
            Q(title__icontains=search) | 
            Q(description__icontains=search)
        )
    
    # Status filter
    status = request.GET.get('status', '')
    if status:
        listings = listings.filter(status=status)
    
    return render(request, 'browse.html', {
        'listings': listings.order_by('-created_at'),
    })


def listing_detail(request, pk):
    """View single listing detail"""
    listing = get_object_or_404(Listing, pk=pk)
    return render(request, 'listing_detail.html', {
        'listing': listing,
    })


@login_required(login_url='/login/')
def create_listing(request):
    """Create new listing"""
    # Get user's services
    user_services = Service.objects.filter(owner=request.user)
    
    if request.method == 'POST':
        form = ListingForm(request.POST)
        # Filter form querysets to user's services
        form.fields['offered_service'].queryset = user_services
        form.fields['desired_service'].queryset = Service.objects.all()
        
        if form.is_valid():
            listing = form.save(commit=False)
            listing.creator = request.user
            listing.save()
            messages.success(request, 'Listing created successfully!')
            return redirect('my-listings')
    else:
        form = ListingForm()
        form.fields['offered_service'].queryset = user_services
        form.fields['desired_service'].queryset = Service.objects.all()
    
    return render(request, 'create_listing.html', {
        'form': form,
    })


@login_required(login_url='/login/')
def my_listings(request):
    """View current user's listings"""
    listings = Listing.objects.select_related(
        'offered_service', 'desired_service'
    ).filter(creator=request.user).order_by('-created_at')
    
    return render(request, 'my_listings.html', {
        'listings': listings,
    })


@login_required(login_url='/login/')
def edit_listing(request, pk):
    """Edit existing listing"""
    listing = get_object_or_404(Listing, pk=pk, creator=request.user)
    user_services = Service.objects.filter(owner=request.user)
    
    if request.method == 'POST':
        form = ListingForm(request.POST, instance=listing)
        form.fields['offered_service'].queryset = user_services
        form.fields['desired_service'].queryset = Service.objects.all()
        
        if form.is_valid():
            form.save()
            messages.success(request, 'Listing updated successfully!')
            return redirect('listing-detail', pk=listing.id)
    else:
        form = ListingForm(instance=listing)
        form.fields['offered_service'].queryset = user_services
        form.fields['desired_service'].queryset = Service.objects.all()
    
    return render(request, 'edit_listing.html', {
        'form': form,
        'listing': listing,
    })


@login_required(login_url='/login/')
def delete_listing(request, pk):
    """Delete listing"""
    listing = get_object_or_404(Listing, pk=pk, creator=request.user)
    
    if request.method == 'POST':
        listing.delete()
        messages.success(request, 'Listing deleted successfully!')
        return redirect('my-listings')
    
    return render(request, 'confirm_delete.html', {
        'object': listing,
        'object_type': 'listing'
    })


# Service Views
@login_required(login_url='/login/')
def create_service(request):
    """Create a new service"""
    if request.method == 'POST':
        form = ServiceForm(request.POST)
        if form.is_valid():
            service = form.save(commit=False)
            service.owner = request.user
            service.save()
            messages.success(request, 'Service created successfully!')
            return redirect('my-services')
    else:
        form = ServiceForm()
    
    return render(request, 'create_service.html', {
        'form': form,
    })


@login_required(login_url='/login/')
def my_services(request):
    """View current user's services"""
    services = Service.objects.filter(owner=request.user).order_by('-created_at')
    
    return render(request, 'my_services.html', {
        'services': services,
    })
