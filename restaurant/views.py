from rest_framework import viewsets

from .models import (
    Restaurant,
    MenuItem,
    Table,
    Reservation,
    Order,
    OrderItem,
    Inventory
)

from .serializers import (
    RestaurantSerializer,
    MenuItemSerializer,
    TableSerializer,
    ReservationSerializer,
    OrderSerializer,
    OrderItemSerializer,
    InventorySerializer
)

from django.shortcuts import render


class RestaurantViewSet(viewsets.ModelViewSet):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer


class MenuItemViewSet(viewsets.ModelViewSet):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer


class TableViewSet(viewsets.ModelViewSet):
    queryset = Table.objects.all()
    serializer_class = TableSerializer


class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer


class OrderItemViewSet(viewsets.ModelViewSet):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer


class InventoryViewSet(viewsets.ModelViewSet):
    queryset = Inventory.objects.all()
    serializer_class = InventorySerializer


def home_page(request):
    return render(request, 'restaurant/home.html')


def menu_page(request):
    menu_items = MenuItem.objects.filter(is_available=True)
    return render(
        request,
        'restaurant/menu.html',
        {'menu_items': menu_items}
    )


def restaurants_page(request):
    restaurants = Restaurant.objects.all()
    return render(
        request,
        'restaurant/restaurants.html',
        {'restaurants': restaurants}
    )


def tables_page(request):
    tables = Table.objects.all()
    return render(
        request,
        'restaurant/tables.html',
        {'tables': tables}
    )


def reservations_page(request):
    reservations = Reservation.objects.all()
    return render(
        request,
        'restaurant/reservation_list.html',
        {'reservations': reservations}
    )


def orders_page(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(
        request,
        'restaurant/orders.html',
        {'orders': orders}
    )


def order_items_page(request):
    order_items = OrderItem.objects.all()
    return render(
        request,
        'restaurant/orders_items.html',
        {'order_items': order_items}
    )


def inventory_page(request):
    inventory_items = Inventory.objects.all()
    return render(
        request,
        'restaurant/inventory.html',
        {'inventory_items': inventory_items}
    )