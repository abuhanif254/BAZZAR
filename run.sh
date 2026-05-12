#!/bin/bash

# Bazzar - Quick Start Script

echo "🛍️ Bazzar E-commerce Platform - Quick Start"
echo "========================================="
echo ""

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/Scripts/activate

# Start the Django development server
echo "🚀 Starting Django development server..."
echo ""
echo "📍 Access the application at:"
echo "   Home Page: http://localhost:8000"
echo "   Admin Panel: http://localhost:8000/admin"
echo ""
echo "🔐 Admin Credentials:"
echo "   Username: admin"
echo "   Password: admin123"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python manage.py runserver
