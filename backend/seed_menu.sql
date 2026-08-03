-- Run this after Django migrations:
-- mysql -u root -p zap_menu < seed_menu.sql

INSERT INTO menu_items (name, description, price, category, is_veg, is_spicy, image_url) VALUES
-- Starters
('Paneer Tikka', 'Marinated cottage cheese cubes grilled in tandoor with bell peppers and onions.', 220.00, 'starter', 1, 1, 'https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=400'),
('Chicken Seekh Kebab', 'Minced chicken mixed with herbs and spices, skewered and grilled over charcoal.', 280.00, 'starter', 0, 1, 'https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?w=400'),
('Veg Spring Rolls', 'Crispy rolls stuffed with shredded veggies and glass noodles, served with sweet chili sauce.', 160.00, 'starter', 1, 0, 'https://images.unsplash.com/photo-1606756790138-261d2b21cd75?w=400'),
('Fish Amritsari', 'Batter-fried fish marinated in carom seeds and spices, served with mint chutney.', 320.00, 'starter', 0, 1, 'https://images.unsplash.com/photo-1559847844-5315695dadae?w=400'),
('Mushroom Crispy', 'Button mushrooms coated in spiced flour batter, deep-fried until golden and crunchy.', 180.00, 'starter', 1, 0, 'https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=400'),
-- Mains
('Paneer Butter Masala', 'Creamy tomato-based paneer curry with a rich buttery gravy. A classic vegetarian favourite.', 250.00, 'main', 1, 0, 'https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=400'),
('Chicken Biryani', 'Fragrant long-grain basmati rice layered with spiced chicken, saffron and caramelised onions.', 320.00, 'main', 0, 1, 'https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=400'),
('Dal Makhani', 'Slow-cooked black lentils simmered overnight with butter and cream. Comfort in a bowl.', 200.00, 'main', 1, 0, 'https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=400'),
('Chicken Chettinad', 'Bold South Indian chicken curry with kalpasi, marathi mokku and freshly ground masalas.', 290.00, 'main', 0, 1, 'https://images.unsplash.com/photo-1565557623262-b51c2513a641?w=400'),
('Veg Hakka Noodles', 'Stir-fried noodles tossed with fresh vegetables in a soy-sesame sauce.', 180.00, 'main', 1, 0, 'https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=400'),
('Mutton Rogan Josh', 'Kashmiri slow-cooked mutton in aromatic whole spices with a deep red gravy.', 380.00, 'main', 0, 1, 'https://images.unsplash.com/photo-1574484284002-952d92456975?w=400'),
('Palak Paneer', 'Tender paneer cubes in a smooth, mildly spiced spinach gravy. Light and nutritious.', 230.00, 'main', 1, 0, 'https://images.unsplash.com/photo-1604152135912-04a022e23696?w=400'),
('Egg Fried Rice', 'Wok-tossed basmati rice with scrambled eggs, spring onions and soy sauce.', 160.00, 'main', 0, 0, 'https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=400'),
('Paneer Lababdar', 'Rich onion-tomato gravy with soft paneer, cashew paste and aromatic whole spices.', 260.00, 'main', 1, 1, 'https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=400'),
-- Desserts
('Gulab Jamun', 'Soft milk-solid dumplings soaked in rose-flavoured sugar syrup, served warm.', 80.00, 'dessert', 1, 0, 'https://images.unsplash.com/photo-1666220820218-25b9d5da0b2c?w=400'),
('Chocolate Lava Cake', 'Warm chocolate cake with a gooey molten centre, served with a scoop of vanilla ice cream.', 140.00, 'dessert', 1, 0, 'https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=400'),
('Mango Kulfi', 'Traditional Indian frozen dessert made with condensed milk and Alphonso mango pulp.', 90.00, 'dessert', 1, 0, 'https://images.unsplash.com/photo-1567206563114-c179706fb46e?w=400'),
('Rasmalai', 'Soft cottage cheese patties soaked in chilled saffron-cardamom milk. Delicately rich.', 100.00, 'dessert', 1, 0, 'https://images.unsplash.com/photo-1593252719532-53a89f2b41f0?w=400'),
-- Drinks
('Mango Lassi', 'Chilled yoghurt-based drink blended with sweet Alphonso mango pulp.', 80.00, 'drink', 1, 0, 'https://images.unsplash.com/photo-1623065422902-30a2d299bbe4?w=400'),
('Masala Chai', 'Freshly brewed Indian spiced tea with ginger, cardamom, and cinnamon.', 40.00, 'drink', 1, 0, 'https://images.unsplash.com/photo-1571934811356-5cc061b6821f?w=400'),
('Fresh Lime Soda', 'Chilled carbonated water with fresh lime juice — choose sweet, salty, or mixed.', 60.00, 'drink', 1, 0, 'https://images.unsplash.com/photo-1560526860-1f0e56046c85?w=400'),
('Jaljeera', 'Tangy-spicy chilled drink with cumin, mint, black salt, and tamarind. A desi cooler.', 50.00, 'drink', 1, 1, 'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=400'),
('Cold Coffee', 'Blended iced coffee with milk, sugar, and a dollop of vanilla ice cream on top.', 90.00, 'drink', 1, 0, 'https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=400');
