from django.contrib import messages
from django.shortcuts import render, redirect

from .forms import UserRegistrationForm
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Product, ShoppingCart

def view_cart(request):
    if request.user.is_authenticated:
        cart_items = ShoppingCart.objects.filter(user=request.user)
        total_price = sum(item.total_price() for item in cart_items)
        return render(request, 'store/cart.html', {'cart_items': cart_items, 'total_price': total_price})
    return redirect('login')



def user_registration(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('product_list'))  # Redirect to product list after registration
    else:
        form = UserRegistrationForm()
    return render(request, 'store/user_registration.html', {'form': form})

def product_list(request):
    products = Product.objects.all()
    return render(request, 'store/product_list.html', {'products': products})

def add_to_cart(request, product_id):
    messages.success(request, 'Product added to cart successfully!')

    messages.success(request, 'Product added to cart successfully!')

    messages.success(request, 'Product added to cart successfully!')

    messages.success(request, 'Product added to cart successfully!')

    messages.success(request, 'Product added to cart successfully!')

    messages.success(request, 'Product added to cart successfully!')

    messages.success(request, 'Product added to cart successfully!')

    if request.user.is_authenticated:
        product = Product.objects.get(id=product_id)
        cart_item, created = ShoppingCart.objects.get_or_create(user=request.user, product=product)
        if not created:
            cart_item.quantity += 1
            cart_item.save()
    return redirect('view_cart')

def checkout(request):
    if request.user.is_authenticated:
        cart_items = ShoppingCart.objects.filter(user=request.user)
        if request.method == 'POST':
            # Process the checkout form data here
            for item in cart_items:
                Order.objects.create(
                    customer_name=request.POST['customer_name'],
                    address=request.POST['address'],
                    city=request.POST['city'],
                    zip_code=request.POST['zip_code'],
                    card_number=request.POST['card_number'],
                    expiry_date=request.POST['expiry_date'],
                    cvv=request.POST['cvv'],
                    product=item.product
                )
            # Clear the shopping cart after order creation
            cart_items.delete()
            messages.success(request, 'Order placed successfully!')
            return redirect('confirmation_page')  # Replace with actual confirmation page URL
        return render(request, 'store/checkout.html', {'cart_items': cart_items})
    return redirect('login')






def remove_from_cart(request, item_id):
    messages.success(request, 'Item removed from cart successfully!')

    messages.success(request, 'Item removed from cart successfully!')

    messages.success(request, 'Item removed from cart successfully!')

    messages.success(request, 'Item removed from cart successfully!')

    messages.success(request, 'Item removed from cart successfully!')

    messages.success(request, 'Item removed from cart successfully!')

    messages.success(request, 'Item removed from cart successfully!')

    if request.user.is_authenticated:
        try:
            cart_item = ShoppingCart.objects.get(id=item_id, user=request.user)
            cart_item.delete()
        except ShoppingCart.DoesNotExist:
            pass  # Optionally handle the case where the item does not exist
    return redirect('view_cart')
