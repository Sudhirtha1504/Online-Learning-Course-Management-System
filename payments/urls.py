from django.urls import path
from .views import create_payment,payment_success

urlpatterns = [
    path('pay/<int:course_id>/', create_payment, name='payment_create'),
    path("payment-success/", payment_success, name="payment_success"),

]
