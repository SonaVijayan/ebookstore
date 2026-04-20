from django.shortcuts import render

# Create your views here.
import stripe
from django.conf import settings
from django.shortcuts import render, redirect
from account.models import Payment  # Import the Payment model

# Set your Stripe secret key
stripe.api_key = settings.STRIPE_SECRET_KEY

def payment_view(request):
    if request.method == "POST":
        try:
            # Create a Stripe charge
            charge = stripe.Charge.create(
                amount=int(request.POST['amount']) * 100,  # Amount in cents
                currency='usd',
                description="Bookstore Payment",
                source=request.POST['stripeToken']
            )

            # Save payment details in the database
            payment = Payment.objects.create(
                user=request.user,  # Assuming the user is logged in
                amount=request.POST['amount'],
                status='Completed'
            )
            payment.save()

            return render(request, 'payment/success.html', {'charge': charge})

        except stripe.error.StripeError:
            # Handle Stripe errors
            return render(request, 'payment/error.html', {'error': "Payment failed. Please try again."})

    return render(request, 'payment/payment_form.html', {'key': settings.STRIPE_PUBLISHABLE_KEY})

