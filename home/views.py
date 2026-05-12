from django.shortcuts import render
from products.models import Product, Category, Testimonial

def home(request):
    featured_products = Product.objects.filter(is_featured=True)[:8]
    best_sellers = Product.objects.filter(is_best_seller=True)[:8]
    categories = Category.objects.all()[:6]
    testimonials = Testimonial.objects.filter(is_approved=True)[:5]

    context = {
        'featured_products': featured_products,
        'best_sellers': best_sellers,
        'categories': categories,
        'testimonials': testimonials,
    }
    return render(request, 'home/index.html', context)
