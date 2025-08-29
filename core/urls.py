from django.contrib import admin
from django.urls import path, include

from .schema import swagger_urlpatterns
from django.conf import settings
from django.conf.urls.static import static
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    path('admin/', admin.site.urls),

]


urlpatterns += [
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]

urlpatterns += [
    path('api/accounts/', include('apps.accounts.urls', namespace='accounts')),
    path('api/organizations/', include('apps.organizations.api.api_urls', namespace='organizations')),
    path('api/services/', include('apps.services.api.api_urls', namespace='services')),
    path('api/contracts/', include('apps.contracts.api.api_urls', namespace='contracts')),
    path('api/common/', include('apps.common.urls', namespace='common')),
    path("api/orders/", include('apps.payment.urls', namespace='orders')),
    path('api/books/', include('apps.book_market.api.api_urls', namespace='orders')),
]


# urlpatterns += swagger_urlpatterns

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
import debug_toolbar

urlpatterns += [
    path('__debug__/', include(debug_toolbar.urls)),
]