import razorpay
from django.conf import settings
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt

from courses.models import Course, Enrollment
from .models import Payment


# --------------------------------------------------
# Razorpay Client
# --------------------------------------------------
client = razorpay.Client(
    auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
)


# --------------------------------------------------
# CREATE PAYMENT (ORDER + CHECKOUT PAGE)
# --------------------------------------------------
@login_required
def create_payment(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    # Prevent re-purchase if already enrolled
    if Enrollment.objects.filter(user=request.user, course=course).exists():
        return redirect('dashboard')

    # Create Razorpay order
    order = client.order.create({
        "amount": int(course.price * 100),  # paise
        "currency": "INR",
        "payment_capture": 1
    })

    # Save payment record
    Payment.objects.create(
        user=request.user,
        course=course,
        order_id=order["id"],
        amount=course.price,
        status="created"
    )

    context = {
        "course": course,
        "order_id": order["id"],
        "razorpay_key": settings.RAZORPAY_KEY_ID,
        "amount": int(course.price * 100)
    }

    return render(request, "payments/checkout.html", context)


# --------------------------------------------------
# PAYMENT SUCCESS (VERIFY + ENROLL)
# --------------------------------------------------
@csrf_exempt
@login_required
def payment_success(request):
    if request.method == "POST":
        payment_id = request.POST.get("razorpay_payment_id")
        order_id = request.POST.get("razorpay_order_id")
        signature = request.POST.get("razorpay_signature")

        # Verify Razorpay signature
        try:
            client.utility.verify_payment_signature({
                "razorpay_payment_id": payment_id,
                "razorpay_order_id": order_id,
                "razorpay_signature": signature
            })
        except razorpay.errors.SignatureVerificationError:
            return render(request, "payments/payment_failed.html")

        # Update payment status
        payment = get_object_or_404(Payment, order_id=order_id)
        payment.payment_id = payment_id
        payment.status = "success"
        payment.save()

        # ✅ CREATE / UPDATE ENROLLMENT
        enrollment, created = Enrollment.objects.get_or_create(
            user=payment.user,
            course=payment.course
        )

        # Mark as paid
        if not enrollment.is_paid:
            enrollment.is_paid = True
            enrollment.save()

        return redirect('dashboard')

    return redirect('dashboard')


# --------------------------------------------------
# PAYMENT FAILED
# --------------------------------------------------
@login_required
def payment_failed(request):
    return render(request, "payments/payment_failed.html")
