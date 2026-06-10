from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Cart, Order

from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout

# Home Page
def home(request):

    query = request.GET.get('q')

    if query:
        products = Product.objects.filter(name__icontains=query)
    else:
        products = Product.objects.all()

    return render(request, 'home.html', {'products': products})

# Product Details Page
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'product_detail.html', {'product': product})

# Add To Cart
def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)

    cart_item, created = Cart.objects.get_or_create(product=product)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')

def cart(request):
    cart_items = Cart.objects.all()

    total = 0

    for item in cart_items:
        total += item.product.price * item.quantity

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })

# Register
def register(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = User.objects.create_user(
            username=username,
            password=password
        )

        login(request, user)

        return redirect('home')

    return render(request, 'register.html')

# Login
def user_login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

    return render(request, 'login.html')

# Logout
def user_logout(request):

    logout(request)

    return redirect('home')

# Checkout
def checkout(request):

    cart_items = Cart.objects.all()

    total = 0

    for item in cart_items:
        total += item.product.price * item.quantity

    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total': total
    })

# Place Order
def place_order(request):

    cart_items = Cart.objects.all()

    for item in cart_items:

        Order.objects.create(
            product=item.product,
            quantity=item.quantity
        )

    cart_items.delete()

    return render(request, 'order_success.html')