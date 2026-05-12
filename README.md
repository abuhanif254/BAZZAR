# Bazzar - Premium E-commerce Website

A beautiful, responsive, and modern e-commerce website built with Django and Tailwind CSS.

## Features

✨ **Premium Design**
- Modern UI with Tailwind CSS
- Fully responsive (mobile, tablet, desktop)
- Smooth animations and transitions
- Beautiful gradient effects

🏠 **Home Page Sections**
1. **Hero Section** - Eye-catching banner with call-to-action
2. **Categories Section** - Browse products by category
3. **Featured Products** - Handpicked products showcase
4. **Trust Section** - Highlights key benefits
5. **Best Sellers** - Most popular products
6. **Testimonials** - Customer reviews and ratings
7. **Newsletter** - Email subscription section

📦 **Product Management**
- Product catalog with categories
- Featured and best-seller products
- Product ratings and reviews
- Pricing with discount support
- Product inventory tracking

👥 **Customer Reviews**
- Testimonials with ratings
- Approval workflow
- Customer feedback display

## Project Structure

```
bazzar/
├── bazzar_project/          # Django project settings
│   ├── settings.py          # Project configuration
│   ├── urls.py              # Main URL configuration
│   └── wsgi.py              # WSGI application
├── home/                    # Home page app
│   ├── views.py             # Home page view
│   ├── urls.py              # Home app URLs
│   └── templates/           # Home templates
├── products/                # Products app
│   ├── models.py            # Product models (Category, Product, Testimonial)
│   ├── admin.py             # Django admin configuration
│   └── migrations/          # Database migrations
├── templates/               # Project templates
│   ├── base.html            # Base template with navbar & footer
│   └── home/
│       └── index.html       # Home page template
├── static/                  # Static files (CSS, JS, images)
├── media/                   # User-uploaded media
├── manage.py                # Django management script
├── seed_data.py             # Sample data script
├── db.sqlite3               # SQLite database
└── requirements.txt         # Python dependencies
```

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### 2. Installation

**Clone or navigate to the project directory:**
```bash
cd "c:/Python Promgram/Bazzar"
```

**Create and activate virtual environment:**
```bash
# On Windows (already done)
source venv/Scripts/activate

# On macOS/Linux
source venv/bin/activate
```

**Install dependencies:**
```bash
pip install -r requirements.txt
```

### 3. Database Setup

**Run migrations:**
```bash
python manage.py migrate
```

**Create superuser (already done):**
```bash
python manage.py createsuperuser
# Username: admin
# Email: admin@bazzar.com
# Password: admin123
```

**Load sample data (already done):**
```bash
python seed_data.py
```

### 4. Running the Server

**Start the development server:**
```bash
python manage.py runserver
```

The server will be available at: **http://localhost:8000**

## Accessing the Application

### Home Page
- **URL:** http://localhost:8000
- View the beautiful premium home page with all sections

### Django Admin Panel
- **URL:** http://localhost:8000/admin
- **Username:** admin
- **Password:** admin123
- Add/edit products, categories, and testimonials

## Available Models

### Category
- name
- slug
- description
- image
- created_at

### Product
- name
- slug
- category (ForeignKey)
- description
- price
- original_price (for discounts)
- image
- is_featured
- is_best_seller
- stock
- rating
- reviews_count

### Testimonial
- customer_name
- customer_email
- message
- rating (1-5)
- is_approved

## Adding Products

1. Go to http://localhost:8000/admin
2. Log in with admin credentials
3. Click "Products" → "Add Product"
4. Fill in the details and upload an image
5. Mark as "Featured" or "Best Seller" as needed
6. Save and view on the home page

## Customization

### Colors & Styling
- Edit `templates/base.html` to modify the gradient colors
- The site uses Tailwind CSS utility classes for styling
- Change the purple/pink gradient to your preferred colors

### Adding More Sections
- Edit `templates/home/index.html` to add new sections
- Create corresponding views in `home/views.py`
- Add data to the context in the home view

### Updating Product Display
- Modify product grid columns in templates
- Adjust `FEATURED_PRODUCTS_LIMIT` and `BEST_SELLERS_LIMIT` in views

## Technologies Used

- **Backend:** Django 6.0.5
- **Frontend:** HTML5, Tailwind CSS, JavaScript
- **Database:** SQLite3
- **Media:** Pillow (Python Imaging Library)
- **Icons:** Font Awesome 6.4.0
- **Fonts:** Google Fonts (Poppins)

## Next Steps

1. **Product Images:** Replace placeholder images with actual product images
2. **Shopping Cart:** Add shopping cart functionality
3. **User Accounts:** Implement user registration and login
4. **Payment Gateway:** Integrate payment processing
5. **Advanced Search:** Add search and filtering features
6. **Analytics:** Add tracking and analytics

## Troubleshooting

**Port already in use:**
```bash
python manage.py runserver 8080
```

**Database errors:**
```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
python seed_data.py
```

**Static files not loading:**
```bash
python manage.py collectstatic
```

## License

This project is open source and available for personal and commercial use.

## Support

For issues or questions, create an issue in the project repository.

---

**Enjoy building your e-commerce empire with Bazzar! 🎉**
