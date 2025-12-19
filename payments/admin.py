from django.contrib import admin
from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'course',
        'amount',
        'status',
        'order_id',
        'payment_id'
    )
    list_filter = ('status',)
    search_fields = ('user__username', 'course__title', 'order_id')
