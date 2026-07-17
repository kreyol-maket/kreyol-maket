from django.shortcuts import render, redirect, get_object_or_404

from .models import Product, Order, OrderItem
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

# HOME PAGE

def home(request):

    products = Product.objects.all()

    query = request.GET.get('q')

    category = request.GET.get('category')

    # SEARCH

    if query:
        products = products.filter(name__icontains=query)

    # CATEGORY FILTER

    if category:
        products = products.filter(category=category)

    return render(request, 'core/home.html', {
        'products': products,
        'query': query,
        'selected_category': category
    })
def register_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')

        email = request.POST.get('email')

        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():

            messages.error(request, 'Username deja egziste')

            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)

        return redirect('home')

    return render(request, 'core/register.html')
def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')

        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('home')

        else:

            messages.error(request, 'Login pa bon')

    return render(request, 'core/login.html')
def logout_view(request):

    logout(request)

    return redirect('home')

    # SEARCH

    if query:

        products = products.filter(
            name__icontains=query
        )

    # CATEGORY FILTER

    if category:

        products = products.filter(
            category=category
        )

    context = {
        'products': products,
        'query': query,
        'selected_category': category,
    }

    return render(request, 'core/home.html', context)
# PRODUCT DETAIL

def product_detail(request, pk):

    product = get_object_or_404(Product, id=pk)

    return render(request, 'core/product_detail.html', {
        'product': product
    })
def product_detail(request, pk):

    product = Product.objects.get(id=pk)

    return render(request, 'core/product_detail.html', {
        'product': product
    })

# CART PAGE

def cart(request):

    cart = request.session.get('cart', {})

    cart_items = []

    total = 0

    for product_id, quantity in cart.items():

        try:

            product = Product.objects.get(id=int(product_id))

            subtotal = product.price * quantity

            total += subtotal

            cart_items.append({
                'product': product,
                'quantity': quantity,
                'subtotal': subtotal,
            })

        except Product.DoesNotExist:
            pass

    return render(request, 'core/cart.html', {
        'cart_items': cart_items,
        'total': total,
    })


# ADD TO CART

def add_to_cart(request, pk):

    cart = request.session.get('cart', {})

    product_id = str(pk)

    if product_id in cart:

        cart[product_id] += 1

    else:

        cart[product_id] = 1

    request.session['cart'] = cart

    return redirect('cart')


# REMOVE FROM CART

def remove_from_cart(request, pk):

    cart = request.session.get('cart', {})

    product_id = str(pk)

    if product_id in cart:

        del cart[product_id]

    request.session['cart'] = cart

    return redirect('cart')


# CHECKOUT

def checkout(request):

    cart = request.session.get('cart', {})

    cart_items = []

    total = 0

    for product_id, quantity in cart.items():

        try:

            product = Product.objects.get(id=int(product_id))

            subtotal = product.price * quantity

            total += subtotal

            cart_items.append({
                'product': product,
                'quantity': quantity,
                'subtotal': subtotal,
            })

        except Product.DoesNotExist:
            pass


    if request.method == 'POST':

        full_name = request.POST.get('full_name')

        phone = request.POST.get('phone')

        address = request.POST.get('address')

        order = Order.objects.create(

            full_name=full_name,

            phone=phone,

            address=address,

            total_price=total

        )

        for item in cart_items:

            OrderItem.objects.create(

                order=order,

                product=item['product'],

                quantity=item['quantity'],

                price=item['product'].price

            )

        # CLEAR CART

        request.session['cart'] = {}

        return render(request, 'core/success.html', {
            'order': order
        })


    return render(request, 'core/checkout.html', {
        'total': total
    })