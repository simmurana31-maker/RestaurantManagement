from django.contrib import admin
from .models import (
    Restaurant,
    MenuItem,
    Table,
    Reservation,
    Order,
    OrderItem,
    Inventory
)

admin.site.register(Restaurant)
admin.site.register(MenuItem)
admin.site.register(Table)
admin.site.register(Reservation)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Inventory)