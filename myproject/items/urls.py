from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ItemViewSet, RegisterView
from .views import verify_email


router = DefaultRouter()
router.register(r'items', ItemViewSet, basename='item')


print("Registered URLs:")
for url in router.urls:
    url.name = f'items-{url.name}'

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('verify-email/<uidb64>/<token>/', verify_email, name='email-verify'),
]
