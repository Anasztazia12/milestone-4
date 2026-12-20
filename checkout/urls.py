from django.urls import path

from . import views

app_name = 'checkout'

urlpatterns = [
    path('', views.checkout, name='checkout'),
    path('check/', views.check_details, name='check_details'),
    path('success/<str:order_number>/', views.checkout_success, name='success'),
]
