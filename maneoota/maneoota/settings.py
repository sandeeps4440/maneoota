from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-maneoota-secret-key-change-in-production'
DEBUG = True
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'restaurant',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'maneoota.urls'

TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [BASE_DIR / 'templates'],
    'APP_DIRS': True,
    'OPTIONS': {
        'context_processors': [
            'django.template.context_processors.debug',
            'django.template.context_processors.request',
            'django.contrib.auth.context_processors.auth',
            'django.contrib.messages.context_processors.messages',
        ],
    },
}]

WSGI_APPLICATION = 'maneoota.wsgi.application'
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
SESSION_ENGINE = 'django.contrib.sessions.backends.db'

# ═══════════════════════════════════════════════════════════════════════════
# RAZORPAY PAYMENT GATEWAY
# ─────────────────────────────────────────────────────────────────────────
# STEP 1: Go to https://dashboard.razorpay.com  →  Sign Up (free)
# STEP 2: Settings → API Keys → Generate Test Key
# STEP 3: Paste your Key ID and Secret below and save this file
# STEP 4: Restart server:  python manage.py runserver
# ─────────────────────────────────────────────────────────────────────────
# Test card: 4111 1111 1111 1111  |  Any expiry  |  Any CVV  |  OTP: 1234
# Test UPI:  success@razorpay
# ═══════════════════════════════════════════════════════════════════════════
RAZORPAY_KEY_ID          = 'rzp_test_PASTE_YOUR_KEY_ID_HERE'
RAZORPAY_KEY_SECRET      = 'PASTE_YOUR_KEY_SECRET_HERE'
RAZORPAY_CURRENCY        = 'INR'
RAZORPAY_WEBHOOK_SECRET  = ''   # Optional — fill after setting up webhook

# ═══════════════════════════════════════════════════════════════════════════
# PHONEPE BUSINESS SETTINGS  (for auto QR payment detection)
# ─────────────────────────────────────────────────────────────────────────
# STEP 1: Register at https://business.phonepe.com
# STEP 2: Go to Dashboard → API & Plugins → get your Merchant ID + Salt Key
# STEP 3: Set Webhook/Callback URL in dashboard to:
#         https://yourdomain.com/payment/phonepe-webhook/
# STEP 4: Paste your details below
# ═══════════════════════════════════════════════════════════════════════════
PHONEPE_MERCHANT_ID   = 'PASTE_YOUR_MERCHANT_ID_HERE'
PHONEPE_SALT_KEY      = 'PASTE_YOUR_SALT_KEY_HERE'
PHONEPE_SALT_INDEX    = '1'
PHONEPE_UPI_ID        = 'PASTE_YOUR_UPI_ID_HERE'   # e.g. maneoota@ybl
PHONEPE_MERCHANT_NAME = 'Mane OOta'
