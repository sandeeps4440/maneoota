import json
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta
from .models import Category, MenuItem, Order, OrderItem


def home(request):
    if request.method == 'POST':
        request.session['customer_name'] = request.POST.get('name', 'Guest')
        return redirect('menu')
    return render(request, 'restaurant/home.html')


def menu(request):
    customer_name = request.session.get('customer_name', '')
    if not customer_name:
        return redirect('home')
    categories = Category.objects.prefetch_related('items').all()
    all_items   = MenuItem.objects.filter(is_available=True).select_related('category')
    cart        = request.session.get('cart', {})
    cart_count  = sum(cart.values())
    cart_total  = 0
    for k, v in cart.items():
        try:
            cart_total += float(MenuItem.objects.get(id=int(k)).price) * v
        except MenuItem.DoesNotExist:
            pass
    return render(request, 'restaurant/menu.html', {
        'customer_name': customer_name,
        'categories':    categories,
        'all_items':     all_items,
        'cart_count':    cart_count,
        'cart_total':    round(cart_total, 2),
    })


def menu_items_json(request):
    cat   = request.GET.get('category', 'all')
    q     = request.GET.get('q', '')
    items = MenuItem.objects.filter(is_available=True).select_related('category')
    if cat and cat != 'all':
        items = items.filter(category__name__iexact=cat)
    if q:
        items = items.filter(name__icontains=q)
    data = [{
        'id': i.id, 'name': i.name, 'category': i.category.name,
        'price': float(i.price), 'food_type': i.food_type,
        'emoji': i.emoji, 'description': i.description,
        'image': i.image.url if i.image else None,
    } for i in items]
    return JsonResponse({'items': data})


@require_POST
def cart_update(request):
    data    = json.loads(request.body)
    item_id = str(data.get('item_id'))
    action  = data.get('action')
    cart    = request.session.get('cart', {})
    if action == 'add':
        cart[item_id] = cart.get(item_id, 0) + 1
    elif action == 'remove':
        if item_id in cart:
            cart[item_id] -= 1
            if cart[item_id] <= 0:
                del cart[item_id]
    elif action == 'clear':
        cart = {}
    request.session['cart'] = cart
    request.session.modified = True
    count = sum(cart.values())
    total = 0
    for k, v in cart.items():
        try:
            total += float(MenuItem.objects.get(id=int(k)).price) * v
        except MenuItem.DoesNotExist:
            pass
    return JsonResponse({'cart': cart, 'count': count, 'total': round(total, 2)})


def cart_view(request):
    customer_name = request.session.get('customer_name', 'Guest')
    cart  = request.session.get('cart', {})
    items = []
    subtotal = 0
    for item_id, qty in cart.items():
        try:
            mi         = MenuItem.objects.get(id=int(item_id))
            line_total = float(mi.price) * qty
            subtotal  += line_total
            items.append({'item': mi, 'qty': qty, 'line_total': round(line_total, 2)})
        except MenuItem.DoesNotExist:
            pass
    tax   = round(subtotal * 0.05, 2)
    total = round(subtotal + tax, 2)
    return render(request, 'restaurant/cart.html', {
        'customer_name': customer_name,
        'cart_items':    items,
        'subtotal':      round(subtotal, 2),
        'tax':           tax,
        'total':         total,
    })


@require_POST
def place_order(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('menu')
    customer_name    = request.session.get('customer_name', 'Guest')
    payment_method   = request.POST.get('payment_method', 'cash')
    order = Order.objects.create(
        customer_name   = customer_name,
        customer_phone  = request.POST.get('phone', ''),
        table_number    = request.POST.get('table', ''),
        payment_method  = payment_method,
        notes           = request.POST.get('notes', ''),
    )
    for item_id, qty in cart.items():
        try:
            mi = MenuItem.objects.get(id=int(item_id))
            OrderItem.objects.create(
                order=order, menu_item=mi, quantity=qty,
                price=mi.price, subtotal=float(mi.price) * qty,
            )
        except MenuItem.DoesNotExist:
            pass
    order.calculate_totals()
    if payment_method == 'cash':
        order.payment_status = 'paid'
        order.status         = 'confirmed'
        order.save()
    request.session['cart'] = {}
    request.session.modified = True

    if payment_method == 'online':
        return redirect('payment_qr', order_id=order.id)
    return redirect('order_success', order_id=order.id)


def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    # Guard: online orders must be paid before showing success
    if order.payment_method == 'online' and order.payment_status != 'paid':
        return redirect('payment_qr', order_id=order.id)
    return render(request, 'restaurant/order_success.html', {'order': order})


@staff_member_required
def admin_dashboard(request):
    today    = timezone.now().date()
    week_ago = today - timedelta(days=7)
    orders_today = Order.objects.filter(created_at__date=today)
    revenue_today = orders_today.filter(payment_status='paid').aggregate(
        total=Sum('total'))['total'] or 0
    orders_week   = Order.objects.filter(created_at__date__gte=week_ago)
    revenue_week  = orders_week.filter(payment_status='paid').aggregate(
        total=Sum('total'))['total'] or 0
    pending_orders = Order.objects.filter(
        status__in=['pending','confirmed','preparing']).order_by('-created_at')
    recent_orders  = Order.objects.order_by('-created_at')[:20]
    top_items = OrderItem.objects.values(
        'menu_item__name','menu_item__emoji'
    ).annotate(total_qty=Sum('quantity')).order_by('-total_qty')[:5]
    return render(request, 'restaurant/admin_dashboard.html', {
        'orders_today_count': orders_today.count(),
        'revenue_today':      round(float(revenue_today), 2),
        'orders_week_count':  orders_week.count(),
        'revenue_week':       round(float(revenue_week), 2),
        'pending_orders':     pending_orders,
        'recent_orders':      recent_orders,
        'top_items':          top_items,
        'total_items':        MenuItem.objects.filter(is_available=True).count(),
    })


@staff_member_required
@require_POST
def update_order_status(request, order_id):
    order      = get_object_or_404(Order, id=order_id)
    new_status = request.POST.get('status')
    if new_status in dict(Order.STATUS_CHOICES):
        order.status = new_status
        order.save()
    return redirect('admin_dashboard')


@require_POST
def confirm_payment(request, order_id):
    """Called when customer manually confirms UPI payment via QR scan."""
    order = get_object_or_404(Order, id=order_id)
    order.payment_status = 'paid'
    order.status         = 'confirmed'
    order.save()
    return redirect('order_success', order_id=order.id)
