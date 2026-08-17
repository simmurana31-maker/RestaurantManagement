from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    RestaurantViewSet,
    MenuItemViewSet,
    TableViewSet,
    ReservationViewSet,
    OrderViewSet,
    OrderItemViewSet,
    InventoryViewSet,
    home_page,
    menu_page,
    restaurants_page,
    tables_page,
    reservations_page,
    orders_page,
    order_items_page,
    inventory_page
)


router = DefaultRouter()

router.register('restaurants', RestaurantViewSet)
router.register('menu-items', MenuItemViewSet)
router.register('tables', TableViewSet)
router.register('reservations', ReservationViewSet)
router.register('orders', OrderViewSet)
router.register('order-items', OrderItemViewSet)
router.register('inventory', InventoryViewSet)


urlpatterns = [
    # API URLs
    path('', include(router.urls)),

    # Frontend pages
    path('home/', home_page, name='home'),
    path('menu/', menu_page, name='menu'),
    path('restaurants-page/', restaurants_page, name='restaurants-page'),
    path('tables-page/', tables_page, name='tables-page'),
    path('reservations-page/', reservations_page, name='reservations-page'),
    path('orders-page/', orders_page, name='orders-page'),
    path('order-items-page/', order_items_page, name='order-items-page'),
    path('inventory-page/', inventory_page, name='inventory-page'),
]