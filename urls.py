from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('restaurant/', include('restaurant.urls')),
    path('orders/', include('orders.urls')),
    path('delivery/', include('delivery.urls')),
]