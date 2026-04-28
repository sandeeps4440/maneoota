from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=10, default='🍽️')
    order = models.IntegerField(default=0)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['order']

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    VEG = 'veg'
    NON_VEG = 'non_veg'
    FOOD_TYPE_CHOICES = [(VEG, 'Veg'), (NON_VEG, 'Non-Veg')]

    name        = models.CharField(max_length=200)
    category    = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='items')
    description = models.TextField(blank=True)
    ingredients = models.TextField(blank=True)
    price       = models.DecimalField(max_digits=8, decimal_places=2)
    food_type   = models.CharField(max_length=10, choices=FOOD_TYPE_CHOICES, default=VEG)
    emoji       = models.CharField(max_length=10, default='🍽️')
    image_url   = models.URLField(max_length=500, blank=True)
    image       = models.ImageField(upload_to='menu_images/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    is_featured  = models.BooleanField(default=False)
    created_at   = models.DateTimeField(auto_now_add=True)

    def get_image(self):
        """Returns uploaded image URL, else Unsplash URL, else None."""
        if self.image:
            return self.image.url
        if self.image_url:
            return self.image_url
        return None

    def get_description(self):
        return self.description

    def get_ingredients(self):
        return self.ingredients

    def __str__(self):
        return self.name


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending',   'Pending'),
        ('confirmed', 'Confirmed'),
        ('preparing', 'Preparing'),
        ('ready',     'Ready'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    PAYMENT_CHOICES = [
        ('cash',   'Cash'),
        ('online', 'Online / UPI'),
    ]
    PAYMENT_STATUS = [
        ('pending', 'Pending'),
        ('paid',    'Paid'),
        ('failed',  'Failed'),
    ]

    customer_name   = models.CharField(max_length=200)
    customer_phone  = models.CharField(max_length=15, blank=True)
    table_number    = models.CharField(max_length=10, blank=True)
    status          = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_method  = models.CharField(max_length=10, choices=PAYMENT_CHOICES, default='cash')
    payment_status  = models.CharField(max_length=10, choices=PAYMENT_STATUS, default='pending')
    subtotal        = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    tax             = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total           = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes           = models.TextField(blank=True)
    created_at      = models.DateTimeField(auto_now_add=True)
    updated_at      = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Order #{self.id} — {self.customer_name}"

    def calculate_totals(self):
        self.subtotal = sum(item.subtotal for item in self.items.all())
        self.tax      = round(float(self.subtotal) * 5 / 100, 2)
        self.total    = float(self.subtotal) + float(self.tax)
        self.save()


class OrderItem(models.Model):
    order     = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity  = models.PositiveIntegerField(default=1)
    price     = models.DecimalField(max_digits=8, decimal_places=2)
    subtotal  = models.DecimalField(max_digits=10, decimal_places=2)

    def save(self, *args, **kwargs):
        self.subtotal = float(self.price) * self.quantity
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.quantity}x {self.menu_item.name}"


class Payment(models.Model):
    STATUS_CHOICES = [
        ('created',   'Created'),
        ('attempted', 'Attempted'),
        ('paid',      'Paid'),
        ('failed',    'Failed'),
        ('refunded',  'Refunded'),
    ]
    order               = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='payment')
    razorpay_order_id   = models.CharField(max_length=100, unique=True)
    razorpay_payment_id = models.CharField(max_length=100, blank=True)
    razorpay_signature  = models.CharField(max_length=256, blank=True)
    amount              = models.DecimalField(max_digits=10, decimal_places=2)
    status              = models.CharField(max_length=20, choices=STATUS_CHOICES, default='created')
    created_at          = models.DateTimeField(auto_now_add=True)
    updated_at          = models.DateTimeField(auto_now=True)

    def amount_paise(self):
        return int(float(self.amount) * 100)

    def __str__(self):
        return f"Payment {self.razorpay_order_id} — {self.status}"
