"""
PhonePe Payment Auto-Confirmation for Mane OOta
================================================
How it works:
  1. Customer opens payment page — browser polls /payment/status/<order_id>/ every 3 seconds
  2. When customer pays via QR, PhonePe sends a webhook POST to /payment/phonepe-webhook/
  3. Webhook verifies the signature, marks order as PAID
  4. Next browser poll returns {"status": "paid"} → browser auto-redirects to success page
  5. No button tap needed!

Setup (explained in PHONEPE_SETUP.md):
  - Register at PhonePe for Business
  - Set webhook URL to: https://yourdomain.com/payment/phonepe-webhook/
  - Add PHONEPE_MERCHANT_ID and PHONEPE_SALT_KEY to settings.py
"""

import hashlib
import hmac
import json
import base64
import logging

from django.conf import settings
from django.http import JsonResponse, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .models import Order, Payment

logger = logging.getLogger(__name__)


# ── Poll endpoint — browser checks this every 3 seconds ──────────────────────

def payment_status(request, order_id):
    """
    Browser polls this URL every 3 sec to check if PhonePe webhook has fired.
    Returns JSON: {"status": "pending"} or {"status": "paid", "redirect": "/order/1/success/"}
    """
    order = get_object_or_404(Order, id=order_id)
    if order.payment_status == 'paid':
        return JsonResponse({
            'status':   'paid',
            'redirect': f'/order/{order.id}/success/',
        })
    return JsonResponse({'status': 'pending'})


# ── PhonePe Webhook — called automatically by PhonePe servers ────────────────

@csrf_exempt
@require_POST
def phonepe_webhook(request):
    """
    PhonePe calls this URL automatically when payment succeeds.
    Configure in PhonePe Business Dashboard → Webhooks → Callback URL.

    PhonePe sends:
      Header: X-VERIFY = SHA256(base64(payload) + "/pg/v1/pay" + saltKey) + "###" + saltIndex
      Body:   {"response": "<base64 encoded JSON>"}
    """
    try:
        body        = request.body
        data        = json.loads(body)
        b64_response = data.get('response', '')

        # ── 1. Verify signature ───────────────────────────────────────────────
        x_verify    = request.headers.get('X-VERIFY', '')
        salt_key    = getattr(settings, 'PHONEPE_SALT_KEY', '')
        salt_index  = getattr(settings, 'PHONEPE_SALT_INDEX', '1')

        if salt_key:
            expected_hash = hashlib.sha256(
                (b64_response + '/pg/v1/pay' + salt_key).encode()
            ).hexdigest()
            expected_verify = expected_hash + '###' + str(salt_index)

            if not hmac.compare_digest(expected_verify, x_verify):
                logger.warning('PhonePe webhook: signature mismatch')
                return HttpResponse(status=400)

        # ── 2. Decode the payload ─────────────────────────────────────────────
        decoded     = base64.b64decode(b64_response).decode('utf-8')
        payload     = json.loads(decoded)
        logger.info('PhonePe webhook payload: %s', payload)

        code        = payload.get('code', '')
        merchant_tx = payload.get('data', {}).get('merchantTransactionId', '')

        # merchantTransactionId = "maneoota_order_<order_id>"
        if 'maneoota_order_' in merchant_tx:
            order_id = int(merchant_tx.replace('maneoota_order_', ''))
            try:
                order = Order.objects.get(id=order_id)
                if code == 'PAYMENT_SUCCESS' and order.payment_status != 'paid':
                    order.payment_status = 'paid'
                    order.status         = 'confirmed'
                    order.save()
                    logger.info('PhonePe: Order #%s auto-confirmed!', order_id)
                elif code != 'PAYMENT_SUCCESS':
                    order.payment_status = 'failed'
                    order.save()
                    logger.warning('PhonePe: Order #%s payment failed — code: %s', order_id, code)
            except Order.DoesNotExist:
                logger.error('PhonePe webhook: Order %s not found', order_id)

    except Exception as e:
        logger.exception('PhonePe webhook error: %s', e)

    # Always return 200 to PhonePe so they stop retrying
    return HttpResponse(status=200)


# ── UPI Deep Link generator (optional) ───────────────────────────────────────

def generate_upi_link(amount, order_id):
    """
    Generates a UPI deep link that opens PhonePe/GPay directly.
    upi://pay?pa=<upi_id>&pn=<name>&am=<amount>&tn=<note>&cu=INR
    """
    upi_id   = getattr(settings, 'PHONEPE_UPI_ID', '')
    merchant = getattr(settings, 'PHONEPE_MERCHANT_NAME', 'Mane OOta')
    if not upi_id:
        return None
    return (
        f"upi://pay?pa={upi_id}&pn={merchant}"
        f"&am={amount}&tn=Order_{order_id}&cu=INR"
    )
