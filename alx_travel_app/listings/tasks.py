# listings/tasks.py
from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_booking_email(user_email, booking_details):
    subject = "Booking Confirmation"
    message = f"Dear user,\n\nYour booking was successful!\n\nDetails: {booking_details}"
    from_email = "no-reply@alxtravel.com"
    
    send_mail(subject, message, from_email, [user_email])
    return "Email sent successfully"
