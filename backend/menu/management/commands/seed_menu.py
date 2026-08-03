from django.core.management.base import BaseCommand
from menu.models import MenuItem


MENU_DATA = [
    # Starters
    {
        "name": "Paneer Tikka",
        "description": "Marinated cottage cheese cubes grilled in tandoor with bell peppers and onions.",
        "price": 220.00, "category": "starter", "is_veg": True, "is_spicy": True,
        "image_url": "https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=400",
    },
    {
        "name": "Chicken Seekh Kebab",
        "description": "Minced chicken mixed with herbs and spices, skewered and grilled over charcoal.",
        "price": 280.00, "category": "starter", "is_veg": False, "is_spicy": True,
        "image_url": "https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?w=400",
    },
    {
        "name": "Veg Spring Rolls",
        "description": "Crispy rolls stuffed with shredded veggies and glass noodles, served with sweet chili sauce.",
        "price": 160.00, "category": "starter", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1606756790138-261d2b21cd75?w=400",
    },
    {
        "name": "Fish Amritsari",
        "description": "Batter-fried fish marinated in carom seeds and spices, served with mint chutney.",
        "price": 320.00, "category": "starter", "is_veg": False, "is_spicy": True,
        "image_url": "https://images.unsplash.com/photo-1559847844-5315695dadae?w=400",
    },
    {
        "name": "Mushroom Crispy",
        "description": "Button mushrooms coated in spiced flour batter, deep-fried until golden and crunchy.",
        "price": 180.00, "category": "starter", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=400",
    },
    # Mains
    {
        "name": "Paneer Butter Masala",
        "description": "Creamy tomato-based paneer curry with a rich buttery gravy. A classic vegetarian favourite.",
        "price": 250.00, "category": "main", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=400",
    },
    {
        "name": "Chicken Biryani",
        "description": "Fragrant long-grain basmati rice layered with spiced chicken, saffron and caramelised onions.",
        "price": 320.00, "category": "main", "is_veg": False, "is_spicy": True,
        "image_url": "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=400",
    },
    {
        "name": "Dal Makhani",
        "description": "Slow-cooked black lentils simmered overnight with butter and cream. Comfort in a bowl.",
        "price": 200.00, "category": "main", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=400",
    },
    {
        "name": "Chicken Chettinad",
        "description": "Bold South Indian chicken curry with kalpasi, marathi mokku and freshly ground masalas.",
        "price": 290.00, "category": "main", "is_veg": False, "is_spicy": True,
        "image_url": "https://images.unsplash.com/photo-1565557623262-b51c2513a641?w=400",
    },
    {
        "name": "Veg Hakka Noodles",
        "description": "Stir-fried noodles tossed with fresh vegetables in a soy-sesame sauce.",
        "price": 180.00, "category": "main", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=400",
    },
    {
        "name": "Mutton Rogan Josh",
        "description": "Kashmiri slow-cooked mutton in aromatic whole spices with a deep red gravy.",
        "price": 380.00, "category": "main", "is_veg": False, "is_spicy": True,
        "image_url": "https://images.unsplash.com/photo-1574484284002-952d92456975?w=400",
    },
    {
        "name": "Palak Paneer",
        "description": "Tender paneer cubes in a smooth, mildly spiced spinach gravy. Light and nutritious.",
        "price": 230.00, "category": "main", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1604152135912-04a022e23696?w=400",
    },
    {
        "name": "Egg Fried Rice",
        "description": "Wok-tossed basmati rice with scrambled eggs, spring onions and soy sauce.",
        "price": 160.00, "category": "main", "is_veg": False, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=400",
    },
    {
        "name": "Paneer Lababdar",
        "description": "Rich onion-tomato gravy with soft paneer, cashew paste and aromatic whole spices.",
        "price": 260.00, "category": "main", "is_veg": True, "is_spicy": True,
        "image_url": "https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=400",
    },
    # Desserts
    {
        "name": "Gulab Jamun",
        "description": "Soft milk-solid dumplings soaked in rose-flavoured sugar syrup, served warm.",
        "price": 80.00, "category": "dessert", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1666220820218-25b9d5da0b2c?w=400",
    },
    {
        "name": "Chocolate Lava Cake",
        "description": "Warm chocolate cake with a gooey molten centre, served with a scoop of vanilla ice cream.",
        "price": 140.00, "category": "dessert", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=400",
    },
    {
        "name": "Mango Kulfi",
        "description": "Traditional Indian frozen dessert made with condensed milk and Alphonso mango pulp.",
        "price": 90.00, "category": "dessert", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1567206563114-c179706fb46e?w=400",
    },
    {
        "name": "Rasmalai",
        "description": "Soft cottage cheese patties soaked in chilled saffron-cardamom milk. Delicately rich.",
        "price": 100.00, "category": "dessert", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1593252719532-53a89f2b41f0?w=400",
    },
    # Drinks
    {
        "name": "Mango Lassi",
        "description": "Chilled yoghurt-based drink blended with sweet Alphonso mango pulp.",
        "price": 80.00, "category": "drink", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1623065422902-30a2d299bbe4?w=400",
    },
    {
        "name": "Masala Chai",
        "description": "Freshly brewed Indian spiced tea with ginger, cardamom, and cinnamon.",
        "price": 40.00, "category": "drink", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1571934811356-5cc061b6821f?w=400",
    },
    {
        "name": "Fresh Lime Soda",
        "description": "Chilled carbonated water with fresh lime juice — choose sweet, salty, or mixed.",
        "price": 60.00, "category": "drink", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1560526860-1f0e56046c85?w=400",
    },
    {
        "name": "Jaljeera",
        "description": "Tangy-spicy chilled drink with cumin, mint, black salt, and tamarind. A desi cooler.",
        "price": 50.00, "category": "drink", "is_veg": True, "is_spicy": True,
        "image_url": "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=400",
    },
    {
        "name": "Cold Coffee",
        "description": "Blended iced coffee with milk, sugar, and a dollop of vanilla ice cream on top.",
        "price": 90.00, "category": "drink", "is_veg": True, "is_spicy": False,
        "image_url": "https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=400",
    },
]


class Command(BaseCommand):
    help = "Seed the database with sample menu items"

    def handle(self, *args, **options):
        if MenuItem.objects.exists():
            self.stdout.write(self.style.WARNING(
                "Menu items already exist. Run with --clear to reseed."
            ))
            if '--clear' not in args:
                return

        MenuItem.objects.all().delete()
        created = 0
        for item in MENU_DATA:
            MenuItem.objects.create(**item)
            created += 1

        self.stdout.write(self.style.SUCCESS(
            f"Successfully seeded {created} menu items."
        ))
