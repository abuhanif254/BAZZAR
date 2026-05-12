import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bazzar_project.settings')
django.setup()

from products.models import Category, Product, Testimonial

def create_sample_data():
    # Create categories
    categories_data = [
        {'name': 'Electronics', 'slug': 'electronics', 'description': 'Latest gadgets and electronics'},
        {'name': 'Fashion', 'slug': 'fashion', 'description': 'Trendy clothes and accessories'},
        {'name': 'Books', 'slug': 'books', 'description': 'Best sellers and classics'},
        {'name': 'Home & Garden', 'slug': 'home-garden', 'description': 'Everything for your home'},
        {'name': 'Sports', 'slug': 'sports', 'description': 'Sports equipment and gear'},
        {'name': 'Beauty', 'slug': 'beauty', 'description': 'Beauty and personal care'},
    ]

    categories = []
    for cat_data in categories_data:
        cat, created = Category.objects.get_or_create(
            slug=cat_data['slug'],
            defaults={'name': cat_data['name'], 'description': cat_data['description']}
        )
        categories.append(cat)

    # Create featured products
    featured_products = [
        {
            'name': 'Premium Wireless Headphones',
            'slug': 'premium-wireless-headphones',
            'category': categories[0],
            'description': 'High-quality sound with noise cancellation',
            'price': 99.99,
            'original_price': 149.99,
            'is_featured': True,
            'is_best_seller': False,
            'stock': 50,
            'rating': 4.8,
            'reviews_count': 320,
        },
        {
            'name': 'Ultra HD 4K Camera',
            'slug': 'ultra-hd-4k-camera',
            'category': categories[0],
            'description': '4K video recording with advanced features',
            'price': 299.99,
            'original_price': 449.99,
            'is_featured': True,
            'is_best_seller': True,
            'stock': 30,
            'rating': 4.9,
            'reviews_count': 540,
        },
        {
            'name': 'Casual Cotton T-Shirt',
            'slug': 'casual-cotton-tshirt',
            'category': categories[1],
            'description': '100% organic cotton, comfortable fit',
            'price': 24.99,
            'original_price': 39.99,
            'is_featured': True,
            'is_best_seller': False,
            'stock': 200,
            'rating': 4.6,
            'reviews_count': 180,
        },
        {
            'name': 'Designer Sunglasses',
            'slug': 'designer-sunglasses',
            'category': categories[1],
            'description': 'UV protection with stylish design',
            'price': 129.99,
            'original_price': 199.99,
            'is_featured': True,
            'is_best_seller': True,
            'stock': 80,
            'rating': 4.7,
            'reviews_count': 290,
        },
        {
            'name': 'The Great Gatsby',
            'slug': 'the-great-gatsby',
            'category': categories[2],
            'description': 'Classic novel by F. Scott Fitzgerald',
            'price': 12.99,
            'original_price': 16.99,
            'is_featured': True,
            'is_best_seller': False,
            'stock': 150,
            'rating': 4.8,
            'reviews_count': 1200,
        },
        {
            'name': 'Modern Desk Lamp',
            'slug': 'modern-desk-lamp',
            'category': categories[3],
            'description': 'LED lamp with adjustable brightness',
            'price': 39.99,
            'original_price': 59.99,
            'is_featured': True,
            'is_best_seller': True,
            'stock': 100,
            'rating': 4.5,
            'reviews_count': 250,
        },
        {
            'name': 'Yoga Mat Premium',
            'slug': 'yoga-mat-premium',
            'category': categories[4],
            'description': 'Non-slip surface, eco-friendly material',
            'price': 34.99,
            'original_price': 54.99,
            'is_featured': True,
            'is_best_seller': False,
            'stock': 120,
            'rating': 4.7,
            'reviews_count': 410,
        },
        {
            'name': 'Organic Face Cream',
            'slug': 'organic-face-cream',
            'category': categories[5],
            'description': 'Natural ingredients, hydrating formula',
            'price': 45.99,
            'original_price': 69.99,
            'is_featured': True,
            'is_best_seller': True,
            'stock': 200,
            'rating': 4.9,
            'reviews_count': 650,
        },
    ]

    for product_data in featured_products:
        Product.objects.get_or_create(
            slug=product_data['slug'],
            defaults=product_data
        )

    # Create best seller products
    best_sellers = [
        {
            'name': 'Portable Phone Charger',
            'slug': 'portable-phone-charger',
            'category': categories[0],
            'description': 'Fast charging, compact design',
            'price': 29.99,
            'original_price': 49.99,
            'is_featured': False,
            'is_best_seller': True,
            'stock': 300,
            'rating': 4.8,
            'reviews_count': 800,
        },
        {
            'name': 'Running Shoes Pro',
            'slug': 'running-shoes-pro',
            'category': categories[1],
            'description': 'Lightweight with superior grip',
            'price': 89.99,
            'original_price': 139.99,
            'is_featured': False,
            'is_best_seller': True,
            'stock': 150,
            'rating': 4.7,
            'reviews_count': 520,
        },
        {
            'name': 'Coffee Table Book',
            'slug': 'coffee-table-book',
            'category': categories[2],
            'description': 'Beautiful photography and design',
            'price': 35.99,
            'original_price': 49.99,
            'is_featured': False,
            'is_best_seller': True,
            'stock': 80,
            'rating': 4.6,
            'reviews_count': 340,
        },
        {
            'name': 'Bathroom Mirror LED',
            'slug': 'bathroom-mirror-led',
            'category': categories[3],
            'description': 'Anti-fog, touch control',
            'price': 79.99,
            'original_price': 119.99,
            'is_featured': False,
            'is_best_seller': True,
            'stock': 60,
            'rating': 4.8,
            'reviews_count': 430,
        },
    ]

    for product_data in best_sellers:
        Product.objects.get_or_create(
            slug=product_data['slug'],
            defaults=product_data
        )

    # Create testimonials
    testimonials_data = [
        {
            'customer_name': 'Sarah Johnson',
            'customer_email': 'sarah@example.com',
            'message': 'Amazing quality products and fast delivery! Will definitely shop again.',
            'rating': 5,
            'is_approved': True,
        },
        {
            'customer_name': 'Michael Chen',
            'customer_email': 'michael@example.com',
            'message': 'Great customer service and excellent prices. Highly recommended!',
            'rating': 5,
            'is_approved': True,
        },
        {
            'customer_name': 'Emma Davis',
            'customer_email': 'emma@example.com',
            'message': 'The product quality exceeded my expectations. Very satisfied!',
            'rating': 4,
            'is_approved': True,
        },
        {
            'customer_name': 'James Wilson',
            'customer_email': 'james@example.com',
            'message': 'Fast shipping and excellent packaging. Great experience overall.',
            'rating': 5,
            'is_approved': True,
        },
        {
            'customer_name': 'Lisa Anderson',
            'customer_email': 'lisa@example.com',
            'message': 'Good variety of products and competitive prices. Will shop here again!',
            'rating': 4,
            'is_approved': True,
        },
    ]

    for testimonial_data in testimonials_data:
        Testimonial.objects.get_or_create(
            customer_email=testimonial_data['customer_email'],
            defaults=testimonial_data
        )

    print("Sample data created successfully!")

if __name__ == '__main__':
    create_sample_data()
