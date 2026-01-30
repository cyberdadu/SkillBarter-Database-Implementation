from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from rest_framework import viewsets
from listings.models import Listing, Service
from .models import BarterRequest, Exchange, ExchangeHistory, Message, Review, BarterTransaction
from .serializers import BarterRequestSerializer, ExchangeSerializer, MessageSerializer, ReviewSerializer, BarterTransactionSerializer
from .forms import BarterRequestForm, ExchangeForm, MessageForm, ReviewForm


# API Views
class BarterRequestViewSet(viewsets.ModelViewSet):
    queryset = BarterRequest.objects.select_related(
        'offered_service', 'requested_service', 'requester_user', 'receiver_user'
    ).all()
    serializer_class = BarterRequestSerializer


class ExchangeViewSet(viewsets.ModelViewSet):
    queryset = Exchange.objects.select_related('barter_request').all()
    serializer_class = ExchangeSerializer


class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.select_related('sender', 'receiver').all()
    serializer_class = MessageSerializer


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.select_related('exchange', 'reviewer', 'reviewee').all()
    serializer_class = ReviewSerializer


# Backward compatibility
BarterTransactionViewSet = BarterRequestViewSet


# Web Views
@login_required(login_url='/login/')
def request_barter(request, listing_id):
    """Request a barter transaction"""
    listing = get_object_or_404(Listing, pk=listing_id)
    
    if request.user == listing.creator:
        messages.error(request, "You can't request your own listing!")
        return redirect('listing-detail', pk=listing.id)
    
    if request.method == 'POST':
        # Check if already requested
        existing = BarterRequest.objects.filter(
            requested_service=listing.offered_service,
            requester_user=request.user,
            request_status__in=['pending', 'accepted']
        ).exists()
        
        if existing:
            messages.warning(request, "You've already requested this listing!")
            return redirect('listing-detail', pk=listing.id)
        
        # Create barter request
        barter_request = BarterRequest.objects.create(
            offered_service=listing.desired_service,
            requested_service=listing.offered_service,
            requester_user=request.user,
            receiver_user=listing.creator,
            request_status='pending'
        )
        messages.success(request, 'Barter request sent!')
        return redirect('listing-detail', pk=listing.id)
    
    return render(request, 'request_barter.html', {
        'listing': listing,
    })


@login_required(login_url='/login/')
def my_transactions(request):
    """View current user's transactions"""
    # As requester
    requests_made = BarterRequest.objects.select_related(
        'offered_service', 'requested_service', 'receiver_user'
    ).filter(requester_user=request.user).order_by('-created_at')
    
    # As receiver
    requests_received = BarterRequest.objects.select_related(
        'offered_service', 'requested_service', 'requester_user'
    ).filter(receiver_user=request.user).order_by('-created_at')
    
    # Active exchanges
    exchanges = Exchange.objects.filter(
        barter_request__requester_user=request.user
    ) | Exchange.objects.filter(
        barter_request__receiver_user=request.user
    )
    
    return render(request, 'my_transactions.html', {
        'requests_made': requests_made,
        'requests_received': requests_received,
        'exchanges': exchanges.order_by('-creation_date'),
    })


@login_required(login_url='/login/')
def transaction_detail(request, pk):
    """View transaction details"""
    barter_request = get_object_or_404(BarterRequest, pk=pk)
    
    # Check permissions
    is_requester = request.user == barter_request.requester_user
    is_receiver = request.user == barter_request.receiver_user
    
    if not (is_requester or is_receiver):
        messages.error(request, "You don't have permission to view this transaction!")
        return redirect('home')
    
    # Get exchange if exists
    try:
        exchange = barter_request.exchange
    except Exchange.DoesNotExist:
        exchange = None
    
    return render(request, 'transaction_detail.html', {
        'transaction': barter_request,
        'exchange': exchange,
        'is_requester': is_requester,
        'is_receiver': is_receiver,
    })


@login_required(login_url='/login/')
def update_transaction_status(request, pk):
    """Update transaction status"""
    barter_request = get_object_or_404(BarterRequest, pk=pk)
    
    # Only receiver can accept/reject
    if request.user != barter_request.receiver_user:
        messages.error(request, "You don't have permission to update this transaction!")
        return redirect('transaction-detail', pk=pk)
    
    if request.method == 'POST':
        status = request.POST.get('status')
        valid_statuses = ['accepted', 'rejected', 'cancelled']
        
        if status not in valid_statuses:
            messages.error(request, "Invalid status!")
            return redirect('transaction-detail', pk=pk)
        
        old_status = barter_request.request_status
        barter_request.request_status = status
        barter_request.save()
        
        # If accepted, create an Exchange
        if status == 'accepted':
            exchange = Exchange.objects.create(
                barter_request=barter_request,
                status='pending',
                start_date=timezone.now()
            )
            # Create history entry
            ExchangeHistory.objects.create(
                exchange=exchange,
                old_status='none',
                new_status='pending',
                change_reason='Exchange created after barter request accepted',
                changed_by_user=request.user
            )
        
        messages.success(request, f'Transaction status updated to {status}!')
    
    return redirect('transaction-detail', pk=pk)


@login_required(login_url='/login/')
def send_message(request, user_id):
    """Send a message to another user"""
    from django.contrib.auth.models import User
    receiver = get_object_or_404(User, pk=user_id)
    
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.receiver = receiver
            message.save()
            messages.success(request, 'Message sent!')
            return redirect('messages')
    else:
        form = MessageForm()
    
    return render(request, 'send_message.html', {
        'form': form,
        'receiver': receiver,
    })


@login_required(login_url='/login/')
def my_messages(request):
    """View current user's messages"""
    received = Message.objects.filter(receiver=request.user).order_by('-created_at')
    sent = Message.objects.filter(sender=request.user).order_by('-created_at')
    
    return render(request, 'my_messages.html', {
        'received_messages': received,
        'sent_messages': sent,
    })


@login_required(login_url='/login/')
def submit_review(request, exchange_id):
    """Submit a review for an exchange"""
    exchange = get_object_or_404(Exchange, pk=exchange_id)
    
    # Check if user is part of the exchange
    barter_request = exchange.barter_request
    if request.user not in [barter_request.requester_user, barter_request.receiver_user]:
        messages.error(request, "You can't review this exchange!")
        return redirect('home')
    
    # Determine reviewee
    if request.user == barter_request.requester_user:
        reviewee = barter_request.receiver_user
    else:
        reviewee = barter_request.requester_user
    
    # Check if already reviewed
    existing = Review.objects.filter(
        exchange=exchange,
        reviewer=request.user
    ).exists()
    
    if existing:
        messages.warning(request, "You've already reviewed this exchange!")
        return redirect('transaction-detail', pk=barter_request.pk)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.exchange = exchange
            review.reviewer = request.user
            review.reviewee = reviewee
            review.save()
            messages.success(request, 'Review submitted!')
            return redirect('transaction-detail', pk=barter_request.pk)
    else:
        form = ReviewForm()
    
    return render(request, 'submit_review.html', {
        'form': form,
        'exchange': exchange,
        'reviewee': reviewee,
    })
