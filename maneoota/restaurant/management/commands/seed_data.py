from django.core.management.base import BaseCommand
from restaurant.models import Category, MenuItem

class Command(BaseCommand):
    help = 'Seed menu data for Mane OOta with real images and ingredients'

    def handle(self, *args, **kwargs):
        Category.objects.all().delete()
        MenuItem.objects.all().delete()

        cats = [
            ('South Indian', '🍲', 1),
            ('Veg',          '🌿', 2),
            ('Non-Veg',      '🍗', 3),
            ('Chinese',      '🥢', 4),
            ('North Indian', '🫓', 5),
        ]
        cat_objs = {}
        for name, icon, order in cats:
            c = Category.objects.create(name=name, icon=icon, order=order)
            cat_objs[name] = c

        items = [
            # (name, cat, price, food_type, emoji, description, ingredients, image_url)
            ('Masala Dosa', 'South Indian', 80, 'veg', '🫓',
             'Crispy fermented rice crepe stuffed with spiced potato masala',
             'Rice batter, Urad dal, Potato, Mustard seeds, Curry leaves, Turmeric, Green chilli, Coconut chutney, Sambar',
             'https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=500&q=80'),

            ('Idli Sambar', 'South Indian', 60, 'veg', '🍥',
             'Soft steamed rice cakes served with hot lentil soup and chutneys',
             'Rice, Urad dal, Toor dal, Tomato, Tamarind, Drumstick, Coconut chutney, Ghee',
             'https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=500&q=80'),

            ('Bisi Bele Bath', 'South Indian', 120, 'veg', '🍲',
             'Traditional Karnataka one-pot dish of rice, lentils and vegetables',
             'Rice, Toor dal, Carrot, Beans, Potato, Peas, BBB powder, Tamarind, Ghee, Cashews',
             'https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=500&q=80'),

            ('Vada Sambar', 'South Indian', 70, 'veg', '🍩',
             'Crispy golden lentil donuts dunked in aromatic sambar',
             'Urad dal, Onion, Green chilli, Curry leaves, Ginger, Sambar, Coconut chutney',
             'https://images.unsplash.com/photo-1606491956689-2ea866880c84?w=500&q=80'),

            ('Rava Kesari', 'South Indian', 50, 'veg', '🍮',
             'Melt-in-mouth semolina halwa with saffron, ghee and cardamom',
             'Semolina, Sugar, Ghee, Saffron, Cardamom, Cashews, Raisins, Water',
             'https://images.unsplash.com/photo-1666487781009-2e17c459bf79?w=500&q=80'),

            ('Paneer Butter Masala', 'Veg', 180, 'veg', '🧀',
             'Velvety tomato-cream gravy with soft cottage cheese cubes',
             'Paneer, Tomato, Butter, Cream, Cashews, Onion, Ginger, Garlic, Kashmiri chilli, Garam masala, Fenugreek leaves',
             'https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=500&q=80'),

            ('Dal Makhani', 'Veg', 150, 'veg', '🥘',
             'Slow-cooked black lentils simmered overnight in butter and cream',
             'Black urad dal, Kidney beans, Butter, Cream, Tomato, Onion, Garlic, Ginger, Garam masala',
             'https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=500&q=80'),

            ('Veg Biryani', 'Veg', 160, 'veg', '🍚',
             'Fragrant basmati rice layered with spiced mixed vegetables and saffron',
             'Basmati rice, Carrot, Beans, Peas, Potato, Saffron, Ghee, Mint, Coriander, Fried onions',
             'https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=500&q=80'),

            ('Aloo Paratha', 'Veg', 90, 'veg', '🫓',
             'Whole wheat flatbread stuffed with spiced mashed potato, served with butter',
             'Whole wheat flour, Potato, Onion, Green chilli, Coriander, Cumin, Butter, Yogurt, Pickle',
             'https://images.unsplash.com/photo-1565557623262-b51c2513a641?w=500&q=80'),

            ('Paneer Tikka', 'Veg', 200, 'veg', '🧀',
             'Tandoor-grilled paneer marinated in smoky spiced yogurt',
             'Paneer, Yogurt, Ginger-garlic paste, Kashmiri chilli, Besan, Bell pepper, Onion, Lemon, Mint chutney',
             'https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?w=500&q=80'),

            ('Chicken Biryani', 'Non-Veg', 220, 'non_veg', '🍛',
             'Dum-cooked basmati rice with tender spiced chicken and caramelised onions',
             'Basmati rice, Chicken, Yogurt, Saffron, Ghee, Mint, Coriander, Whole spices, Fried onions, Rose water',
             'https://images.unsplash.com/photo-1589302168068-964664d93dc0?w=500&q=80'),

            ('Mutton Curry', 'Non-Veg', 280, 'non_veg', '🍖',
             'Slow-cooked bone-in mutton in rich Karnataka-style masala gravy',
             'Mutton, Onion, Tomato, Coconut, Ginger, Garlic, Coriander seeds, Red chilli, Garam masala, Curry leaves',
             'https://images.unsplash.com/photo-1545247181-516773cae754?w=500&q=80'),

            ('Chicken 65', 'Non-Veg', 200, 'non_veg', '🍗',
             'Deep-fried crispy chicken in fiery red spice marinade',
             'Chicken, Yogurt, Red chilli, Ginger-garlic paste, Cornflour, Curry leaves, Lemon, Cumin',
             'https://images.unsplash.com/photo-1610057099443-fde8c4d50f91?w=500&q=80'),

            ('Egg Fried Rice', 'Non-Veg', 130, 'non_veg', '🍳',
             'Wok-tossed basmati rice with scrambled eggs, veggies and soy sauce',
             'Rice, Egg, Spring onion, Carrot, Capsicum, Soy sauce, Ginger, Garlic, White pepper',
             'https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=500&q=80'),

            ('Fish Fry', 'Non-Veg', 250, 'non_veg', '🐟',
             'Coastal Karnataka-style crispy spiced fish fry with raw onion salad',
             'Fish, Red chilli, Turmeric, Ginger-garlic paste, Lemon, Semolina, Rice flour, Oil',
             'https://images.unsplash.com/photo-1519984388953-d2406bc725e1?w=500&q=80'),

            ('Veg Fried Rice', 'Chinese', 140, 'veg', '🍜',
             'Indo-Chinese wok-fried rice with colourful vegetables and sauces',
             'Rice, Carrot, Beans, Capsicum, Spring onion, Cabbage, Soy sauce, Vinegar, Ginger, Garlic',
             'https://images.unsplash.com/photo-1512058564366-18510be2db19?w=500&q=80'),

            ('Chilli Paneer', 'Chinese', 170, 'veg', '🌶️',
             'Crispy fried paneer tossed in spicy Indo-Chinese sauce',
             'Paneer, Capsicum, Onion, Green chilli, Soy sauce, Chilli sauce, Vinegar, Cornflour, Ginger, Garlic',
             'https://images.unsplash.com/photo-1567188040759-fb8a883dc6d6?w=500&q=80'),

            ('Chicken Noodles', 'Chinese', 160, 'non_veg', '🍝',
             'Hakka-style stir-fried noodles with tender shredded chicken',
             'Noodles, Chicken, Cabbage, Carrot, Spring onion, Soy sauce, Chilli sauce, Ginger, Garlic, Sesame oil',
             'https://images.unsplash.com/photo-1569050467447-ce54b3bbc37d?w=500&q=80'),

            ('Gobi Manchurian', 'Chinese', 150, 'veg', '🥦',
             'Crispy cauliflower florets tossed in tangy Manchurian sauce',
             'Cauliflower, Onion, Capsicum, Soy sauce, Tomato ketchup, Chilli sauce, Cornflour, Ginger, Garlic',
             'https://images.unsplash.com/photo-1574653853027-5382a3d23a15?w=500&q=80'),

            ('Veg Spring Rolls', 'Chinese', 120, 'veg', '🥟',
             'Crispy golden rolls stuffed with stir-fried vegetables',
             'Spring roll sheets, Cabbage, Carrot, Beans, Capsicum, Soy sauce, Ginger, Garlic, Sweet chilli sauce',
             'https://images.unsplash.com/photo-1582878826629-29b7ad1cdc43?w=500&q=80'),

            ('Butter Chicken', 'North Indian', 240, 'non_veg', '🍛',
             'Tandoor-grilled chicken in velvety tomato-butter-cream sauce',
             'Chicken, Butter, Cream, Tomato, Onion, Cashews, Kashmiri chilli, Ginger, Garlic, Fenugreek leaves',
             'https://images.unsplash.com/photo-1588166524941-3bf61a9c41db?w=500&q=80'),

            ('Palak Paneer', 'North Indian', 180, 'veg', '🥬',
             'Cottage cheese cubes in smooth spiced spinach gravy',
             'Paneer, Spinach, Onion, Tomato, Cream, Ginger, Garlic, Green chilli, Cumin, Garam masala, Ghee',
             'https://images.unsplash.com/photo-1638408840196-4c879acaf26f?w=500&q=80'),

            ('Naan', 'North Indian', 40, 'veg', '🫓',
             'Soft leavened tandoor bread brushed with butter and garlic',
             'All-purpose flour, Yogurt, Yeast, Milk, Butter, Garlic, Salt, Sugar',
             'https://images.unsplash.com/photo-1601050690597-df0568f70950?w=500&q=80'),

            ('Chole Bhature', 'North Indian', 130, 'veg', '🥙',
             'Spicy Punjabi chickpea curry with fluffy deep-fried bread',
             'Chickpeas, Tomato, Onion, Ginger, Garlic, Pomegranate powder, Chole masala, Maida, Yogurt',
             'https://images.unsplash.com/photo-1626132647523-66c6c865946f?w=500&q=80'),

            ('Lassi', 'North Indian', 60, 'veg', '🥛',
             'Chilled thick yogurt drink — sweet or salted, with rose essence',
             'Yogurt, Milk, Sugar, Rose water, Cardamom, Ice, Saffron, Pistachios',
             'https://images.unsplash.com/photo-1571091718767-18b5b1457add?w=500&q=80'),
        ]

        for name, cat_name, price, food_type, emoji, description, ingredients, image_url in items:
            MenuItem.objects.create(
                name=name, category=cat_objs[cat_name], price=price,
                food_type=food_type, emoji=emoji,
                description=description, ingredients=ingredients,
                image_url=image_url, is_available=True,
            )
            self.stdout.write(f'  ✓ {name}')

        self.stdout.write(self.style.SUCCESS('\nSeed complete! Sandeep S Restaurant — 5 categories, 25 menu items.'))
