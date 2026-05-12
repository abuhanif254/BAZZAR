from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from shop.forms import ContactForm

def about(request):
    return render(request, 'pages/about.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()

            # Send confirmation email
            try:
                subject = f"Thank you for contacting Bazzar - {form.cleaned_data['subject']}"
                message = f"""
Dear {form.cleaned_data['name']},

Thank you for reaching out to Bazzar. We've received your message and will get back to you as soon as possible.

Best regards,
Bazzar Team
                """
                send_mail(
                    subject,
                    message,
                    settings.EMAIL_FROM,
                    [form.cleaned_data['email']],
                    fail_silently=True,
                )
            except:
                pass

            messages.success(request, 'Your message has been sent successfully. We will get back to you soon!')
            return redirect('pages:contact')
    else:
        form = ContactForm()

    return render(request, 'pages/contact.html', {'form': form})

def faq(request):
    faqs = [
        {
            'question': 'What is your return policy?',
            'answer': 'We offer a 30-day return policy for all products. Items must be unused and in original packaging.'
        },
        {
            'question': 'Do you offer free shipping?',
            'answer': 'Yes, we offer free shipping on orders over $50. Orders under $50 have a flat shipping rate of $5.99.'
        },
        {
            'question': 'How long does delivery take?',
            'answer': 'Standard delivery typically takes 5-7 business days. Express shipping (2-3 days) is available for an additional fee.'
        },
        {
            'question': 'What payment methods do you accept?',
            'answer': 'We currently accept all major credit cards and debit cards. Digital wallet options will be available soon.'
        },
        {
            'question': 'How can I track my order?',
            'answer': 'Once your order is shipped, you\'ll receive an email with a tracking link. You can also check the status in your account.'
        },
        {
            'question': 'Are your products authentic?',
            'answer': 'Yes, all products on Bazzar are 100% authentic and sourced directly from authorized distributors.'
        },
        {
            'question': 'Can I cancel my order?',
            'answer': 'Orders can be cancelled within 24 hours of placement. Contact customer support immediately for cancellation requests.'
        },
        {
            'question': 'Do you have a warranty on products?',
            'answer': 'Warranty depends on the product type. Electronics typically have a 1-year warranty, while other items may vary.'
        },
    ]
    return render(request, 'pages/faq.html', {'faqs': faqs})
