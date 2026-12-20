import stripe
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from bag.contexts import bag_contents
from menu.models import MenuItem

from .forms import OrderForm
from .models import Order, OrderLineItem


@login_required
def checkout(request):
    bag = request.session.get('bag', {})
    if not bag:
        messages.error(request, 'Your bag is empty.')
        return redirect('menu')

    total = bag_contents(request)['bag_total']
    stripe_total = round(total * 100)
    stripe.api_key = settings.STRIPE_SECRET_KEY

    if request.method == 'POST':
        return save_order(request, bag, stripe_total)

    try:
        intent = stripe.PaymentIntent.create(
            amount=stripe_total,
            currency=settings.STRIPE_CURRENCY,
        )
    except stripe.StripeError:
        messages.error(request, 'Payment is not available right now.')
        return redirect('bag:view_bag')

    form = OrderForm(initial={
        'full_name': request.user.get_full_name(),
        'email': request.user.email,
    })

    return render(request, 'checkout/checkout.html', {
        'form': form,
        'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
        'client_secret': intent.client_secret,
    })


def save_order(request, bag, stripe_total):
    payment_id = request.POST.get('payment_id', '')
    if not payment_id or Order.objects.filter(stripe_pid=payment_id).exists():
        messages.error(request, 'We could not find a new payment.')
        return redirect('bag:view_bag')

    try:
        intent = stripe.PaymentIntent.retrieve(payment_id)
    except stripe.StripeError:
        messages.error(
            request,
            f'We could not check your payment. Please call us: {payment_id}'
        )
        return redirect('bag:view_bag')

    if intent.status != 'succeeded':
        messages.error(request, 'Your payment was not completed.')
        return redirect('bag:view_bag')

    form = OrderForm(request.POST)
    if intent.amount != stripe_total or not form.is_valid():
        messages.error(
            request,
            'You have paid, but we could not save your order. '
            f'Please do not pay again. Call us: {payment_id}'
        )
        return redirect('bag:view_bag')

    order = form.save(commit=False)
    order.user = request.user
    order.stripe_pid = payment_id
    order.save()

    for item in MenuItem.objects.filter(pk__in=bag.keys()):
        OrderLineItem.objects.create(
            order=order,
            menu_item=item,
            quantity=bag[str(item.pk)],
        )
    order.update_total()

    request.session['bag'] = {}
    messages.success(request, 'Thank you, we have received your order.')
    return redirect('checkout:success', order.order_number)


@login_required
@require_POST
def check_details(request):
    form = OrderForm(request.POST)
    errors = []
    for field_errors in form.errors.values():
        errors.extend(field_errors)
    return JsonResponse({'errors': errors})


@login_required
def checkout_success(request, order_number):
    order = get_object_or_404(
        Order, order_number=order_number, user=request.user
    )
    return render(request, 'checkout/success.html', {'order': order})


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'checkout/my_orders.html', {
        'orders': orders,
        'statuses': Order.STATUS_CHOICES,
    })
