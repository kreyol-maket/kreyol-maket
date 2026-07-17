from django.urls import path
from . import views

urlpatterns = [

    # HOME
    path(
        '',
        views.home,
        name='home'
    ),

    # PRODUCT DETAIL
    path(
        'product/<int:pk>/',
        views.product_detail,
        name='product_detail'
    ),

    # CART
    path(
        'cart/',
        views.cart,
        name='cart'
    ),

    # ADD TO CART
    path(
        'add-to-cart/<int:pk>/',
        views.add_to_cart,
        name='add_to_cart'
    ),

    # REMOVE FROM CART
    path(
        'remove-from-cart/<int:pk>/',
        views.remove_from_cart,
        name='remove_from_cart'
    ),

    # CHECKOUT
    path(
        'checkout/',
        views.checkout,
        name='checkout'
    ),

]
path('product/<int:pk>/', views.product_detail, name='product_detail'),
path('register/', views.register_view, name='register'),
path('login/', views.login_view, name='login'),
path('logout/', views.logout_view, name='logout'),