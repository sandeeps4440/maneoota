from django.urls import path
from . import views, payment_views, phonepe_views

urlpatterns = [
    # ── Customer ──────────────────────────────────────────────────────────────
    path('',       views.home, name='home'),
    path('menu/',  views.menu, name='menu'),
    path('api/menu-items/', views.menu_items_json, name='menu_items_json'),
    path('cart/',            views.cart_view,  name='cart'),
    path('cart/update/',     views.cart_update, name='cart_update'),

    # ── Orders ────────────────────────────────────────────────────────────────
    path('order/place/',                          views.place_order,      name='place_order'),
    path('order/<int:order_id>/success/',         views.order_success,    name='order_success'),
    path('order/<int:order_id>/confirm-payment/', views.confirm_payment,  name='confirm_payment'),

    # ── Payment page (QR + Razorpay tabs) ────────────────────────────────────
    path('order/<int:order_id>/payment/',         payment_views.payment_page,   name='payment_qr'),
    path('order/<int:order_id>/payment-failed/',  payment_views.payment_failed, name='payment_failed'),

    # ── Razorpay (card/wallet) ────────────────────────────────────────────────
    path('payment/verify/',   payment_views.payment_verify,  name='payment_verify'),
    path('payment/webhook/',  payment_views.payment_webhook, name='payment_webhook'),

    # ── PhonePe auto-detection ────────────────────────────────────────────────
    path('payment/status/<int:order_id>/',    phonepe_views.payment_status,   name='payment_status'),
    path('payment/phonepe-webhook/',          phonepe_views.phonepe_webhook,  name='phonepe_webhook'),

    # ── Admin ─────────────────────────────────────────────────────────────────
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/order/<int:order_id>/status/', views.update_order_status, name='update_order_status'),
]
