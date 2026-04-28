# 🍛 Mane OOta — Restaurant Management System

**ಮನೆ ಊಟ | Homestyle Karnataka Cuisine**

A full-stack restaurant ordering system built with Django, Python, HTML, CSS, and JavaScript.

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install django pillow
```

### 2. Run migrations
```bash
python manage.py migrate
```

### 3. Seed menu data (25 items, 5 categories)
```bash
python manage.py seed_data
```

### 4. Create admin user
```bash
python manage.py create_superuser
# Creates: admin / admin123
```

### 5. Start the server
```bash
python manage.py runserver
```

Open http://127.0.0.1:8000

---

## 📱 Pages & URLs

| URL | Description |
|-----|-------------|
| `/` | Welcome page — enter your name |
| `/menu/` | Browse all food items by category |
| `/cart/` | View cart & checkout |
| `/order/<id>/payment/` | QR code payment screen |
| `/order/<id>/success/` | Order confirmation |
| `/dashboard/` | Admin order dashboard (staff only) |
| `/admin/` | Django admin panel |

---

## ✨ Features

- **Welcome screen** — personalized greeting with customer name
- **Menu with categories** — South Indian, Veg, Non-Veg, Chinese, North Indian
- **Live search** — filter dishes by name instantly
- **Cart system** — add/remove items with quantity control
- **GST calculation** — 5% tax auto-applied
- **Payment options** — Cash or Online (UPI QR code)
- **Order tracking** — status: Pending → Confirmed → Preparing → Ready → Delivered
- **Admin dashboard** — live orders, revenue stats, top-selling items
- **Django admin** — manage menu items, categories, orders

---

## 🗂️ Project Structure

```
maneoota/
├── maneoota/          # Django project settings
│   ├── settings.py
│   └── urls.py
├── restaurant/        # Main app
│   ├── models.py      # Category, MenuItem, Order, OrderItem
│   ├── views.py       # All page & API views
│   ├── urls.py        # URL routing
│   ├── admin.py       # Admin configuration
│   └── management/
│       └── commands/
│           ├── seed_data.py        # Populate menu
│           └── create_superuser.py
├── templates/
│   └── restaurant/
│       ├── base.html
│       ├── home.html
│       ├── menu.html
│       ├── cart.html
│       ├── payment_qr.html
│       ├── order_success.html
│       └── admin_dashboard.html
├── static/
│   ├── css/style.css
│   └── js/main.js
├── media/             # Uploaded food images
├── db.sqlite3         # SQLite database (auto-created)
└── manage.py
```

---

## 🔑 Admin Credentials

| Field | Value |
|-------|-------|
| URL | http://127.0.0.1:8000/admin/ |
| Username | admin |
| Password | admin123 |

**Change the password after first login!**

---

## 🛠️ Adding Menu Items

Option 1 — Django Admin:
- Go to `/admin/` → Menu Items → Add
- Set name, category, price, food type, emoji

Option 2 — Edit `seed_data.py` and re-run:
```bash
python manage.py seed_data
```

---

## 🖼️ Adding Food Images

1. Go to `/admin/` → Menu Items → Edit an item
2. Upload an image in the Image field
3. Images are served from `/media/menu_images/`

---

## 💳 UPI Payment Setup

Edit `templates/restaurant/payment_qr.html` and replace:
- `maneoota@upi` with your actual UPI ID
- Replace the SVG QR code with your real UPI QR image

---

## 🌐 Production Deployment

1. Set `DEBUG = False` in `settings.py`
2. Change `SECRET_KEY` to a random secure value
3. Set `ALLOWED_HOSTS = ['yourdomain.com']`
4. Run `python manage.py collectstatic`
5. Use gunicorn + nginx for serving

---

Built with ❤️ for Mane OOta
