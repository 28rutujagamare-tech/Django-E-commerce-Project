from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.contrib.auth.hashers import make_password
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db import transaction
from django.shortcuts import render, redirect
from products .models import CustomerProfile,Order
from django.contrib.auth import update_session_auth_hash
from products.models import Product
# Create your views here.

def profile(request,id):
    Customer=get_object_or_404(User,id=id)

    return render(request,'profile.html',{'Customer':Customer})

def update_profile(request, id):

    user = get_object_or_404(User, id=id)

    profile = get_object_or_404(
        CustomerProfile,
        user=user
    )

    print('Customer address:', profile.address)

    if request.method == 'POST':

        user.first_name = (
            request.POST.get('firstname') or user.first_name
        ).strip()

        user.last_name = (
            request.POST.get('Lastname') or user.last_name
        ).strip()

        # Continue with your existing update logic...
        email = request.POST.get('email', '').strip().lower()

        if email:
            if User.objects.filter(
                email__iexact=email
            ).exclude(pk=user.pk).exists():

                messages.error(request, 'Email already exists.')
                return render(
                    request,
                    'customer_update_profile.html',
                    {'user': user, 'profile': profile}
                )

            user.email = email

        # Update CustomerProfile information
        profile.address = (
            request.POST.get('address') or profile.address
        ).strip()

        gender = request.POST.get('gender')

        if gender in ('M', 'F', 'O'):
            profile.gender = gender

        # Password update
        password1 = request.POST.get('password1')
        confirm_password = request.POST.get('confirm_password')

        if password1 or confirm_password:

            if password1 != confirm_password:
                messages.error(request, 'Passwords do not match.')
                return render(
                    request,
                    'customer_update_profile.html',
                    {'user': user, 'profile': profile}
                )

            try:
                validate_password(password1, user=user)

            except ValidationError as error:
                for message in error.messages:
                    messages.error(request, message)

                return render(
                    request,
                    'customer_update_profile.html',
                    {'user': user, 'profile': profile}
                )

            user.set_password(password1)

        # Save both objects
        with transaction.atomic():
            user.save()
            profile.save()

        if password1:
            update_session_auth_hash(request, user)

        messages.success(
            request,
            'Profile updated successfully.'
        )

        return redirect('profile', user.id)

    return render(
        request,
        'customer_update_profile.html',
        {'user': user, 'profile': profile}
    )


def user_order(request,id):
    profile = get_object_or_404(User, id=id)
    order_objects = Order.objects.filter(user=profile).order_by('-id')
    print("Username:", profile.username)
    for order in order_objects:
        print("Order ID:", order.id)
        print("Product:", order.product.products_name)
        print("Quantity:", order.quantity)
        print("Status:", order.payment_status)

    return render(request,'user_order.html', {'order_objects': order_objects,'profile': profile})