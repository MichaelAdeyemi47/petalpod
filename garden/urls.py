from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls", namespace="accounts")),
     path("", include("shop.urls", namespace="shop")),
    path("search/", include("search_app.urls")),
    path("cart/", include("cart.urls")),
    path("order/", include("order.urls", namespace="order")),
    path("vouchers/", include("vouchers.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

