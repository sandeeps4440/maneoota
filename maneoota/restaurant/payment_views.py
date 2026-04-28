"""
Payment views — PhonePe QR is default.
Razorpay card/wallet only activates when real keys are added.
"""
import hmac, hashlib, json, logging
from django.conf import settings
from django.http import JsonResponse, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .models import Order, Payment

logger = logging.getLogger(__name__)


def _razorpay_keys_configured():
    key_id  = getattr(settings, 'RAZORPAY_KEY_ID', '')
    secret  = getattr(settings, 'RAZORPAY_KEY_SECRET', '')
    return (key_id and not key_id.startswith('rzp_test_PASTE')
            and secret and not secret.startswith('PASTE'))


def payment_page(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    # Already paid → go to success
    if order.payment_status == 'paid':
        return redirect('order_success', order_id=order.id)

    razorpay_enabled = _razorpay_keys_configured()
    payment = None
    amount_paise = int(float(order.total) * 100)
    razorpay_order_id = ''

    # Only create Razorpay order if keys are properly configured
    if razorpay_enabled:
        try:
            import razorpay
            client = razorpay.Client(
                auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
            )
            if not hasattr(order, 'payment'):
                rz_order = client.order.create({
                    'amount':   amount_paise,
                    'currency': settings.RAZORPAY_CURRENCY,
                    'receipt':  f'sandeeps_order_{order.id}',
                })
                payment = Payment.objects.create(
                    order=order,
                    razorpay_order_id=rz_order['id'],
                    amount=order.total,
                    status='created',
                )
            else:
                payment = order.payment
            razorpay_order_id = payment.razorpay_order_id
        except Exception as e:
            logger.warning('Razorpay setup failed: %s', e)
            razorpay_enabled = False

    upi_id = getattr(settings, 'PHONEPE_UPI_ID', '')

    context = {
        'order':             order,
        'payment':           payment,
        'razorpay_enabled':  razorpay_enabled,
        'razorpay_key_id':   getattr(settings, 'RAZORPAY_KEY_ID', ''),
        'razorpay_order_id': razorpay_order_id,
        'amount_paise':      amount_paise,
        'currency':          getattr(settings, 'RAZORPAY_CURRENCY', 'INR'),
        'customer_name':     order.customer_name,
        'customer_phone':    order.customer_phone or '',
        'upi_id':            upi_id,
    }
    return render(request, 'restaurant/payment_razorpay.html', context)


@require_POST
def payment_verify(request):
    try:
        data = json.loads(request.body)
        razorpay_order_id   = data['razorpay_order_id']
        razorpay_payment_id = data['razorpay_payment_id']
        razorpay_signature  = data['razorpay_signature']
    except (KeyError, json.JSONDecodeError):
        return JsonResponse({'status': 'error', 'message': 'Invalid data'}, status=400)

    payment = get_object_or_404(Payment, razorpay_order_id=razorpay_order_id)
    try:
        import razorpay
        client = razorpay.Client(
            auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
        )
        client.utility.verify_payment_signature({
            'razorpay_order_id':   razorpay_order_id,
            'razorpay_payment_id': razorpay_payment_id,
            'razorpay_signature':  razorpay_signature,
        })
        _mark_paid(payment, razorpay_payment_id, razorpay_signature)
        return JsonResponse({'status': 'ok', 'redirect': f'/order/{payment.order.id}/success/'})
    except Exception as e:
        payment.status = 'failed'
        payment.save()
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@csrf_exempt
@require_POST
def payment_webhook(request):
    try:
        payload  = json.loads(request.body)
        event    = payload.get('event')
        if event == 'payment.captured':
            rz = payload['payload']['payment']['entity']
            try:
                payment = Payment.objects.get(razorpay_order_id=rz.get('order_id'))
                if payment.status != 'paid':
                    _mark_paid(payment, rz.get('id'), '')
            except Payment.DoesNotExist:
                pass
    except Exception as e:
        logger.exception('Webhook error: %s', e)
    return HttpResponse(status=200)


def payment_failed(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'restaurant/payment_failed.html', {'order': order})


def _mark_paid(payment, rz_payment_id, rz_signature):
    payment.razorpay_payment_id = rz_payment_id
    payment.razorpay_signature  = rz_signature
    payment.status              = 'paid'
    payment.save()
    order = payment.order
    order.payment_status = 'paid'
    order.status         = 'confirmed'
    order.save()
