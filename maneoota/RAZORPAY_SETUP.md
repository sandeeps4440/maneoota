# 💳 Razorpay Payment Setup Guide

## Step 1 — Create a Razorpay Account
1. Go to https://razorpay.com → Sign Up (free)
2. Complete KYC for your restaurant (takes 1-2 days for live mode)
3. For testing: use **Test Mode** — no KYC needed, instant

---

## Step 2 — Get API Keys
1. Login to https://dashboard.razorpay.com
2. Go to **Settings → API Keys**
3. Click **Generate Test Key**
4. Copy your **Key ID** and **Key Secret**

---

## Step 3 — Add Keys to settings.py

Open `maneoota/settings.py` and replace:

```python
RAZORPAY_KEY_ID     = 'rzp_test_REPLACE_WITH_YOUR_KEY_ID'
RAZORPAY_KEY_SECRET = 'REPLACE_WITH_YOUR_KEY_SECRET'
```

With your actual keys:
```python
RAZORPAY_KEY_ID     = 'rzp_test_xxxxxxxxxxxxxxxx'   # starts with rzp_test_
RAZORPAY_KEY_SECRET = 'xxxxxxxxxxxxxxxxxxxxxxxx'
```

---

## Step 4 — Set Up Webhook (for auto-confirmation)
1. Razorpay Dashboard → **Settings → Webhooks → Add New Webhook**
2. Webhook URL: `https://yourdomain.com/payment/webhook/`
3. Secret: create any random string and add it to settings:
   ```python
   RAZORPAY_WEBHOOK_SECRET = 'your_webhook_secret_here'
   ```
4. Events to enable: ✅ `payment.captured`

---

## Step 5 — Run the server
```bash
python manage.py runserver
```

---

## Testing Payments (Test Mode)

Use these test card details in the Razorpay modal:

| Field | Value |
|-------|-------|
| Card Number | 4111 1111 1111 1111 |
| Expiry | Any future date |
| CVV | Any 3 digits |
| OTP | 1234 |

**Test UPI:** `success@razorpay`
**Test UPI (fail):** `failure@razorpay`

---

## Payment Flow

```
Customer → Cart → "Online" payment selected
  → place_order creates Order + Razorpay order
    → payment_page renders Razorpay checkout modal
      → Customer pays via UPI / Card / Wallet
        → Razorpay calls handler() in browser
          → payment_verify checks signature on server
            → Order marked CONFIRMED + PAID
              → Redirects to order_success ✅
```

If the browser closes before verify runs, the **webhook** catches it automatically.

---

## Going Live

1. Complete Razorpay KYC
2. Switch to Live keys (`rzp_live_...`)
3. Change `DEBUG = False` in settings.py
4. Deploy with gunicorn + nginx
5. Use HTTPS (required by Razorpay)
