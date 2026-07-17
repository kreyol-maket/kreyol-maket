from django.contrib import admin

from .models import Product, Order, OrderItem


# PRODUCT ADMIN

admin.site.register(Product)


# ORDER ITEM INLINE

class OrderItemInline(admin.TabularInline):

    model = OrderItem

    extra = 0


# ORDER ADMIN

class OrderAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'full_name',
        'phone',
        'total_price',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'created_at',
    )

    search_fields = (
        'full_name',
        'phone',
    )

    inlines = [OrderItemInline]


# REGISTER ORDER

admin.site.register(Order, OrderAdmin)